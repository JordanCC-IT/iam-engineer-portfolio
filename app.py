from flask import Flask, request, redirect, render_template
from onelogin.saml2.auth import OneLogin_Saml2_Auth
import os, json

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Only for demo

# Load SAML settings
with open('settings.json') as f:
    saml_settings = json.load(f)

# Load cert from file
cert_path = os.path.join(os.path.dirname(__file__), 'certs', 'okta_saml_signing_cert.pem')
with open(cert_path, 'r') as cert_file:
    saml_settings['idp']['x509cert'] = cert_file.read()

# Helper to prepare Flask request for SAML
def prepare_flask_request(req):
    return {
        'http_host': req.host,
        'script_name': req.path,
        'server_port': req.environ.get('SERVER_PORT'),
        'get_data': req.args.copy(),
        'post_data': req.form.copy()
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login/')
def login():
    req = prepare_flask_request(request)
    auth = OneLogin_Saml2_Auth(req, custom_base_path=os.path.dirname(__file__))
    return redirect(auth.login())

@app.route('/acs/', methods=['POST'])
def acs():
    req = prepare_flask_request(request)
    auth = OneLogin_Saml2_Auth(req, custom_base_path=os.path.dirname(__file__))
    auth.process_response()
    errors = auth.get_errors()
    if errors:
        return "SAML login failed: " + ", ".join(errors)
    return f"Hello, {auth.get_nameid()}! You logged in via SAML."

if __name__ == "__main__":
    app.run(debug=True)
