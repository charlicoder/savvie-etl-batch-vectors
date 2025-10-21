import concurrent.futures
import logging
import timeit

from lib.batch_vectors import BatchVector
from lib.config import Config
from lib.s3_service import S3Service
from sentence_transformers import SentenceTransformer
from lib.eb_service import EBService
import joblib

import warnings
warnings.filterwarnings("ignore", category=FutureWarning, message="`resume_download` is deprecated and will be removed in version 1.0.0. Downloads always resume when possible. If you want to force a new download, use `force_download=True`.")


def main():
    start_time = timeit.default_timer()
    # print(f"Starting main function..........")

    # To view all log messages from the VectorEmbedding library, set the level to logging.INFO
    # logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)
    #logging.basicConfig(format="%(asctime)s %(message)s", level=logging.WARNING)
    logging.basicConfig(format="%(asctime)s %(message)s", level=logging.ERROR)
    logger = logging.getLogger(__name__)

    conf = Config()
    s3_service = S3Service(conf)

    try:
        eb = EBService(conf)
    except ValueError as e:
        logging.error(e)
        exit(1)

    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    classifier = joblib.load('models/model_classifier_RF.joblib')
    vectorizer = joblib.load('models/tfidf_vectorizer.joblib')
    label_encoder = joblib.load('models/label_encoder.joblib')
    
    bv = BatchVector(model, classifier, vectorizer, label_encoder)

    def download_file(mfile):
        # print(f"Downloading files.......!")
        return s3_service.download_file(mfile)

    def process_and_upload(download_path):
        # print(f"processing files........")
        try:
            vector_data = bv.process_products_file(download_path)
            # print(f"uploading files........")
            s3_service.upload_vector_file(download_path.split("/")[-1], vector_data)
        except Exception as e:
            logger.error(f"Error processing file {download_path}: {e}")
        return None

    files = s3_service.list_files()
    download_path_list = []

    if not files:
        print("No files found in the bucket.")
        return
    
    
    print(f"Downloading {len(files)} files from bucket {conf.get('source_bucket')}...")
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=conf.get("max_workers")
    ) as executor:
        futures = [executor.submit(download_file, mfile) for mfile in files]
        for future in concurrent.futures.as_completed(futures):
            download_path_list.append(future.result())

    print(f"Generating vectors and uploading...")
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=conf.get("max_workers")
    ) as executor:
        futures = [
            executor.submit(process_and_upload, download_path)
            for download_path in download_path_list
        ]
        concurrent.futures.wait(futures)

    eb.send_event()
    
    
    end_time = timeit.default_timer()
    elapsed_time = end_time - start_time
    hours, rem = divmod(elapsed_time, 3600)
    minutes, seconds = divmod(rem, 60)
    print(f"Total elapsed time: {hours}h {minutes}m {seconds:.2f}s")
    
if __name__ == "__main__":
    main()

