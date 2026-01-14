# Flask SAML App Demo

## Setup

1.Create a virtual environment:
python -m venv venv
.\venv\Scripts\activate # Windows
source venv/bin/activate #Mac/Linux

2. Install dependencies:
pip install -r requirements.txt

3. Place your Okta certificate in `certs/okta_saml_signing_cert.pem`.

3.Run the app: 

python app.py
5. Open `http://127.0.0.1:5000/` and click **Login via Okta SAML**

## Notes
-Keep secrets out of GitHub.
-Replace `app.secret_key` for production.
-`settings.json` is safe to commit; keep certificates private.

