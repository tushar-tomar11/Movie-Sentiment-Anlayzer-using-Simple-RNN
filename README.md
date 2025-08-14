# 🎬 Movie Sentiment Analyzer

A beautiful, interactive web application for analyzing movie review sentiments using deep learning. Built with Streamlit and powered by a Simple RNN neural network trained on the IMDB dataset.

## ✨ Features

- **🎯 AI-Powered Analysis**: Uses a pre-trained Simple RNN model for accurate sentiment prediction
- **🎨 Beautiful UI/UX**: Modern, movie-themed interface with gradients and animations
- **📊 Interactive Charts**: Beautiful confidence gauges and visualizations using Plotly
- **📝 Sample Reviews**: Pre-loaded sample reviews for quick testing
- **📚 Analysis History**: Track all your previous analyses
- **🎭 Movie Theme**: Cinematic design with movie-related styling and icons
- **📱 Responsive Design**: Works perfectly on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd SimpleRNN
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run main.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL manually

## 🎭 How to Use

1. **Enter a Movie Review**: Type or paste your movie review in the text area
2. **Click Analyze**: Press the "🎯 Analyze Sentiment" button
3. **View Results**: See the sentiment prediction, confidence score, and beautiful visualizations
4. **Try Samples**: Use the sample reviews in the sidebar for quick testing
5. **Track History**: View your analysis history at the bottom of the page

## 🧠 Model Information

- **Architecture**: Simple RNN (Recurrent Neural Network)
- **Dataset**: IMDB Movie Reviews (50,000 reviews)
- **Training**: Binary classification (Positive/Negative)
- **Accuracy**: ~80% on validation set
- **Input**: Text reviews (max 500 words)
- **Output**: Sentiment prediction with confidence score

## 📁 Project Structure

```
SimpleRNN/
├── main.py              # Main Streamlit application
├── simpleRNN.h5         # Pre-trained model file
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── embedding.ipynb      # Model training notebook
└── predictions.ipynb    # Prediction testing notebook
```

## 🔧 Technical Details

### Dependencies
- **Streamlit**: Web application framework
- **TensorFlow**: Deep learning framework
- **NumPy**: Numerical computing
- **Pandas**: Data manipulation
- **Plotly**: Interactive visualizations
- **Pillow**: Image processing

### Model Architecture
```
Input (500 words) → Embedding (128 dim) → Simple RNN (128 units) → Dense (1 unit, sigmoid)
```

### Preprocessing Pipeline
1. Text normalization (lowercase, tokenization)
2. Word encoding using IMDB vocabulary
3. Sequence padding to 500 words
4. Model prediction and confidence calculation

## 🎨 UI/UX Features

- **Gradient Backgrounds**: Beautiful blue-to-purple gradients
- **Movie Icons**: Cinema-themed emojis and icons
- **Interactive Elements**: Hover effects and smooth transitions
- **Responsive Layout**: Adapts to different screen sizes
- **Color Coding**: Green for positive, red for negative sentiments
- **Modern Cards**: Material design-inspired interface elements

## 🐛 Troubleshooting

### Common Issues

1. **Model Loading Error**
   - Ensure `simpleRNN.h5` is in the same directory as `main.py`
   - Check if the model file is corrupted

2. **Dependency Issues**
   - Update pip: `pip install --upgrade pip`
   - Install dependencies individually if needed

3. **Memory Issues**
   - Close other applications to free up RAM
   - The model requires approximately 15MB of memory

4. **Streamlit Issues**
   - Clear Streamlit cache: `streamlit cache clear`
   - Restart the application

### Performance Tips

- The first run may be slower due to model loading
- Subsequent predictions are faster due to caching
- Use shorter reviews for quicker analysis

## 🔮 Future Enhancements

- [ ] Support for multiple languages
- [ ] Batch review analysis
- [ ] Export results to PDF/CSV
- [ ] Advanced sentiment analysis (neutral, mixed)
- [ ] Movie recommendation system
- [ ] User authentication and profiles
- [ ] API endpoint for external integrations

## 📊 Sample Results

The application provides:
- **Sentiment Classification**: Positive or Negative
- **Confidence Score**: Percentage confidence in the prediction
- **Raw Score**: Raw model output (0-1)
- **Visual Charts**: Interactive confidence gauges
- **Review Summary**: Formatted analysis results

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the UI/UX
- Optimizing the model
- Adding new functionality

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- IMDB dataset for training data
- TensorFlow team for the deep learning framework
- Streamlit for the web application framework
- The open-source community for various libraries

---

**Made with ❤️ for movie lovers and AI enthusiasts**

*Enjoy analyzing your movie reviews! 🎬✨*
