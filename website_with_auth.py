#!/usr/bin/env python3
"""
Professional AI Vision Analytics Website with Authentication - Enterprise Edition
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
import hashlib
import jwt
from functools import wraps

# Page configuration
st.set_page_config(
    page_title="AI Vision Analytics Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS for professional website with authentication
st.markdown("""
<style>
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        min-height: 100vh;
    }
    
    /* Authentication Styles */
    .login-container {
        max-width: 400px;
        margin: 2rem auto;
        padding: 2rem;
        background: white;
        border-radius: 20px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .login-header {
        font-size: 2rem;
        color: #1e3c72;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    
    .auth-input {
        width: 100%;
        padding: 1rem;
        margin: 0.5rem 0;
        border: 2px solid #e2e8f0;
        border-radius: 10px;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .auth-input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102,126,234,0.1);
    }
    
    .auth-button {
        width: 100%;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 10px;
        font-size: 1.1rem;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
        margin-top: 1rem;
    }
    
    .auth-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102,126,234,0.3);
    }
    
    .user-profile {
        background: linear-gradient(135deg, #ffffff, #f8f9fa);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
    }
    
    .logout-button {
        background: linear-gradient(135deg, #dc3545, #c82333);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        font-size: 0.9rem;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        margin-top: 1rem;
    }
    
    .logout-button:hover {
        transform: translateY(-1px);
        box-shadow: 0 5px 15px rgba(220,53,69,0.3);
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

# Authentication System
class AuthSystem:
    def __init__(self):
        self.users = {
            "admin@demo.com": {
                "password": self.hash_password("admin123"),
                "name": "Admin User",
                "role": "admin",
                "plan": "Enterprise",
                "api_key": "sk-admin-key-12345",
                "usage_limit": 10000,
                "created_at": datetime(2024, 1, 1)
            },
            "user@demo.com": {
                "password": self.hash_password("user123"),
                "name": "Demo User",
                "role": "user",
                "plan": "Professional",
                "api_key": "sk-user-key-67890",
                "usage_limit": 1000,
                "created_at": datetime(2024, 2, 15)
            },
            "guest@demo.com": {
                "password": self.hash_password("guest123"),
                "name": "Guest User",
                "role": "guest",
                "plan": "Starter",
                "api_key": "sk-guest-key-11111",
                "usage_limit": 100,
                "created_at": datetime(2024, 3, 1)
            }
        }
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password, hashed_password):
        """Verify password against hash"""
        return self.hash_password(password) == hashed_password
    
    def authenticate(self, email, password):
        """Authenticate user"""
        if email in self.users:
            user = self.users[email]
            if self.verify_password(password, user["password"]):
                return user
        return None
    
    def get_user_by_email(self, email):
        """Get user by email"""
        return self.users.get(email)
    
    def create_token(self, user):
        """Create JWT token for user"""
        payload = {
            "email": email,
            "name": user["name"],
            "role": user["role"],
            "plan": user["plan"],
            "exp": datetime.utcnow() + timedelta(hours=24)
        }
        # Simple token generation (in production, use proper JWT)
        token = base64.b64encode(json.dumps(payload).encode()).decode()
        return token
    
    def verify_token(self, token):
        """Verify JWT token"""
        try:
            payload = json.loads(base64.b64decode(token.encode()).decode())
            exp = datetime.fromisoformat(payload["exp"].replace('Z', '+00:00'))
            if datetime.utcnow() < exp:
                return payload
        except:
            pass
        return None

# Initialize auth system
auth_system = AuthSystem()

# Authentication decorator
def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_token' not in st.session_state or not st.session_state.user_token:
            st.error("Please login to access this page")
            st.stop()
        
        user_data = auth_system.verify_token(st.session_state.user_token)
        if not user_data:
            st.error("Session expired. Please login again.")
            st.session_state.clear()
            st.experimental_rerun()
        
        st.session_state.current_user = user_data
        return f(*args, **kwargs)
    return wrapper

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

# Login page
def show_login():
    """Display login page"""
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    
    st.markdown('<h1 class="login-header">🤖 AI Vision Analytics</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: #666; margin-bottom: 2rem;">Enterprise Computer Vision Platform</p>', unsafe_allow_html=True)
    
    with st.form("login_form"):
        email = st.text_input("📧 Email", placeholder="Enter your email", key="login_email")
        password = st.text_input("🔒 Password", type="password", placeholder="Enter your password", key="login_password")
        
        submitted = st.form_submit_button("🚀 Login", type="primary")
        
        if submitted:
            if email and password:
                user = auth_system.authenticate(email, password)
                if user:
                    # Create session token
                    token = auth_system.create_token(user)
                    st.session_state.user_token = token
                    st.session_state.current_user = {
                        "email": email,
                        "name": user["name"],
                        "role": user["role"],
                        "plan": user["plan"],
                        "api_key": user["api_key"],
                        "usage_limit": user["usage_limit"]
                    }
                    st.success("✅ Login successful! Redirecting...")
                    time.sleep(1)
                    st.experimental_rerun()
                else:
                    st.error("❌ Invalid email or password")
            else:
                st.error("Please fill in all fields")
    
    # Demo credentials
    st.markdown("---")
    st.markdown("### 🎯 Demo Credentials")
    st.markdown("""
    <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px; margin-top: 1rem;">
        <p><strong>Admin Account:</strong><br>
        Email: admin@demo.com<br>
        Password: admin123</p>
        <p><strong>User Account:</strong><br>
        Email: user@demo.com<br>
        Password: user123</p>
        <p><strong>Guest Account:</strong><br>
        Email: guest@demo.com<br>
        Password: guest123</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Logout function
def logout():
    """Logout user"""
    if 'user_token' in st.session_state:
        del st.session_state.user_token
    if 'current_user' in st.session_state:
        del st.session_state.current_user
    st.experimental_rerun()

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
        
        # Check usage limits
        user = st.session_state.current_user
        if st.session_state.total_processed >= user['usage_limit']:
            st.error(f"❌ Usage limit reached ({user['usage_limit']} images). Upgrade your plan for more.")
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
                'model_used': st.session_state.get('selected_model', 'CNN-LSTM Advanced'),
                'user_email': user['email']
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
        user = st.session_state.current_user
        usage_percentage = (st.session_state.total_processed / user['usage_limit']) * 100
        st.markdown(f"""
        <div class="metric-card">
            <h4>Usage</h4>
            <h2>{usage_percentage:.1f}%</h2>
            <p>{st.session_state.total_processed}/{user['usage_limit']}</p>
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

@require_auth
def show_home():
    """Home page (authenticated)"""
    user = st.session_state.current_user
    
    st.markdown('<h1 class="main-header">🤖 AI Vision Analytics Platform</h1>', unsafe_allow_html=True)
    st.markdown(f'<div class="subtitle">Welcome back, {user["name"]}! 🎉</div>', unsafe_allow_html=True)
    
    # Hero section
    st.markdown(f"""
    <div class="nav-bar">
        <div style="text-align: center; color: white;">
            <h2>🚀 Transform Your Visual Data into Actionable Insights</h2>
            <p style="font-size: 1.2rem; margin-top: 1rem;">Your {user['plan']} plan is active with {user['usage_limit'] - st.session_state.total_processed} credits remaining</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Features grid
    st.markdown("### 🌟 Your Dashboard Features")
    
    features = [
        {
            "icon": "🧠",
            "title": "Advanced AI Models",
            "description": "CNN-LSTM, Transformer, and Hybrid architectures"
        },
        {
            "icon": "⚡",
            "title": "Real-time Processing",
            "description": "Lightning-fast image analysis"
        },
        {
            "icon": "📊",
            "title": "Comprehensive Analytics",
            "description": "Deep insights with visualizations"
        },
        {
            "icon": "🎨",
            "title": "Customizable Enhancement",
            "description": "Advanced image preprocessing"
        },
        {
            "icon": "🔒",
            "title": "Enterprise Security",
            "description": "Bank-level security and encryption"
        },
        {
            "icon": "🌐",
            "title": "Scalable Infrastructure",
            "description": "Cloud-native architecture"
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
    st.markdown("### 📈 Your Platform Statistics")
    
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
        remaining = user['usage_limit'] - st.session_state.total_processed
        st.markdown(f"""
        <div class="kpi-card">
            <h4>{remaining:,}</h4>
            <p>Credits Remaining</p>
        </div>
        """, unsafe_allow_html=True)

@require_auth
def show_analytics():
    """Analytics dashboard (authenticated)"""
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
        user = st.session_state.current_user
        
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
            # User usage breakdown
            usage_labels = ['Used', 'Remaining']
            usage_values = [st.session_state.total_processed, user['usage_limit'] - st.session_state.total_processed]
            
            fig_usage = go.Figure()
            fig_usage.add_trace(go.Pie(
                labels=usage_labels, values=usage_values,
                hole=0.3, name="Usage"
            ))
            
            fig_usage.update_layout(
                title=f"👤 {user['name']}'s Usage",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_usage, use_container_width=True)
    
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

@require_auth
def show_profile():
    """User profile page"""
    user = st.session_state.current_user
    
    st.markdown("### 👤 User Profile")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div class="user-profile">
            <h3>👤 {user['name']}</h3>
            <p><strong>Email:</strong> {user['email']}</p>
            <p><strong>Role:</strong> {user['role'].title()}</p>
            <p><strong>Plan:</strong> {user['plan']}</p>
            <p><strong>API Key:</strong> {user['api_key']}</p>
            <p><strong>Member Since:</strong> {auth_system.get_user_by_email(user['email'])['created_at'].strftime('%B %d, %Y')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Usage statistics
        st.markdown("### 📊 Usage Statistics")
        
        usage_percentage = (st.session_state.total_processed / user['usage_limit']) * 100
        remaining = user['usage_limit'] - st.session_state.total_processed
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Images Processed", st.session_state.total_processed)
        with col2:
            st.metric("Credits Remaining", remaining)
        with col3:
            st.metric("Usage Percentage", f"{usage_percentage:.1f}%")
        
        # Progress bar
        st.markdown("### 📈 Usage Progress")
        st.progress(usage_percentage / 100)
        st.markdown(f"<p style='text-align: center;'>{st.session_state.total_processed:,} / {user['usage_limit']:,} images</p>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🔧 Account Settings")
        
        # Plan information
        plan_features = {
            "Starter": ["1,000 images/month", "Basic AI models", "Email support"],
            "Professional": ["10,000 images/month", "Advanced AI models", "24/7 support", "API access"],
            "Enterprise": ["Unlimited images", "All AI models", "Dedicated support", "Custom solutions"]
        }
        
        st.markdown(f"""
        <div class="feature-card">
            <h4>Current Plan: {user['plan']}</h4>
            <ul>
        """, unsafe_allow_html=True)
        
        for feature in plan_features.get(user['plan'], []):
            st.markdown(f"<li>✅ {feature}</li>", unsafe_allow_html=True)
        
        st.markdown("""
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Upgrade button
        if user['plan'] != "Enterprise":
            st.button("🚀 Upgrade Plan", type="primary", use_container_width=True)
        
        # Logout button
        if st.button("🚪 Logout", use_container_width=True):
            logout()

# Main application
def main():
    # Check if user is authenticated
    if 'user_token' not in st.session_state or not st.session_state.user_token:
        show_login()
        return
    
    # Verify token
    user_data = auth_system.verify_token(st.session_state.user_token)
    if not user_data:
        show_login()
        return
    
    st.session_state.current_user = user_data
    
    # Sidebar with user info and navigation
    st.sidebar.markdown("## 👤 User Profile")
    
    user = st.session_state.current_user
    st.sidebar.markdown(f"""
    <div class="user-profile">
        <h4>{user['name']}</h4>
        <p>{user['email']}</p>
        <p>Plan: {user['plan']}</p>
        <p>Usage: {st.session_state.total_processed}/{user['usage_limit']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Page selection
    page = st.sidebar.selectbox("📄 Navigate to", [
        "🏠 Dashboard",
        "📊 Analytics", 
        "👤 Profile"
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
    if page == "🏠 Dashboard":
        show_home()
        
        # Image processing section
        st.markdown("---")
        st.markdown("### 📤 Process Images")
        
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
    
    elif page == "👤 Profile":
        show_profile()
    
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
                <p>Dashboard | Analytics | Profile</p>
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
