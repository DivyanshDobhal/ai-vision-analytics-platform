# 🖼️ Multimodal Image Captioning

An advanced AI-powered image captioning system that combines computer vision and natural language processing to generate descriptive captions for images.

## 🌟 Features

- **🤖 Deep Learning Architecture**: CNN-LSTM based model using InceptionV3 for feature extraction
- **📊 Real-time Processing**: Instant caption generation for uploaded images
- **🎨 Image Enhancement**: Adjust brightness, contrast, and saturation before processing
- **📈 Advanced Analytics**: Feature visualization, confidence scores, and attention maps
- **🎯 Interactive UI**: Beautiful Streamlit interface with real-time updates
- **🔍 Multiple Analysis Views**: Feature distribution, heatmaps, and prediction confidence

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd image-caption

# Install dependencies
pip install -r requirements.txt
```

### 2. Dataset Setup

Download the Flickr8k dataset:

1. **Images**: Download from [Flickr8k Dataset](https://www.kaggle.com/datasets/adityajn105/flickr8k)
2. **Captions**: Download the token file
3. Extract and place in the project directory:
   ```
   image-caption/
   ├── Flickr8k_Dataset/
   │   ├── 1000268201_693b08cb0e.jpg
   │   ├── 1001773457_577c3a7d170.jpg
   │   └── ...
   ├── Flickr8k.token.txt
   └── ...
   ```

### 3. Training

```bash
# Train the model (this takes several hours)
python train.py
```

The training pipeline will:
1. Extract features from all images using InceptionV3
2. Process captions and create vocabulary
3. Train the CNN-LSTM captioning model
4. Save model artifacts for inference

### 4. Run the App

```bash
# Start the Streamlit app
streamlit run app.py
```

Visit `http://localhost:8501` to use the application.

## 📁 Project Structure

```
image-caption/
├── app.py                 # Main Streamlit application
├── train.py              # Training pipeline script
├── feature_extractor.py  # Image feature extraction
├── caption_model.py      # CNN-LSTM model implementation
├── requirements.txt      # Python dependencies
├── README.md            # Documentation
├── Flickr8k_Dataset/    # Training images
├── Flickr8k.token.txt   # Image captions
├── features.pkl         # Extracted image features
├── caption_model.h5     # Trained model
├── tokenizer.pkl        # Text tokenizer
└── max_length.pkl       # Maximum caption length
```

## 🧠 Model Architecture

### Feature Extractor
- **InceptionV3** pre-trained on ImageNet
- Outputs 2048-dimensional feature vectors
- Last layer removed for feature extraction

### Caption Generator
- **Embedding Layer**: Converts word indices to dense vectors
- **LSTM Layer**: Processes sequences and generates captions
- **Dense Layers**: Feature integration and output prediction
- **Attention Mechanism**: Focuses on relevant image regions

### Training Process
1. **Feature Extraction**: Each image → 2048-dim feature vector
2. **Sequence Processing**: Captions tokenized and padded
3. **Joint Training**: Features + sequences → caption predictions

## 🎮 How to Use

### Web Interface
1. **Upload Image**: Choose JPG, JPEG, or PNG files
2. **Adjust Settings**: 
   - Image enhancement (brightness, contrast, saturation)
   - Model parameters (confidence threshold, beam search)
   - Analysis options (features, attention, confidence)
3. **Generate Caption**: Click to analyze and describe the image
4. **View Results**: 
   - Generated caption with confidence scores
   - Feature analysis visualizations
   - Prediction confidence breakdown

### Advanced Features
- **Feature Analysis**: View extracted feature distributions and heatmaps
- **Confidence Scores**: See prediction confidence for each word
- **Image Enhancement**: Pre-process images for better results
- **Multiple Captions**: Generate alternative descriptions

## 📊 Performance Metrics

- **Training Time**: ~2-4 hours on GPU (20 epochs)
- **Inference Time**: <1 second per image
- **Model Size**: ~50MB (InceptionV3 + LSTM)
- **Vocabulary Size**: ~8000 words
- **Max Caption Length**: 34 tokens

## 🔧 Configuration

### Model Parameters
- **Embedding Dim**: 256
- **LSTM Units**: 256
- **Dropout Rate**: 0.5
- **Batch Size**: 64
- **Epochs**: 20

### Image Processing
- **Input Size**: 299x299 pixels
- **Color Channels**: RGB
- **Preprocessing**: InceptionV3 normalization

## 🚀 Deployment

### Local Deployment
```bash
streamlit run app.py --server.port 8501
```

### Cloud Deployment
1. **Streamlit Cloud**: Deploy directly from GitHub
2. **Heroku**: Use Docker container
3. **AWS**: Deploy on EC2 with GPU support

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 🧪 Testing

```bash
# Test feature extraction
python feature_extractor.py

# Test model loading
python -c "from caption_model import CaptionModel; cm = CaptionModel(); cm.load_model()"

# Test caption generation
python -c "from caption_model import CaptionModel; import numpy as np; cm = CaptionModel(); cm.load_model(); print(cm.predict_caption(np.random.rand(1, 2048)))"
```

## 🐛 Troubleshooting

### Common Issues

1. **Dataset Not Found**
   - Ensure Flickr8k dataset is properly downloaded
   - Check file paths in train.py

2. **Memory Issues**
   - Reduce batch size in training
   - Use smaller dataset subset for testing

3. **Model Not Loading**
   - Ensure training completed successfully
   - Check model files exist (caption_model.h5, tokenizer.pkl)

4. **Poor Caption Quality**
   - Increase training epochs
   - Use larger dataset
   - Fine-tune hyperparameters

### Performance Optimization

- **GPU Training**: Use CUDA-enabled GPU for faster training
- **Batch Processing**: Process multiple images simultaneously
- **Model Pruning**: Reduce model size for mobile deployment
- **Quantization**: Use INT8 quantization for inference

## 📈 Future Enhancements

- [ ] **Multiple Languages**: Support for caption generation in different languages
- [ ] **Style Control**: Generate captions with different styles (formal, casual, poetic)
- [ ] **Object Detection**: Integrate YOLO for better object recognition
- [ ] **Video Captioning**: Extend to video description generation
- [ ] **Interactive Editing**: Allow users to refine generated captions
- [ ] **Batch Processing**: Process multiple images simultaneously

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m "Add feature"`
4. Push to branch: `git push origin feature-name`
5. Create Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Flickr8k Dataset**: Provided by the University of Illinois at Urbana-Champaign
- **InceptionV3**: Google's pre-trained model
- **Streamlit**: Framework for web application development
- **TensorFlow/Keras**: Deep learning framework

## 📞 Support

For questions and support:
- Create an issue in the repository
- Check the troubleshooting section
- Review the documentation

---

**🖼️ Multimodal Image Captioning** - Where AI meets creativity!
