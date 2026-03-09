#!/usr/bin/env python3
"""
Training script for Image Captioning Model
"""

import os
from feature_extractor import extract_features
from caption_model import CaptionModel

def main():
    print("🌟 Image Captioning Model Training Pipeline")
    print("=" * 50)
    
    # Step 1: Extract features
    print("\n📊 Step 1: Extracting Image Features")
    print("-" * 30)
    
    dataset_dir = "Flickr8k_Dataset"
    features_file = "features.pkl"
    
    # Check if features already exist
    if os.path.exists(features_file):
        print(f"✅ Features file already exists: {features_file}")
        use_existing = input("Use existing features? (y/n): ").lower() == 'y'
        
        if not use_existing:
            extract_features(dataset_dir, features_file)
    else:
        extract_features(dataset_dir, features_file)
    
    # Step 2: Train caption model
    print("\n🧠 Step 2: Training Caption Model")
    print("-" * 30)
    
    caption_model = CaptionModel()
    
    # Load captions
    captions_file = "Flickr8k.token.txt"
    mapping = caption_model.load_captions(captions_file)
    
    if mapping is None:
        print("❌ Failed to load captions. Please check the dataset.")
        return
    
    # Prepare tokenizer
    caption_model.prepare_tokenizer(mapping)
    
    # Prepare training data
    X1, X2, y = caption_model.prepare_data(mapping, features_file)
    
    if X1 is None:
        print("❌ Failed to prepare training data. Please check the features file.")
        return
    
    # Build model
    caption_model.build_model()
    
    # Train model
    print("\n🚀 Starting Training...")
    print(f"📊 Training data: {len(X1)} samples")
    print(f"📏 Max caption length: {caption_model.max_length}")
    print(f"📚 Vocabulary size: {caption_model.vocab_size}")
    
    # Training parameters
    epochs = 20
    batch_size = 64
    
    print(f"⚙️ Training parameters:")
    print(f"   - Epochs: {epochs}")
    print(f"   - Batch size: {batch_size}")
    print(f"   - Validation split: 0.2")
    
    # Train
    history = caption_model.train(X1, X2, y, epochs=epochs, batch_size=batch_size)
    
    print("\n✅ Training completed successfully!")
    print("📁 Model saved as: caption_model.h5")
    print("📁 Tokenizer saved as: tokenizer.pkl")
    print("📁 Max length saved as: max_length.pkl")
    
    # Test the model
    print("\n🧪 Testing the trained model...")
    
    # Load a sample feature and generate caption
    if os.path.exists(features_file):
        import pickle
        features = pickle.load(open(features_file, "rb"))
        
        # Test with first image
        first_image = list(features.keys())[0]
        feature = features[first_image]
        
        caption = caption_model.predict_caption(feature)
        clean_caption = caption.replace("<start>", "").replace("<end>", "").strip()
        
        print(f"📝 Sample caption for {first_image}:")
        print(f"   '{clean_caption}'")
    
    print("\n🎉 Model training pipeline completed!")
    print("🚀 You can now run the Streamlit app: streamlit run app.py")

if __name__ == "__main__":
    main()
