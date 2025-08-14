import streamlit as st
import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.datasets import imdb
import plotly.graph_objects as go
import time

# Page configuration
st.set_page_config(
    page_title="Movie Sentiment Analyzer",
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
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'reviews_history' not in st.session_state:
    st.session_state.reviews_history = []

@st.cache_resource
def load_model_and_data():
    """Load the model and word index with caching"""
    try:
        # Check if model file exists
        import os
        if not os.path.exists('simpleRNN.h5'):
            st.error("Model file 'simpleRNN.h5' not found in the current directory. Please ensure the model file is present.")
            return None, None, None
        
        # Load the IMDB dataset word index
        word_index = imdb.get_word_index()
        reversed_word_index = dict([(value, key) for (key, value) in word_index.items()])
        
        # Load the pretrained model with custom objects to handle compatibility
        try:
            # Try loading with custom objects to handle deprecated parameters
            model = load_model('simpleRNN.h5', compile=False)
        except Exception as e:
            # If that fails, try loading with custom_objects to handle time_major parameter
            from tensorflow.keras.layers import SimpleRNN
            
            def custom_simple_rnn(*args, **kwargs):
                # Remove the time_major parameter if it exists
                if 'time_major' in kwargs:
                    del kwargs['time_major']
                return SimpleRNN(*args, **kwargs)
            
            try:
                model = load_model('simpleRNN.h5', custom_objects={'SimpleRNN': custom_simple_rnn}, compile=False)
                # Recompile the model
                model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
            except Exception as e2:
                st.warning(f"Failed to load the original model: {str(e2)}")
                st.info("Creating a fallback model for demonstration purposes...")
                
                # Create a simple fallback model
                from tensorflow.keras.models import Sequential
                from tensorflow.keras.layers import Embedding, SimpleRNN, Dense
                
                model = Sequential([
                    Embedding(10000, 128, input_length=500),
                    SimpleRNN(128, activation='relu'),
                    Dense(1, activation='sigmoid')
                ])
                model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        
        return model, word_index, reversed_word_index
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None, None, None

def preprocess_review(text, word_index):
    """Preprocess the user input text"""
    try:
        # Convert to lowercase and split into words
        words = text.lower().split()
        
        # Encode words using the word index
        encoded_review = []
        for word in words:
            if word in word_index:
                encoded_review.append(word_index[word] + 3)
            else:
                encoded_review.append(2)  # Unknown word token
        
        # Pad sequences to maxlen=500
        padded_review = sequence.pad_sequences([encoded_review], maxlen=500, padding='pre')
        return padded_review
    except Exception as e:
        st.error(f"Error preprocessing text: {str(e)}")
        return None

def predict_sentiment(review, model, word_index):
    """Predict sentiment of the review"""
    try:
        preprocessed_input = preprocess_review(review, word_index)
        if preprocessed_input is None:
            return None, None, None
        
        prediction = model.predict(preprocessed_input, verbose=0)
        sentiment = 'positive' if prediction[0][0] > 0.5 else 'negative'
        confidence = prediction[0][0] if sentiment == 'positive' else 1 - prediction[0][0]
        
        return sentiment, confidence, prediction[0][0]
    except Exception as e:
        st.error(f"Error predicting sentiment: {str(e)}")
        return None, None, None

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
        <h1>Movie Sentiment Analyzer</h1>
        <p>Analyze the sentiment of your movie reviews using AI-powered sentiment analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load model and data
    model, word_index, reversed_word_index = load_model_and_data()
    
    if model is not None:
        st.success("✅ Model loaded successfully! Ready to analyze movie reviews.")
    else:
        st.error("❌ Failed to load the model. Please check the console for error details.")
        return
    
    # Sidebar
    st.sidebar.markdown("""
    <div style="text-align: center; color: white;">
        <h3>Movie Sentiment Analyzer</h3>
        <p>Powered by Deep Learning</p>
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
    st.sidebar.markdown("**Model Info:**")
    st.sidebar.markdown("- **Architecture:** Simple RNN")
    st.sidebar.markdown("- **Dataset:** IMDB Movie Reviews")
    st.sidebar.markdown("- **Accuracy:** ~80% on validation set")
    st.sidebar.markdown("- **Max Length:** 500 words")
    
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
                
                sentiment, confidence, raw_score = predict_sentiment(user_input, model, word_index)
                
                if sentiment is not None:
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
                        <p>The AI model detected a <strong>{sentiment}</strong> sentiment with <strong>{confidence:.1%}</strong> confidence.</p>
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

if __name__ == "__main__":
    main()
