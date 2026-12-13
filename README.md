# Vision Forge AI — Streamlit Landing Page

A responsive, dark navy / electric blue / gold landing page for Vision Forge AI.

## Files
- `app.py` — complete Streamlit application
- `requirements.txt` — Python dependencies
- `images/` — local SVG visual assets

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Before deployment
1. Open `app.py`.
2. Set `WHATSAPP_NUMBER` to your WhatsApp number using international digits only, e.g. `919876543210`.
3. Check the email and Instagram details.
4. Test the enquiry form locally.

You can also configure these environment variables:
- `CONTACT_EMAIL`
- `INSTAGRAM_URL`
- `WHATSAPP_NUMBER`

## Deploy through GitHub + Streamlit Community Cloud
1. Create a GitHub repository, for example `vision-forge-ai-website`.
2. Upload `app.py`, `requirements.txt`, `README.md`, and the entire `images` folder.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **New app**, select your repository and branch, and set the main file path to `app.py`.
5. Click **Deploy**.
6. If using environment variables, open the app's **Settings → Secrets** and add:
```toml
CONTACT_EMAIL = "sudhaanagani@gmail.com"
INSTAGRAM_URL = "https://www.instagram.com/sudharani89/"
WHATSAPP_NUMBER = "917993770156"
```
Then read them in `app.py` with `st.secrets` if you prefer secrets over environment variables.

## Notes
- The contact form validates the required fields and creates a pre-filled email link. It does not store submissions in a database or send email automatically.
- WhatsApp link appears after you configure the number.
- Replace or add image assets in `images/` whenever you want to update the visual identity.
