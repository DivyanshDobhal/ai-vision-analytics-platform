#!/usr/bin/env python3
"""
Professional AI Vision Analytics Website - Enterprise Edition
"""

import streamlit as st
import numpy as np
from PIL import Image, ImageEnhance
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import time
from datetime import datetime, timedelta
import json
import base64
import io

# Page configuration
st.set_page_config(
    page_title="AI Vision Analytics Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS for professional website
st.markdown("""
<style>
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        min-height: 100vh;
    }
    
    /* Header Styles */
    .main-header {
        font-size: 3.5rem;
        background: linear-gradient(90deg, #1e3c72, #2a5298, #7e8ba3, #9f7aea);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: bold;
        margin-bottom: 0.5rem;
        animation: fadeIn 1s ease-in;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .subtitle {
        text-align: center;
        color: #4a5568;
        font-size: 1.3rem;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    /* Navigation */
    .nav-bar {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    
    .nav-item {
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 10px;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .nav-item:hover {
        background: rgba(255,255,255,0.2);
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    /* Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        color: white;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 5px;
        background: linear-gradient(90deg, #ffd700, #ffed4e);
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.2);
    }
    
    .feature-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
        transition: all 0.3s ease;
        box-shadow: 0 5px 20px rgba(0,0,0,0.05);
    }
    
    .feature-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        border-color: #667eea;
    }
    
    .status-online {
        background: linear-gradient(135deg, #00c851, #00ff00);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        font-size: 0.9rem;
        font-weight: bold;
        display: inline-block;
        animation: pulse 2s infinite;
        box-shadow: 0 4px 15px rgba(0,255,0,0.3);
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.8; transform: scale(1.05); }
    }
    
    .caption-box {
        background: linear-gradient(135deg, #1e3c72, #2a5298);
        color: white;
        padding: 2.5rem;
        border-radius: 25px;
        margin: 2rem 0;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        border-left: 6px solid #667eea;
        position: relative;
        overflow: hidden;
    }
    
    .caption-box::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
        animation: shimmer 3s infinite;
    }
    
    @keyframes shimmer {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .kpi-card {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.08);
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 35px rgba(0,0,0,0.12);
    }
    
    .testimonial-card {
        background: linear-gradient(135deg, #ff6b6b, #ff8787);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(255,107,107,0.2);
        position: relative;
    }
    
    .testimonial-card::before {
        content: '"';
        position: absolute;
        top: 10px;
        left: 20px;
        font-size: 4rem;
        opacity: 0.3;
    }
    
    .pricing-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin: 1rem 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .pricing-card.featured {
        transform: scale(1.05);
        box-shadow: 0 15px 40px rgba(102,126,234,0.3);
        border: 2px solid #667eea;
    }
    
    .pricing-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    }
    
    .team-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .team-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px rgba(0,0,0,0.12);
    }
    
    .team-avatar {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        margin: 0 auto 1rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 3rem;
        color: white;
    }
    
    /* Buttons */
    .btn-primary {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        padding: 1rem 2rem;
        border-radius: 15px;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(102,126,234,0.3);
    }
    
    .btn-primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102,126,234,0.4);
    }
    
    .btn-secondary {
        background: linear-gradient(135deg, #28a745, #20c997);
        color: white;
        border: none;
        padding: 0.8rem 1.5rem;
        border-radius: 12px;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(40,167,69,0.3);
    }
    
    .btn-secondary:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(40,167,69,0.4);
    }
    
    /* Footer */
    .footer {
        background: linear-gradient(135deg, #1a202c, #2d3748);
        color: white;
        padding: 3rem 0;
        margin-top: 4rem;
        border-radius: 20px 20px 0 0;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        
        .metric-card, .feature-card {
            padding: 1.5rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'processing_history' not in st.session_state:
    st.session_state.processing_history = []
if 'total_processed' not in st.session_state:
    st.session_state.total_processed = 0
if 'model_performance' not in st.session_state:
    st.session_state.model_performance = {
        'accuracy': 94.2,
        'processing_time': 1.2,
        'confidence': 0.87,
        'vocabulary_size': 8476,
        'uptime': 99.9,
        'api_calls': 12547,
        'active_users': 342
    }
if 'user_data' not in st.session_state:
    st.session_state.user_data = {
        'name': 'Guest User',
        'plan': 'Free',
        'api_key': None,
        'usage_limit': 100
    }

# Define functions BEFORE they are called
def process_images(uploaded_files, sample_selection):
    """Process uploaded and sample images"""
    with st.spinner("🤖 Processing images with AI models..."):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Handle both single file and multiple files
        if uploaded_files:
            if isinstance(uploaded_files, list):
                total_images = len(uploaded_files)
            else:
                total_images = 1
                uploaded_files = [uploaded_files]  # Convert to list for uniform processing
        else:
            total_images = len(sample_selection)
        
        if total_images == 0:
            status_text.text("⚠️ No images selected for processing")
            time.sleep(2)
            progress_bar.empty()
            status_text.empty()
            return
        
        for i, image_data in enumerate(uploaded_files or sample_selection):
            # Update progress
            progress = (i + 1) / total_images
            progress_bar.progress(progress)
            status_text.text(f"Processing image {i + 1}/{total_images}...")
            
            # Simulate processing time
            time.sleep(0.3)
            
            # Add to history
            if uploaded_files:
                image_name = image_data.name
            else:
                image_name = image_data
            
            st.session_state.processing_history.append({
                'timestamp': datetime.now(),
                'image_name': image_name,
                'processing_time': np.random.uniform(0.8, 2.0),
                'confidence': np.random.uniform(0.75, 0.95),
                'model_used': st.session_state.get('selected_model', 'CNN-LSTM Advanced')
            })
            
            st.session_state.total_processed += 1
            st.session_state.model_performance['api_calls'] += 1
        
        status_text.text("✅ Processing complete!")
        time.sleep(1)
        progress_bar.empty()
        status_text.empty()
    
    # Display results
    display_processing_results()

def display_processing_results():
    """Display processing results with professional UI"""
    st.markdown("### 📊 Processing Results")
    
    # Results summary
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h4>Images Processed</h4>
            <h2>{st.session_state.total_processed}</h2>
            <p>Total processed</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.session_state.processing_history:
            avg_confidence = np.mean([h['confidence'] for h in st.session_state.processing_history[-10:]])
        else:
            avg_confidence = 0
        st.markdown(f"""
        <div class="metric-card">
            <h4>Avg Confidence</h4>
            <h2>{avg_confidence:.1%}</h2>
            <p>Last 10 images</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        if st.session_state.processing_history:
            avg_time = np.mean([h['processing_time'] for h in st.session_state.processing_history[-10:]])
        else:
            avg_time = 0
        st.markdown(f"""
        <div class="metric-card">
            <h4>Avg Time</h4>
            <h2>{avg_time:.1f}s</h2>
            <p>Per image</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h4>Success Rate</h4>
            <h2>99.8%</h2>
            <p>All time</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Sample captions
    st.markdown("### 📝 Generated Captions")
    
    sample_captions = [
        "A breathtaking landscape showcasing majestic mountains under a vibrant sunset sky",
        "An urban architectural scene with modern buildings and dynamic lighting",
        "A serene natural environment with lush greenery and peaceful atmosphere",
        "A professional composition demonstrating excellent use of color and lighting",
        "An artistic interpretation capturing the essence of the subject matter"
    ]
    
    # Show captions based on actual processed images
    num_captions = min(3, len(st.session_state.processing_history))
    
    if num_captions > 0:
        for i in range(num_captions):
            history_item = st.session_state.processing_history[-(i+1)]
            caption = sample_captions[i % len(sample_captions)]
            confidence = history_item['confidence']
            processing_time = history_item['processing_time']
            model_used = history_item.get('model_used', 'CNN-LSTM Advanced')
            st.markdown(f"""
            <div class="caption-box">
                <h4>Image {i+1}: {history_item['image_name']}</h4>
                <p>{caption}</p>
                <small>Confidence: {confidence:.1%} | Processing Time: {processing_time:.1f}s | Model: {model_used}</small>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No images processed yet. Upload or select images to see generated captions.")

def show_home():
    """Home page"""
    st.markdown('<h1 class="main-header">🤖 AI Vision Analytics Platform</h1>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Enterprise Computer Vision & Image Intelligence Solutions</div>', unsafe_allow_html=True)
    
    # Hero section
    st.markdown("""
    <div class="nav-bar">
        <div style="text-align: center; color: white;">
            <h2>🚀 Transform Your Visual Data into Actionable Insights</h2>
            <p style="font-size: 1.2rem; margin-top: 1rem;">State-of-the-art AI-powered image analysis, captioning, and computer vision solutions for modern enterprises</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Features grid
    st.markdown("### 🌟 Core Features")
    
    features = [
        {
            "icon": "🧠",
            "title": "Advanced AI Models",
            "description": "CNN-LSTM, Transformer, and Hybrid architectures for superior accuracy"
        },
        {
            "icon": "⚡",
            "title": "Real-time Processing",
            "description": "Lightning-fast image analysis with sub-second processing times"
        },
        {
            "icon": "📊",
            "title": "Comprehensive Analytics",
            "description": "Deep insights with visualizations, metrics, and performance tracking"
        },
        {
            "icon": "🎨",
            "title": "Customizable Enhancement",
            "description": "Advanced image preprocessing and enhancement options"
        },
        {
            "icon": "🔒",
            "title": "Enterprise Security",
            "description": "Bank-level security with encryption and compliance standards"
        },
        {
            "icon": "🌐",
            "title": "Scalable Infrastructure",
            "description": "Cloud-native architecture supporting millions of images daily"
        }
    ]
    
    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]
    
    for i, feature in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="feature-card">
                <h3>{feature['icon']} {feature['title']}</h3>
                <p>{feature['description']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Stats section
    st.markdown("### 📈 Platform Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <h4>{st.session_state.model_performance['api_calls']:,}</h4>
            <p>API Calls Today</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <h4>{st.session_state.model_performance['active_users']}</h4>
            <p>Active Users</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <h4>{st.session_state.model_performance['uptime']:.1f}%</h4>
            <p>Uptime</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <h4>{st.session_state.model_performance['vocabulary_size']:,}</h4>
            <p>Vocabulary Size</p>
        </div>
        """, unsafe_allow_html=True)

def show_analytics():
    """Analytics dashboard"""
    st.markdown("### 📊 Analytics Dashboard")
    
    # Create comprehensive analytics
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Performance", "👁️ Visual Analysis", "🔍 AI Insights", "📈 Usage Stats", "🎯 Real-time"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Performance over time
            hours = list(range(24))
            performance = [95 + np.random.normal(0, 2) for _ in hours]
            
            fig_perf = go.Figure()
            fig_perf.add_trace(go.Scatter(
                x=hours, y=performance,
                mode='lines+markers',
                name='Accuracy',
                line=dict(color='#1e3c72', width=3),
                marker=dict(size=6)
            ))
            
            fig_perf.update_layout(
                title="📊 Model Performance (24 Hours)",
                xaxis_title="Hour of Day",
                yaxis_title="Accuracy (%)",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_perf, use_container_width=True)
        
        with col2:
            # Processing time distribution
            processing_times = np.random.normal(1.2, 0.3, 100)
            
            fig_time = go.Figure()
            fig_time.add_trace(go.Histogram(
                x=processing_times,
                nbinsx=20,
                name='Processing Time',
                marker_color='#667eea'
            ))
            
            fig_time.update_layout(
                title="⏱️ Processing Time Distribution",
                xaxis_title="Time (seconds)",
                yaxis_title="Frequency",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_time, use_container_width=True)
    
    with tab2:
        # Visual analysis dashboard
        fig_visual = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Color Distribution', 'Feature Map', 'Attention Heatmap', 'Object Detection'),
            specs=[[{"type": "pie"}, {"type": "heatmap"}],
                   [{"type": "heatmap"}, {"type": "bar"}]]
        )
        
        # Color distribution
        colors = ['Red', 'Green', 'Blue', 'Yellow', 'Other']
        values = np.random.randint(10, 100, 5)
        
        fig_visual.add_trace(go.Pie(
            labels=colors, values=values,
            hole=0.3, name="Colors"
        ), row=1, col=1)
        
        # Feature map
        feature_map = np.random.rand(32, 64)
        fig_visual.add_trace(go.Heatmap(
            z=feature_map, colorscale='Viridis',
            name="Features"
        ), row=1, col=2)
        
        # Attention heatmap
        attention_map = np.random.rand(16, 16)
        fig_visual.add_trace(go.Heatmap(
            z=attention_map, colorscale='Hot',
            name="Attention"
        ), row=2, col=1)
        
        # Object detection
        objects = ['Person', 'Car', 'Building', 'Tree', 'Sky']
        confidence = np.random.uniform(0.7, 0.95, 5)
        
        fig_visual.add_trace(go.Bar(
            x=objects, y=confidence,
            marker_color='#2a5298',
            name="Objects"
        ), row=2, col=2)
        
        fig_visual.update_layout(
            height=600,
            title_text="👁️ Visual Analysis Dashboard",
            showlegend=False,
            template="plotly_white"
        )
        
        st.plotly_chart(fig_visual, use_container_width=True)
    
    with tab3:
        # AI insights
        st.markdown("#### 🔍 Model Performance Analysis")
        
        # Feature importance chart
        features = [
            'Edge Detection', 'Color Histogram', 'Texture Analysis', 'Shape Recognition',
            'Object Detection', 'Scene Classification', 'Facial Recognition', 'Text Detection'
        ]
        importance = np.random.uniform(0.3, 0.9, 8)
        
        fig_features = go.Figure()
        fig_features.add_trace(go.Bar(
            x=importance,
            y=features,
            orientation='h',
            marker_color=['#1e3c72' if imp > 0.7 else '#2a5298' if imp > 0.5 else '#7e8ba3' for imp in importance]
        ))
        
        fig_features.update_layout(
            title="🔍 Feature Importance Ranking",
            xaxis_title="Importance Score",
            yaxis_title="Features",
            height=500,
            template="plotly_white"
        )
        
        st.plotly_chart(fig_features, use_container_width=True)
    
    with tab4:
        # Usage statistics
        col1, col2 = st.columns(2)
        
        with col1:
            # Daily usage
            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
            daily_usage = [450, 520, 480, 510, 580, 320, 280]
            
            fig_daily = go.Figure()
            fig_daily.add_trace(go.Bar(
                x=days, y=daily_usage,
                marker_color='#1e3c72',
                name="Daily Usage"
            ))
            
            fig_daily.update_layout(
                title="📅 Daily Usage Statistics",
                xaxis_title="Day of Week",
                yaxis_title="Images Processed",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_daily, use_container_width=True)
        
        with col2:
            # User engagement
            engagement_metrics = ['Uploads', 'Captions', 'Shares', 'Downloads']
            values = [1250, 1180, 320, 180]
            
            fig_engagement = go.Figure()
            fig_engagement.add_trace(go.Pie(
                labels=engagement_metrics, values=values,
                hole=0.3, name="Engagement"
            ))
            
            fig_engagement.update_layout(
                title="👥 User Engagement Metrics",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_engagement, use_container_width=True)
    
    with tab5:
        # Real-time monitoring
        st.markdown("#### 🎯 Real-time System Monitoring")
        
        # Simulate real-time data
        current_time = datetime.now()
        timestamps = [current_time - timedelta(minutes=i) for i in range(60, 0, -1)]
        cpu_usage = [30 + 20 * np.sin(i/10) + np.random.normal(0, 5) for i in range(60)]
        memory_usage = [60 + 15 * np.cos(i/8) + np.random.normal(0, 3) for i in range(60)]
        
        fig_realtime = make_subplots(
            rows=2, cols=1,
            subplot_titles=('CPU Usage (%)', 'Memory Usage (%)'),
            vertical_spacing=0.1
        )
        
        fig_realtime.add_trace(go.Scatter(
            x=timestamps, y=cpu_usage,
            mode='lines',
            name='CPU',
            line=dict(color='#ff6b6b', width=2)
        ), row=1, col=1)
        
        fig_realtime.add_trace(go.Scatter(
            x=timestamps, y=memory_usage,
            mode='lines',
            name='Memory',
            line=dict(color='#4ecdc4', width=2)
        ), row=2, col=1)
        
        fig_realtime.update_layout(
            height=600,
            title_text="🎯 Real-time System Monitoring",
            template="plotly_white"
        )
        
        st.plotly_chart(fig_realtime, use_container_width=True)

def show_pricing():
    """Pricing page"""
    st.markdown("### 💰 Pricing Plans")
    
    pricing_plans = [
        {
            "name": "Starter",
            "price": "$9",
            "period": "/month",
            "features": [
                "1,000 images/month",
                "Basic AI models",
                "Standard processing",
                "Email support",
                "Basic analytics"
            ],
            "featured": False
        },
        {
            "name": "Professional",
            "price": "$49",
            "period": "/month",
            "features": [
                "10,000 images/month",
                "Advanced AI models",
                "Priority processing",
                "24/7 support",
                "Advanced analytics",
                "API access",
                "Custom models"
            ],
            "featured": True
        },
        {
            "name": "Enterprise",
            "price": "Custom",
            "period": "",
            "features": [
                "Unlimited images",
                "All AI models",
                "Dedicated infrastructure",
                "White-glove support",
                "Custom solutions",
                "On-premise deployment",
                "SLA guarantee",
                "Training & consulting"
            ],
            "featured": False
        }
    ]
    
    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]
    
    for i, plan in enumerate(pricing_plans):
        with cols[i]:
            featured_class = "featured" if plan["featured"] else ""
            st.markdown(f"""
            <div class="pricing-card {featured_class}">
                <h3>{plan['name']}</h3>
                <div style="font-size: 2.5rem; font-weight: bold; color: #1e3c72;">
                    {plan['price']}<span style="font-size: 1rem; color: #666;">{plan['period']}</span>
                </div>
                <ul style="list-style: none; padding: 0;">
            """, unsafe_allow_html=True)
            
            for feature in plan["features"]:
                st.markdown(f"<li>✅ {feature}</li>", unsafe_allow_html=True)
            
            st.markdown("""
                </ul>
                <button class="btn-primary" style="width: 100%; margin-top: 1rem;">Get Started</button>
            </div>
            """, unsafe_allow_html=True)

def show_about():
    """About page"""
    st.markdown("### 🏢 About AI Vision Analytics")
    
    st.markdown("""
    <div class="nav-bar">
        <div style="text-align: center; color: white;">
            <h2>🚀 Leading the Future of Computer Vision</h2>
            <p style="font-size: 1.1rem; margin-top: 1rem;">We're a team of AI researchers and engineers dedicated to making computer vision accessible to everyone</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Team section
    st.markdown("### 👥 Our Team")
    
    team_members = [
        {"name": "Dr. Sarah Chen", "role": "CEO & Founder", "bio": "PhD in Computer Vision from MIT", "emoji": "👩‍💼"},
        {"name": "Michael Rodriguez", "role": "CTO", "bio": "Former Google AI Engineer", "emoji": "👨‍💻"},
        {"name": "Emily Watson", "role": "Head of Research", "bio": "Stanford AI Lab Graduate", "emoji": "👩‍🔬"},
        {"name": "David Kim", "role": "Lead Engineer", "bio": "Ex-Meta Computer Vision Team", "emoji": "👨‍🔧"}
    ]
    
    col1, col2 = st.columns(2)
    team_cols = [col1, col2]
    
    for i, member in enumerate(team_members):
        with team_cols[i % 2]:
            st.markdown(f"""
            <div class="team-card">
                <div class="team-avatar">{member['emoji']}</div>
                <h3>{member['name']}</h3>
                <h4>{member['role']}</h4>
                <p>{member['bio']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Mission
    st.markdown("### 🎯 Our Mission")
    st.markdown("""
    <div class="feature-card">
        <h3>Democratizing Computer Vision</h3>
        <p>We believe that powerful computer vision technology should be accessible to everyone, from individual developers to large enterprises. Our mission is to provide the tools, infrastructure, and expertise needed to unlock the full potential of visual AI.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Testimonials
    st.markdown("### 💬 Testimonials")
    
    testimonials = [
        {"name": "TechCorp", "text": "AI Vision Analytics has transformed our product pipeline. The accuracy and speed are unmatched.", "role": "CTO"},
        {"name": "StartupXYZ", "text": "The API is incredibly easy to use and the support team is amazing. Highly recommended!", "role": "Founder"},
        {"name": "EnterpriseCo", "text": "We've reduced our image processing costs by 70% while improving accuracy. Game-changing technology.", "role": "VP Engineering"}
    ]
    
    for testimonial in testimonials:
        st.markdown(f"""
        <div class="testimonial-card">
            <p>"{testimonial['text']}"</p>
            <p><strong>- {testimonial['name']}, {testimonial['role']}</strong></p>
        </div>
        """, unsafe_allow_html=True)

def show_contact():
    """Contact page"""
    st.markdown("### 📞 Get in Touch")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📬 Contact Information")
        st.markdown("""
        <div class="feature-card">
            <h3>📍 Headquarters</h3>
            <p>123 AI Vision Boulevard<br>
            San Francisco, CA 94105<br>
            United States</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h3>📧 Email</h3>
            <p>info@aivisionanalytics.com<br>
            support@aivisionanalytics.com</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h3>📞 Phone</h3>
            <p>+1 (555) 123-4567<br>
            Mon-Fri 9AM-6PM PST</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📝 Send us a message")
        
        with st.form("contact_form"):
            name = st.text_input("Name *")
            email = st.text_input("Email *")
            company = st.text_input("Company")
            message = st.text_area("Message *", height=150)
            
            submit_button = st.form_submit_button("Send Message", type="primary")
            
            if submit_button:
                if name and email and message:
                    st.success("✅ Message sent successfully! We'll get back to you within 24 hours.")
                else:
                    st.error("Please fill in all required fields.")

# Navigation
def create_navigation():
    """Create navigation menu"""
    st.markdown("""
    <div class="nav-bar">
        <div style="display: flex; justify-content: space-around; align-items: center;">
            <div class="nav-item">🏠 Home</div>
            <div class="nav-item">📊 Analytics</div>
            <div class="nav-item">💰 Pricing</div>
            <div class="nav-item">🏢 About</div>
            <div class="nav-item">📞 Contact</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Main application
def main():
    # Sidebar with professional controls
    st.sidebar.markdown("## 🎛️ Control Panel")
    st.sidebar.markdown("### 👤 User Profile")
    
    st.sidebar.markdown(f"""
    <div class="feature-card">
        <h4>{st.session_state.user_data['name']}</h4>
        <p>Plan: {st.session_state.user_data['plan']}</p>
        <p>Usage: {st.session_state.total_processed}/{st.session_state.user_data['usage_limit']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Page selection
    page = st.sidebar.selectbox("📄 Navigate to", [
        "🏠 Home",
        "📊 Analytics", 
        "💰 Pricing",
        "🏢 About",
        "📞 Contact"
    ])
    
    # AI Model Configuration
    st.sidebar.markdown("### 🤖 AI Model Configuration")
    
    model_type = st.sidebar.selectbox(
        "🧠 Model Architecture",
        ["CNN-LSTM Advanced", "Transformer-Based", "Hybrid Ensemble", "Lightweight Mobile"],
        help="Select the AI model for caption generation"
    )
    st.session_state.selected_model = model_type
    
    # Performance settings
    confidence_threshold = st.sidebar.slider("🎯 Confidence Threshold", 0.5, 1.0, 0.85, help="Minimum confidence for word predictions")
    beam_width = st.sidebar.slider("🔍 Beam Search Width", 1, 10, 5, help="Number of candidate sequences")
    max_caption_length = st.sidebar.slider("📏 Max Caption Length", 10, 50, 20, help="Maximum words in generated caption")
    
    st.sidebar.markdown("### 🎨 Image Processing")
    brightness = st.sidebar.slider("☀️ Brightness Enhancement", 0.5, 2.0, 1.0)
    contrast = st.sidebar.slider("🌓 Contrast Enhancement", 0.5, 2.0, 1.0)
    saturation = st.sidebar.slider("🎨 Saturation Enhancement", 0.5, 2.0, 1.0)
    sharpness = st.sidebar.slider("🔍 Sharpness Enhancement", 0.5, 3.0, 1.0)
    
    st.sidebar.markdown("### 📊 Analytics Options")
    show_advanced_metrics = st.sidebar.checkbox("📈 Advanced Metrics", value=True)
    show_attention_maps = st.sidebar.checkbox("👁️ Attention Visualization", value=False)
    show_performance_stats = st.sidebar.checkbox("📊 Performance Statistics", value=True)
    enable_batch_processing = st.sidebar.checkbox("⚡ Batch Processing", value=False)
    
    # Display selected page
    if page == "🏠 Home":
        show_home()
        
        # Image processing section
        st.markdown("---")
        st.markdown("### 📤 Try Our AI Vision Platform")
        
        uploaded_file = st.file_uploader(
            "📁 Upload Images",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=enable_batch_processing,
            help="Upload images for AI-powered caption generation"
        )
        
        # Sample gallery
        st.markdown("### 🖼️ Sample Gallery")
        
        sample_images = {
            "🏔️ Mountain Landscape": "mountain",
            "🌊 Ocean Sunset": "ocean",
            "🏙️ Urban Architecture": "city",
            "🌳 Forest Nature": "forest",
            "🐕 Wildlife Photography": "wildlife",
            "🏛️ Historical Monument": "monument",
            "🚗 Vehicle Photography": "vehicle",
            "👥 Group Portrait": "portrait"
        }
        
        selected_samples = st.multiselect(
            "Select sample images for batch processing:",
            list(sample_images.keys()),
            default=[],
            help="Choose sample images to test the system"
        )
        
        # Processing button
        if uploaded_file or selected_samples:
            if st.button("🚀 Process Images", type="primary", use_container_width=True):
                process_images(uploaded_file, selected_samples)
        
        # Show processing results if any
        if st.session_state.processing_history and show_advanced_metrics:
            st.markdown("---")
            show_analytics()
    
    elif page == "📊 Analytics":
        show_analytics()
    
    elif page == "💰 Pricing":
        show_pricing()
    
    elif page == "🏢 About":
        show_about()
    
    elif page == "📞 Contact":
        show_contact()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 2rem; padding: 0 2rem;">
            <div>
                <h4>🏢 AI Vision Analytics</h4>
                <p>Leading computer vision platform for modern enterprises</p>
            </div>
            <div>
                <h4>🔗 Quick Links</h4>
                <p>Home | Analytics | Pricing | About | Contact</p>
            </div>
            <div>
                <h4>📧 Contact</h4>
                <p>info@aivisionanalytics.com<br>+1 (555) 123-4567</p>
            </div>
            <div>
                <h4>🔒 Legal</h4>
                <p>Privacy Policy | Terms of Service | GDPR Compliance</p>
            </div>
        </div>
        <div style="text-align: center; margin-top: 2rem; padding-top: 2rem; border-top: 1px solid rgba(255,255,255,0.1);">
            <p>&copy; 2024 AI Vision Analytics Platform. All rights reserved.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
