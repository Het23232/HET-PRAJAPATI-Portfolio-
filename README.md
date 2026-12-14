# Het Prajapati — Portfolio

This is your responsive portfolio packaged to run with Streamlit.

## Run locally

1. Extract the ZIP file.
2. Open a terminal in this project folder.
3. (Recommended) Create and activate a Python virtual environment.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the portfolio:

   ```bash
   streamlit run app.py
   ```

Streamlit will print a local URL (usually http://localhost:8501). Open it in your browser.

## Deploy / share on LinkedIn

To make the portfolio publicly accessible, deploy this folder to **Streamlit Community Cloud**:

1. Push the extracted project folder to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Create an app, select your repository and branch, and set the main file path to `app.py`.
4. Deploy. Copy the public app URL and add it to the **Featured** section or **Contact info / Website** field on LinkedIn.

The ZIP itself is a project package; LinkedIn visitors need the deployed public URL to view the live portfolio.

## Files

- `app.py` — Streamlit entry point
- `index.html` — Your portfolio design and content
- `requirements.txt` — Python dependency
