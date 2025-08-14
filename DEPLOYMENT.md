# 🚀 Streamlit Cloud Deployment Guide

## Prerequisites
- ✅ GitHub repository with your code
- ✅ Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))

## Step-by-Step Deployment

### 1. Sign Up for Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign in with GitHub"
3. Authorize Streamlit Cloud to access your GitHub account

### 2. Deploy Your App
1. Click "New app" button
2. Fill in the deployment form:
   - **Repository**: Select your GitHub repository
   - **Branch**: `main` (or `master`)
   - **Main file path**: `main.py`
   - **App URL**: Leave blank (auto-generated)
   - **Advanced settings**: Leave as default

### 3. Click "Deploy"
- Streamlit Cloud will automatically:
  - Install dependencies from `requirements.txt`
  - Build your app
  - Deploy it to a public URL

### 4. Access Your Deployed App
- Your app will be available at: `https://your-app-name.streamlit.app`
- Share this URL with others!

## 🔧 Configuration Files

### `.streamlit/config.toml`
- Customizes the appearance and behavior of your app
- Already configured for optimal deployment

### `requirements.txt`
- Lists all Python dependencies
- Optimized with specific versions for Streamlit Cloud

## 📱 App Features After Deployment

- **Public Access**: Anyone can use your app
- **Automatic Updates**: Deployments update when you push to GitHub
- **Scalability**: Handles multiple users simultaneously
- **Mobile Friendly**: Responsive design works on all devices

## 🚨 Important Notes

1. **Model File**: The `simpleRNN.h5` file will be included in deployment
2. **Memory**: Streamlit Cloud provides sufficient memory for your model
3. **Updates**: Push changes to GitHub to automatically update your deployed app

## 🆘 Troubleshooting

### Common Issues:
- **Build Failures**: Check `requirements.txt` for compatibility
- **Model Loading**: Ensure `simpleRNN.h5` is in the repository
- **Memory Issues**: Optimize model size if needed

### Support:
- Streamlit Cloud documentation: [docs.streamlit.io](https://docs.streamlit.io)
- Community forum: [discuss.streamlit.io](https://discuss.streamlit.io)

## 🎉 Success!
Once deployed, your Movie Sentiment Analyzer will be accessible worldwide!
