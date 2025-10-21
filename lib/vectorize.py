import re
import pdb


class VectorEmbedding:
    # CLASSES = {0: 'Apparel & Accessories', 1: 'Baby', 2: 'Bakery', 3: 'Beauty', 4: 'Beer & Wine', 5: 'Beverages', 6: 'Body Care', 7: 'Breads, Rolls & Bakery', 8: 'Dairy & Eggs', 9: 'Deli', 10: 'Desserts', 11: 'Drinks', 12: 'Electronics & Batteries ', 13: 'Food', 14: 'Frozen Food', 15: 'Fruits & Veg', 16: 'Grocery', 17: 'Health & Beauty', 18: 'Home & Kitchen', 19: 'Household', 20: 'Household Supplies', 21: 'Joe Fresh', 22: 'Lawn, Garden & Patio', 23: 'Lifestyle', 24: 'Meat', 25: 'Natural & Organic Foods', 26: 'Pantry', 27: 'Pantry Essentials', 28: 'Personal Care & Baby', 29: 'Pet', 30: 'Pet Food & Supplies', 31: 'Prepared Foods', 32: 'Produce', 33: 'Seafood', 34: 'Snacks, Chips & Candy', 35: 'Snacks, Chips, Salsas & Dips', 36: 'Supplements', 37: 'Toys, Games & Party Supplies'}

    def __init__(self, model, classifier, vectorizer, label_encoder):
        self.model = model
        self.classifier = classifier
        self.label_encoder = label_encoder
        self.vectorizer = vectorizer
        

    @staticmethod
    def clean_text(text):
        text = re.sub(r'<.*?>', '', text)  # Remove HTML tags
        text = re.sub(r'[^a-zA-Z\s]', '', text)  # Remove punctuation and numbers
        text = text.lower()  # Convert to lowercase
        text = text.strip()  # Remove leading/trailing whitespace
        return text

    @staticmethod
    def preprocess_text(text):
        text = text.lower()
        text = ''.join([c for c in text if c.isalnum() or c.isspace()])
        return text

    def generate_embeddings(self, text):
        preprocessed_text = self.clean_text(text)
        embeddings = self.model.encode(preprocessed_text)
        return embeddings
    
    # def preprocess_image(self, image_url):
    #     try:
    #         response = requests.get(image_url)
    #         # Open the image using PIL
    #         img = Image.open(BytesIO(response.content))
    #         # print(f"img.mode: {img.mode}")
    #         if img.mode != 'RGB':
    #             img = img.convert('RGB')

    #         img = img.resize((128, 128))
    #         img_array = image.img_to_array(img)
    #         img_array = np.array(img_array) / 255.0
    #         expanded_image_array = np.expand_dims(img_array, axis=0)
    #         return True, expanded_image_array
    #     except Exception as e:
    #         print(e)
    #         return False, None

    # Vectorize the text
    # def vectorize_text(self, text, vectorizer):
    #     title = self.preprocess_text(text)
    #     title_vectors = vectorizer.transform([title])
    #     return True, title_vectors
    
    # def classify(self, title=None, image=None):
    #     if image:
    #         img, image_input = self.preprocess_image(image)
    #         image_prediction = self.image_model.predict(image_input)[0]
    #     else:
    #         img = None
        
    #     if title:
    #         tv, text_input = self.vectorize_text(title, self.vectorizer)

    #         text_prediction_RF = self.text_model_RF.predict_proba(text_input)[0]
    #         text_prediction_RF = text_prediction_RF.astype(np.float32)
    #         text_prediction_weighted = text_prediction_RF * 1.6
    #     else:
    #         tv = None
        
    #     predict = True
    #     if img and tv:
    #         prediction = text_prediction_RF if np.max(text_prediction_weighted) > np.max(image_prediction) else image_prediction
    #     elif tv is False:
    #         prediction = image_prediction
    #     elif img is False:
    #         prediction = text_prediction_weighted
    #     else:
    #         # print("You must provide image or title or both.")
    #         predict = False
        
    #     if predict:
    #         pred = np.argmax(prediction)
    #         label = VectorEmbedding.CLASSES[pred]
    #     else:
    #         label = 'Other'
    #     return label
    
    def classify_by_title(self, title):
        # print(f"title: {title}")
        cleaned_title = self.clean_text(title)
        title_tfidf = self.vectorizer.transform([cleaned_title])
        predicted_label = self.classifier.predict(title_tfidf)[0]
        return self.label_encoder.inverse_transform([predicted_label])[0]

    