#!/usr/bin/env python3
"""
Image Captioning Model Training and Prediction
"""

import os
import numpy as np
import pandas as pd
import pickle
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Model, load_model
from tensorflow.keras.layers import Input, Dense, LSTM, Embedding, Dropout, add
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

class CaptionModel:
    def __init__(self):
        self.tokenizer = None
        self.max_length = None
        self.vocab_size = None
        self.model = None
        self.features = None
        
    def load_captions(self, captions_file="Flickr8k.token.txt"):
        """
        Load and preprocess captions from token file
        """
        print("📖 Loading captions...")
        
        if not os.path.exists(captions_file):
            print(f"❌ Captions file not found: {captions_file}")
            return None
        
        captions = open(captions_file).read().split("\n")
        mapping = {}
        
        for line in captions:
            tokens = line.split()
            if len(tokens) < 2:
                continue
            
            image_id = tokens[0].split("#")[0]
            caption = " ".join(tokens[1:])
            caption = "<start> " + caption + " <end>"
            
            if image_id not in mapping:
                mapping[image_id] = []
            mapping[image_id].append(caption)
        
        print(f"✅ Loaded captions for {len(mapping)} images")
        return mapping
    
    def prepare_tokenizer(self, mapping):
        """
        Prepare tokenizer and calculate vocabulary size
        """
        print("🔤 Preparing tokenizer...")
        
        all_captions = []
        for key in mapping:
            all_captions.extend(mapping[key])
        
        self.tokenizer = Tokenizer()
        self.tokenizer.fit_on_texts(all_captions)
        self.vocab_size = len(self.tokenizer.word_index) + 1
        self.max_length = max(len(c.split()) for c in all_captions)
        
        print(f"📊 Vocabulary size: {self.vocab_size}")
        print(f"📏 Max caption length: {self.max_length}")
        
        return self.tokenizer
    
    def prepare_data(self, mapping, features_file="features.pkl"):
        """
        Prepare training data
        """
        print("📋 Preparing training data...")
        
        # Load features
        if not os.path.exists(features_file):
            print(f"❌ Features file not found: {features_file}")
            return None, None, None
        
        self.features = pickle.load(open(features_file, "rb"))
        
        X1, X2, y = [], [], []
        
        for img_id, captions_list in mapping.items():
            if img_id not in self.features:
                continue
                
            feature = self.features[img_id][0]
            
            for caption in captions_list:
                seq = self.tokenizer.texts_to_sequences([caption])[0]
                
                for i in range(1, len(seq)):
                    in_seq, out_seq = seq[:i], seq[i]
                    in_seq = pad_sequences([in_seq], maxlen=self.max_length)[0]
                    out_seq = to_categorical([out_seq], num_classes=self.vocab_size)[0]
                    
                    X1.append(feature)
                    X2.append(in_seq)
                    y.append(out_seq)
        
        X1 = np.array(X1)
        X2 = np.array(X2)
        y = np.array(y)
        
        print(f"📊 Training data shape: X1={X1.shape}, X2={X2.shape}, y={y.shape}")
        return X1, X2, y
    
    def build_model(self):
        """
        Build the image captioning model
        """
        print("🏗️ Building model...")
        
        # Image features branch
        inputs1 = Input(shape=(2048,))
        fe1 = Dropout(0.5)(inputs1)
        fe2 = Dense(256, activation='relu')(fe1)
        
        # Sequence branch
        inputs2 = Input(shape=(self.max_length,))
        se1 = Embedding(self.vocab_size, 256, mask_zero=True)(inputs2)
        se2 = Dropout(0.5)(se1)
        se3 = LSTM(256)(se2)
        
        # Decoder
        decoder1 = add([fe2, se3])
        decoder2 = Dense(256, activation='relu')(decoder1)
        outputs = Dense(self.vocab_size, activation='softmax')(decoder2)
        
        self.model = Model(inputs=[inputs1, inputs2], outputs=outputs)
        self.model.compile(loss='categorical_crossentropy', optimizer='adam')
        
        print("✅ Model built successfully")
        self.model.summary()
        
        return self.model
    
    def train(self, X1, X2, y, epochs=20, batch_size=64):
        """
        Train the captioning model
        """
        print("🚀 Starting training...")
        
        # Callbacks
        checkpoint = ModelCheckpoint(
            'best_model.h5', 
            monitor='loss', 
            save_best_only=True, 
            mode='min'
        )
        early_stopping = EarlyStopping(
            monitor='loss', 
            patience=5, 
            restore_best_weights=True
        )
        
        history = self.model.fit(
            [X1, X2], y,
            epochs=epochs,
            batch_size=batch_size,
            callbacks=[checkpoint, early_stopping],
            verbose=1
        )
        
        # Save final model and artifacts
        self.model.save("caption_model.h5")
        pickle.dump(self.tokenizer, open("tokenizer.pkl", "wb"))
        pickle.dump(self.max_length, open("max_length.pkl", "wb"))
        
        print("✅ Training completed and model saved!")
        return history
    
    def load_model(self, model_path="caption_model.h5"):
        """
        Load trained model and artifacts
        """
        try:
            self.model = load_model(model_path)
            self.tokenizer = pickle.load(open("tokenizer.pkl", "rb"))
            self.max_length = pickle.load(open("max_length.pkl", "rb"))
            self.vocab_size = len(self.tokenizer.word_index) + 1
            print("✅ Model and artifacts loaded successfully")
            return True
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def idx_to_word(self, integer):
        """
        Convert index to word
        """
        for word, index in self.tokenizer.word_index.items():
            if index == integer:
                return word
        return None
    
    def predict_caption(self, feature, max_length=None):
        """
        Generate caption for image features
        """
        if self.model is None:
            print("❌ Model not loaded")
            return "Model not loaded"
        
        if max_length is None:
            max_length = self.max_length
        
        in_text = "<start>"
        
        for i in range(max_length):
            sequence = self.tokenizer.texts_to_sequences([in_text])[0]
            sequence = pad_sequences([sequence], maxlen=max_length)
            
            yhat = self.model.predict([feature, sequence], verbose=0)
            yhat = np.argmax(yhat)
            
            word = self.idx_to_word(yhat)
            if word is None:
                break
                
            in_text += " " + word
            
            if word == "<end>":
                break
        
        return in_text

if __name__ == "__main__":
    # Example usage
    caption_model = CaptionModel()
    
    # Load captions
    mapping = caption_model.load_captions()
    if mapping:
        # Prepare tokenizer
        caption_model.prepare_tokenizer(mapping)
        
        # Prepare data
        X1, X2, y = caption_model.prepare_data(mapping)
        
        if X1 is not None:
            # Build and train model
            caption_model.build_model()
            caption_model.train(X1, X2, y, epochs=20, batch_size=64)
