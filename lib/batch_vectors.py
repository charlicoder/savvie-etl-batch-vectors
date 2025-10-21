import gzip
import json, pdb
from lib.vectorize import VectorEmbedding


class BatchVector:

    def __init__(self, model, classifier, vectorizer, label_encoder):
        self.vector_data = []
        self.ve = VectorEmbedding(model, classifier, vectorizer, label_encoder)

    def generate_vectors(self, product):
        vector = {}
        text = f"{product['title']} {product.get('description')}"
        sentence = self.ve.preprocess_text(text)
        embedding = self.ve.generate_embeddings(sentence).tolist()
        vector["surrogateProductId"] = product["surrogateProductId"]
        vector["embedding"] = embedding
        # img_url = product.get('imageUrl')
        title = product.get('title')
        # vector['category'] = self.ve.classify(title, img_url)
        vector['category'] = self.ve.classify_by_title(title)
        return vector

    def process_products_file(self, downloaded_file_path):
        vector_data = []
        with gzip.open(downloaded_file_path, "rb") as f:
            lines = f.readlines()
            for line in lines:
                data = json.loads(line.decode("utf-8"))
                vector = self.generate_vectors(data)
                vector_data.append(vector)
        return vector_data
