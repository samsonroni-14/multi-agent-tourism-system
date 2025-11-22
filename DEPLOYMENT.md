# 🚀 Deployment Guide

This guide will help you deploy the Multi-Agent Tourism System to various platforms.

## Prerequisites

- Python 3.8 or higher
- Git (for version control)
- A GitHub/GitLab/Bitbucket account (for hosting the repository)

## Local Development Setup

1. **Clone and setup** (if deploying from repository):
   ```bash
   git clone <your-repo-url>
   cd tourism
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run locally**:
   ```bash
   streamlit run app.py
   ```

## Deploying to Streamlit Cloud

Streamlit Cloud offers free hosting for Streamlit applications.

### Steps:

1. **Push your code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Multi-Agent Tourism System"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository and branch
   - Set the main file path to `app.py`
   - Click "Deploy"

3. **Your app will be live** at: `https://<your-app-name>.streamlit.app`

### Important Notes for Streamlit Cloud:
- No API keys needed (all APIs used are free and public)
- The app will automatically redeploy when you push changes
- Free tier includes unlimited apps

## Deploying to Heroku

1. **Create a Procfile**:
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Create a setup.sh**:
   ```bash
   mkdir -p ~/.streamlit/
   echo "\
   [server]\n\
   headless = true\n\
   port = $PORT\n\
   enableCORS = false\n\
   \n\
   " > ~/.streamlit/config.toml
   ```

3. **Deploy**:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

## Deploying to Railway

1. **Create a railway.json**:
   ```json
   {
     "build": {
       "builder": "NIXPACKS"
     },
     "deploy": {
       "startCommand": "streamlit run app.py --server.port=$PORT",
       "restartPolicyType": "ON_FAILURE",
       "restartPolicyMaxRetries": 10
     }
   }
   ```

2. **Connect your GitHub repository** to Railway
3. **Deploy** automatically on push

## Making Repository Public

To make your GitHub repository public:

1. Go to your repository on GitHub
2. Click "Settings"
3. Scroll down to "Danger Zone"
4. Click "Change visibility"
5. Select "Make public"

## Making Streamlit App Public

By default, Streamlit Cloud apps are public. To ensure accessibility:

1. Go to your app on Streamlit Cloud
2. Click "Settings" (⚙️ icon)
3. Under "Sharing", ensure "Public" is selected

## Testing Deployment

Before submitting, test:

1. ✅ Repository is public and accessible
2. ✅ App link works and is accessible without login
3. ✅ All features work (weather, places, error handling)
4. ✅ Try example queries from the README

## Troubleshooting

### Common Issues:

1. **Import errors**: Ensure all dependencies are in `requirements.txt`
2. **API timeouts**: The free APIs may have rate limits; add retry logic if needed
3. **Port issues**: Ensure the app binds to `0.0.0.0` and uses `$PORT` environment variable

## Submission Checklist

- [ ] Code pushed to public GitHub/GitLab/Bitbucket repository
- [ ] Application deployed and accessible via public link
- [ ] README.md includes clear documentation
- [ ] All example queries work correctly
- [ ] Error handling works for non-existent places
- [ ] Repository includes requirements.txt
- [ ] Code is well-documented

---

**Note**: All APIs used are free and public, so no API keys or credentials are needed for deployment.

