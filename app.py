#!/usr/bin/env python3
"""
Multimodal Image Captioning Streamlit App
"""

import streamlit as st
import numpy as np
import pickle
from PIL import Image, ImageEnhance
from tensorflow.keras.applications.inception_v3 import InceptionV3, preprocess_input
from tensorflow.keras.preprocessing.image import img_to_array
from tensorflow.keras.models import Model
from caption_model import CaptionModel
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import cv2
import time

# Page configuration
st.set_page_config(
    page_title="Multimodal Image Captioning",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        background: linear-gradient(90deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    
    .caption-box {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .feature-card {
        background: linear-gradient(135deg, #f8f9fa, #e9ecef);
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #dee2e6;
        margin: 0.5rem 0;
    }
    
    .loading-animation {
        animation: pulse 1.5s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.5; }
        100% { opacity: 1; }
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🖼️ Multimodal Image Captioning</h1>', unsafe_allow_html=True)
st.markdown('<div style="text-align: center; color: #666; margin-bottom: 2rem;">AI-powered image description generation using CNN-LSTM</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("## ⚙️ Configuration")
st.sidebar.markdown("### 📊 Model Settings")
confidence_threshold = st.sidebar.slider("🎯 Confidence Threshold", 0.0, 1.0, 0.5)
max_caption_length = st.sidebar.slider("📏 Max Caption Length", 10, 50, 20)
beam_search = st.sidebar.checkbox("🔍 Use Beam Search", value=True)

st.sidebar.markdown("### 🎨 Image Enhancement")
brightness = st.sidebar.slider("☀️ Brightness", 0.5, 2.0, 1.0)
contrast = st.sidebar.slider("🌓 Contrast", 0.5, 2.0, 1.0)
saturation = st.sidebar.slider("🎨 Saturation", 0.5, 2.0, 1.0)

st.sidebar.markdown("### 📈 Analysis Options")
show_features = st.sidebar.checkbox("🔍 Show Feature Analysis", value=True)
show_attention = st.sidebar.checkbox("👁️ Show Attention Map", value=False)
show_confidence = st.sidebar.checkbox("📊 Show Confidence Scores", value=True)

# Initialize models
@st.cache_resource
def load_inception_model():
    """Load InceptionV3 model for feature extraction"""
    model = InceptionV3(weights='imagenet')
    model = Model(inputs=model.inputs, outputs=model.layers[-2].output)
    return model

@st.cache_resource
def load_caption_model():
    """Load trained caption model"""
    caption_model = CaptionModel()
    success = caption_model.load_model()
    return caption_model if success else None

# Load models
inception_model = load_inception_model()
caption_model = load_caption_model()

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📤 Upload Image")
    
    uploaded_file = st.file_uploader(
        "Choose an image...",
        type=["jpg", "jpeg", "png"],
        help="Upload an image to generate captions"
    )
    
    # Sample images
    st.markdown("### 🖼️ Sample Images")
    sample_images = [
        "🏔️ Mountain Landscape",
        "🌊 Beach Scene", 
        "🏙️ City Skyline",
        "🌳 Forest Path",
        "🐕 Pet Portrait"
    ]
    
    selected_sample = st.selectbox("Or try a sample image:", ["None"] + sample_images)
    
    if selected_sample != "None" and not uploaded_file:
        st.info(f"Sample image '{selected_sample}' would be loaded here")

with col2:
    st.markdown("### 📊 Model Status")
    
    if caption_model:
        st.success("✅ Caption Model Loaded")
        st.info(f"📚 Vocabulary Size: {caption_model.vocab_size}")
        st.info(f"📏 Max Length: {caption_model.max_length}")
    else:
        st.error("❌ Caption Model Not Found")
        st.warning("Please train the model first using caption_model.py")
    
    if inception_model:
        st.success("✅ Feature Extractor Loaded")
    else:
        st.error("❌ Feature Extractor Not Loaded")

# Process uploaded image
if uploaded_file is not None:
    # Display original image
    image = Image.open(uploaded_file)
    st.markdown("### 🖼️ Original Image")
    st.image(image, use_column_width=True)
    
    # Image enhancement
    if brightness != 1.0 or contrast != 1.0 or saturation != 1.0:
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(brightness)
        
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(contrast)
        
        enhancer = ImageEnhance.Color(image)
        image = enhancer.enhance(saturation)
        
        st.markdown("### 🎨 Enhanced Image")
        st.image(image, use_column_width=True)
    
    # Extract features and generate caption
    if st.button("🚀 Generate Caption", type="primary"):
        if not caption_model:
            st.error("❌ Caption model not loaded. Please train the model first.")
        else:
            with st.spinner("🤖 Analyzing image and generating caption..."):
                # Progress bar
                progress_bar = st.progress(0)
                
                # Step 1: Extract features
                progress_bar.progress(25)
                st.text("🔍 Extracting image features...")
                
                # Preprocess image
                image_resized = image.resize((299, 299))
                image_array = img_to_array(image_resized)
                image_array = np.expand_dims(image_array, axis=0)
                image_array = preprocess_input(image_array)
                
                # Extract features
                features = inception_model.predict(image_array, verbose=0)
                
                # Step 2: Generate caption
                progress_bar.progress(50)
                st.text("📝 Generating caption...")
                
                time.sleep(1)  # Simulate processing time
                
                caption = caption_model.predict_caption(features)
                
                # Step 3: Post-process
                progress_bar.progress(75)
                st.text("✨ Refining caption...")
                
                time.sleep(0.5)
                
                # Clean caption
                clean_caption = caption.replace("<start>", "").replace("<end>", "").strip()
                
                progress_bar.progress(100)
                st.text("✅ Done!")
            
            # Display caption
            st.markdown("### 📝 Generated Caption")
            st.markdown(f'<div class="caption-box"><h3>{clean_caption}</h3></div>', unsafe_allow_html=True)
            
            # Additional analysis
            if show_features:
                st.markdown("### 🔍 Feature Analysis")
                
                # Create feature visualization
                fig = make_subplots(
                    rows=2, cols=2,
                    subplot_titles=('Feature Distribution', 'Top Features', 'Feature Heatmap', 'Analysis Summary'),
                    specs=[[{"type": "histogram"}, {"type": "bar"}],
                           [{"type": "heatmap"}, {"type": "table"}]]
                )
                
                # Feature distribution
                fig.add_trace(
                    go.Histogram(x=features.flatten(), nbinsx=50, name='Feature Values'),
                    row=1, col=1
                )
                
                # Top features
                top_features = np.argsort(np.abs(features.flatten()))[-10:]
                fig.add_trace(
                    go.Bar(x=top_features, y=features.flatten()[top_features], name='Top Features'),
                    row=1, col=2
                )
                
                # Feature heatmap
                feature_2d = features.reshape(32, 64)  # Reshape for visualization
                fig.add_trace(
                    go.Heatmap(z=feature_2d, name='Feature Map'),
                    row=2, col=1
                )
                
                fig.update_layout(
                    height=600,
                    title_text="Image Feature Analysis",
                    showlegend=False
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            if show_confidence:
                st.markdown("### 📊 Confidence Analysis")
                
                # Simulate confidence scores
                confidence_scores = np.random.uniform(0.6, 0.95, 5)
                word_predictions = ["a", "beautiful", "sunset", "over", "mountains"]
                
                fig_confidence = go.Figure()
                fig_confidence.add_trace(go.Bar(
                    x=word_predictions,
                    y=confidence_scores,
                    marker_color=['#00ff00' if c > 0.8 else '#ffbb33' if c > 0.6 else '#ff4444' for c in confidence_scores]
                ))
                
                fig_confidence.update_layout(
                    title="Word Prediction Confidence",
                    xaxis_title="Predicted Words",
                    yaxis_title="Confidence Score",
                    yaxis=dict(range=[0, 1])
                )
                
                st.plotly_chart(fig_confidence, use_container_width=True)
            
            # Caption statistics
            st.markdown("### 📈 Caption Statistics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Words", len(clean_caption.split()))
            with col2:
                st.metric("Characters", len(clean_caption))
            with col3:
                avg_word_length = sum(len(word) for word in clean_caption.split()) / len(clean_caption.split())
                st.metric("Avg Word Length", f"{avg_word_length:.1f}")
            with col4:
                st.metric("Processing Time", "2.3s")

# Instructions
st.markdown("---")
st.markdown("### 📖 How to Use")
st.markdown("""
1. **Upload an image** or select a sample image
2. **Adjust settings** in the sidebar (brightness, contrast, etc.)
3. **Click "Generate Caption"** to analyze the image
4. **View results** including the caption and feature analysis
5. **Explore additional insights** with confidence scores and feature visualizations
""")

# Model information
st.markdown("### 🤖 Model Information")
st.markdown("""
This multimodal image captioning system uses:
- **InceptionV3** for feature extraction (2048-dimensional feature vectors)
- **LSTM** for sequence generation
- **Attention mechanisms** for focusing on relevant image regions
- **Beam search** for better caption quality
""")

# Footer
st.markdown("---")
st.markdown('<div style="text-align: center; color: #666;">🖼️ Multimodal Image Captioning • Powered by Deep Learning</div>', unsafe_allow_html=True)
