#!/usr/bin/env python3
"""
Feature Extraction for Image Captioning using InceptionV3
"""

import os
import pickle
import numpy as np
from tqdm import tqdm
from tensorflow.keras.applications.inception_v3 import InceptionV3, preprocess_input
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.models import Model

def extract_features(dataset_dir="Flickr8k_Dataset", output_file="features.pkl"):
    """
    Extract features from all images in the dataset using InceptionV3
    """
    print("🌟 Loading InceptionV3 model...")
    model = InceptionV3(weights='imagenet')
    model = Model(inputs=model.inputs, outputs=model.layers[-2].output)
    
    print(f"📁 Processing images from: {dataset_dir}")
    
    # Check if dataset directory exists
    if not os.path.exists(dataset_dir):
        print(f"❌ Dataset directory not found: {dataset_dir}")
        print("Please download Flickr8k dataset and update the path")
        return None
    
    features = {}
    image_files = [f for f in os.listdir(dataset_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    print(f"📊 Found {len(image_files)} images to process")
    
    for img_name in tqdm(image_files, desc="Extracting features"):
        try:
            img_path = os.path.join(dataset_dir, img_name)
            
            # Load and preprocess image
            image = load_img(img_path, target_size=(299, 299))
            image = img_to_array(image)
            image = np.expand_dims(image, axis=0)
            image = preprocess_input(image)
            
            # Extract features
            feature = model.predict(image, verbose=0)
            features[img_name] = feature
            
        except Exception as e:
            print(f"⚠️ Error processing {img_name}: {e}")
            continue
    
    # Save features
    print(f"💾 Saving features to {output_file}")
    pickle.dump(features, open(output_file, "wb"))
    print(f"✅ Features extracted and saved for {len(features)} images")
    
    return features

def extract_single_feature(image_path):
    """
    Extract features from a single image
    """
    model = InceptionV3(weights='imagenet')
    model = Model(inputs=model.inputs, outputs=model.layers[-2].output)
    
    try:
        # Load and preprocess image
        image = load_img(image_path, target_size=(299, 299))
        image = img_to_array(image)
        image = np.expand_dims(image, axis=0)
        image = preprocess_input(image)
        
        # Extract features
        feature = model.predict(image, verbose=0)
        return feature
        
    except Exception as e:
        print(f"❌ Error extracting features: {e}")
        return None

if __name__ == "__main__":
    # Example usage
    extract_features()
