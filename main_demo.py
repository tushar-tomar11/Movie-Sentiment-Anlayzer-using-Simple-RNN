import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import time
import random

# Page configuration
st.set_page_config(
    page_title="Movie Sentiment Analyzer - Demo",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for movie theme
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    .movie-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    .sentiment-positive {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 1.2rem;
        font-weight: bold;
    }
    .sentiment-negative {
        background: linear-gradient(135deg, #f44336 0%, #da190b 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 1.2rem;
        font-weight: bold;
    }
    .demo-notice {
        background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'reviews_history' not in st.session_state:
    st.session_state.reviews_history = []

def demo_sentiment_analysis(text):
    """Demo sentiment analysis function that simulates AI predictions"""
    # Simple keyword-based sentiment analysis for demo purposes
    text_lower = text.lower()
    
    # Positive keywords
    positive_words = ['amazing', 'fantastic', 'brilliant', 'excellent', 'outstanding', 
                     'superb', 'wonderful', 'great', 'good', 'love', 'enjoyed', 
                     'beautiful', 'stunning', 'perfect', 'best', 'awesome', 'incredible']
    
    # Negative keywords
    negative_words = ['terrible', 'awful', 'horrible', 'bad', 'worst', 'disappointing',
                     'boring', 'waste', 'poor', 'hate', 'dislike', 'dull', 'mediocre']
    
    # Count positive and negative words
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    # Calculate sentiment score
    if positive_count == 0 and negative_count == 0:
        # Neutral sentiment for reviews without clear keywords
        base_score = 0.5
        # Add some randomness to make it more realistic
        noise = random.uniform(-0.2, 0.2)
        score = max(0.0, min(1.0, base_score + noise))
    else:
        # Calculate score based on keyword ratio
        total_keywords = positive_count + negative_count
        if positive_count > negative_count:
            score = 0.5 + (positive_count / total_keywords) * 0.4 + random.uniform(0, 0.1)
        else:
            score = 0.5 - (negative_count / total_keywords) * 0.4 - random.uniform(0, 0.1)
        score = max(0.0, min(1.0, score))
    
    # Determine sentiment
    sentiment = 'positive' if score > 0.5 else 'negative'
    confidence = score if sentiment == 'positive' else 1 - score
    
    return sentiment, confidence, score

def create_confidence_chart(confidence_score, sentiment):
    """Create a beautiful confidence chart"""
    fig = go.Figure()
    
    # Create gauge chart
    fig.add_trace(go.Indicator(
        mode="gauge+number+delta",
        value=confidence_score * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"Confidence: {confidence_score:.1%}"},
        delta={'reference': 50},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "#4CAF50" if sentiment == 'positive' else "#f44336"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 100], 'color': "gray"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20),
        font={'color': "darkblue", 'family': "Arial"}
    )
    
    return fig

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>Movie Sentiment Analyzer - Demo Version</h1>
        <p>Experience the power of AI-powered sentiment analysis for movie reviews</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Demo notice
    st.markdown("""
    <div class="demo-notice">
        <h4>Demo Mode Active</h4>
        <p>This is a demonstration version using simulated AI analysis. The full version requires the trained model file.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.markdown("""
    <div style="text-align: center; color: white;">
        <h3>Movie Sentiment Analyzer</h3>
        <p>Demo Version</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # Sample reviews
    st.sidebar.markdown("**Sample Reviews to Try:**")
    sample_reviews = [
        "This movie was absolutely fantastic! The acting was superb and the plot was engaging.",
        "Terrible film. Boring plot and bad acting. Waste of time.",
        "An amazing cinematic experience with stunning visuals and great storytelling.",
        "The movie was okay, nothing special but not bad either.",
        "Outstanding performance by the cast. Highly recommended!"
    ]
    
    for i, review in enumerate(sample_reviews):
        if st.sidebar.button(f"Sample {i+1}", key=f"sample_{i}"):
            st.session_state.sample_text = review
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Demo Info:**")
    st.sidebar.markdown("- **Mode:** Demo (Simulated AI)")
    st.sidebar.markdown("- **Analysis:** Keyword-based sentiment")
    st.sidebar.markdown("- **Features:** Full UI/UX demonstration")
    st.sidebar.markdown("- **Purpose:** Showcase the interface design")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Enter Your Movie Review")
        
        # Text input with sample text
        if 'sample_text' in st.session_state:
            user_input = st.text_area(
                "Movie Review",
                value=st.session_state.sample_text,
                height=150,
                placeholder="Write your movie review here... (e.g., 'This movie was absolutely fantastic!')"
            )
            # Clear the sample text after use
            del st.session_state.sample_text
        else:
            user_input = st.text_area(
                "Movie Review",
                height=150,
                placeholder="Write your movie review here... (e.g., 'This movie was absolutely fantastic!')"
            )
        
        # Analyze button
        col_btn1, col_btn2 = st.columns([1, 1])
        with col_btn1:
            analyze_btn = st.button("Analyze Sentiment", type="primary", use_container_width=True)
        with col_btn2:
            if st.button("Clear", use_container_width=True):
                st.rerun()
    
    with col2:
        st.markdown("### Quick Tips")
        st.markdown("""
        **For Better Results:**
        - Write detailed reviews
        - Use emotional language
        - Include specific opinions
        - Mention acting, plot, direction
        
        **Example Keywords:**
        - Positive: amazing, fantastic, brilliant, excellent
        - Negative: terrible, boring, awful, disappointing
        """)
    
    # Analysis section
    if analyze_btn and user_input:
        if len(user_input.strip()) < 10:
            st.warning("Please write a longer review (at least 10 characters) for better analysis.")
        else:
            with st.spinner("Analyzing your review..."):
                # Add a small delay for better UX
                time.sleep(0.5)
                
                sentiment, confidence, raw_score = demo_sentiment_analysis(user_input)
                
                # Store in history
                st.session_state.reviews_history.append({
                    'review': user_input[:100] + "..." if len(user_input) > 100 else user_input,
                    'sentiment': sentiment,
                    'confidence': confidence,
                    'timestamp': time.strftime("%H:%M:%S")
                })
                
                # Display results
                st.markdown("---")
                st.markdown("### Analysis Results")
                
                # Sentiment display
                if sentiment == 'positive':
                    st.markdown("""
                    <div class="sentiment-positive">
                        POSITIVE SENTIMENT
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="sentiment-negative">
                        NEGATIVE SENTIMENT
                    </div>
                    """, unsafe_allow_html=True)
                
                # Confidence chart
                st.plotly_chart(create_confidence_chart(confidence, sentiment), use_container_width=True)
                
                # Detailed metrics
                col_met1, col_met2, col_met3 = st.columns(3)
                with col_met1:
                    st.metric("Confidence", f"{confidence:.1%}")
                with col_met2:
                    st.metric("Raw Score", f"{raw_score:.3f}")
                with col_met3:
                    st.metric("Sentiment", sentiment.title())
                
                # Review summary
                st.markdown("### Review Summary")
                st.markdown(f"""
                <div class="movie-card">
                    <h4>Your Review:</h4>
                    <p><em>"{user_input}"</em></p>
                    <h4>Analysis:</h4>
                    <p>The demo analyzer detected a <strong>{sentiment}</strong> sentiment with <strong>{confidence:.1%}</strong> confidence.</p>
                    <p><small><em>Note: This is a demo using simulated AI analysis. Real results would come from the trained neural network.</em></small></p>
                </div>
                """, unsafe_allow_html=True)
    
    # History section
    if st.session_state.reviews_history:
        st.markdown("---")
        st.markdown("### Analysis History")
        
        # Display history in a nice format
        for i, record in enumerate(reversed(st.session_state.reviews_history)):
            col_h1, col_h2, col_h3 = st.columns([3, 1, 1])
            with col_h1:
                st.markdown(f"**{record['review']}**")
            with col_h2:
                if record['sentiment'] == 'positive':
                    st.markdown("Positive")
                else:
                    st.markdown("Negative")
            with col_h3:
                st.markdown(f"{record['confidence']:.1%}")
        
        # Clear history button
        if st.button("Clear History"):
            st.session_state.reviews_history = []
            st.rerun()
    
    # Footer with instructions
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <h4>Ready to Use the Full Version?</h4>
        <p>To use the actual AI model:</p>
        <ol style="text-align: left; display: inline-block;">
            <li>Ensure <code>simpleRNN.h5</code> is in the same directory</li>
            <li>Run <code>streamlit run main.py</code> instead</li>
            <li>Experience real AI-powered sentiment analysis!</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
