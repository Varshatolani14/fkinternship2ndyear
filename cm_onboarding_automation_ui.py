#!/usr/bin/env python3
"""
Coin Manager Onboarding - Single File Web UI
Run this file and it will open a web interface in your browser
"""

import sys
import subprocess
import importlib.util
import os

# Required packages for the application
REQUIRED_PACKAGES = {
    'requests': 'requests',
    'flask': 'Flask',
    'urllib3': 'urllib3'
}

def check_package_installed(package_name):
    """Check if a package is installed"""
    try:
        importlib.import_module(package_name)
        return True
    except ImportError:
        return False

def install_package(package_name, pip_name=None):
    """Install a package using pip with fallback options"""
    if pip_name is None:
        pip_name = package_name
    
    print(f"📦 Installing {package_name}...")
    
    # Try different installation methods
    installation_methods = [
        # Method 1: Standard pip install
        [sys.executable, '-m', 'pip', 'install', pip_name],
        # Method 2: pip install with --user flag
        [sys.executable, '-m', 'pip', 'install', '--user', pip_name],
        # Method 3: pip install with --break-system-packages flag (for externally managed environments)
        [sys.executable, '-m', 'pip', 'install', '--break-system-packages', pip_name]
    ]
    
    for i, method in enumerate(installation_methods, 1):
        try:
            print(f"  Trying method {i}...")
            result = subprocess.run(method, capture_output=True, text=True, check=True)
            print(f"✅ Successfully installed {package_name}")
            return True
        except subprocess.CalledProcessError as e:
            if i < len(installation_methods):
                print(f"  Method {i} failed: {e.stderr.split('error:')[0] if 'error:' in e.stderr else e.stderr[:100]}...")
                continue
            else:
                print(f"❌ Failed to install {package_name} with all methods")
                print(f"Error: {e.stderr}")
                return False
        except Exception as e:
            if i < len(installation_methods):
                print(f"  Method {i} failed: {str(e)[:100]}...")
                continue
            else:
                print(f"❌ Unexpected error installing {package_name}: {e}")
                return False
    
    return False

def check_and_install_dependencies():
    """Check and install required dependencies"""
    print("🔍 Checking dependencies...")
    
    missing_packages = []
    
    # Check each required package
    for package_name, pip_name in REQUIRED_PACKAGES.items():
        if check_package_installed(package_name):
            print(f"✅ {package_name} is already installed")
        else:
            print(f"❌ {package_name} is missing")
            missing_packages.append((package_name, pip_name))
    
    # Install missing packages
    if missing_packages:
        print(f"\n📦 Installing {len(missing_packages)} missing package(s)...")
        
        failed_installations = []
        for package_name, pip_name in missing_packages:
            if not install_package(package_name, pip_name):
                failed_installations.append(package_name)
        
        if failed_installations:
            print(f"\n❌ Failed to install: {', '.join(failed_installations)}")
            print("\n📋 Manual Installation Instructions:")
            print("=" * 50)
            print("Option 1: Install with --user flag (recommended):")
            for package_name in failed_installations:
                print(f"  python3 -m pip install --user {REQUIRED_PACKAGES[package_name]}")
            
            print("\nOption 2: Use virtual environment (best practice):")
            print("  python3 -m venv venv")
            print("  source venv/bin/activate")
            for package_name in failed_installations:
                print(f"  pip install {REQUIRED_PACKAGES[package_name]}")
            print("  python3 coin_manager_ui.py")
            
            print("\nOption 3: Install with --break-system-packages (use with caution):")
            for package_name in failed_installations:
                print(f"  python3 -m pip install --break-system-packages {REQUIRED_PACKAGES[package_name]}")
            
            print("\nOption 4: Use Homebrew (macOS):")
            print("  brew install python-requests")
            print("  brew install python-flask")
            print("  brew install python-urllib3")
            print("=" * 50)
            sys.exit(1)
        else:
            print("\n✅ All dependencies installed successfully!")
            
            # Re-import the packages that were just installed
            print("🔄 Re-importing newly installed packages...")
            for package_name, _ in missing_packages:
                try:
                    importlib.import_module(package_name)
                    print(f"✅ Successfully imported {package_name}")
                except ImportError as e:
                    print(f"❌ Failed to import {package_name}: {e}")
                    sys.exit(1)
    else:
        print("✅ All dependencies are already installed!")

# Global variables for imported modules
requests = None
json = None
webbrowser = None
threading = None
time = None
Flask = None
render_template_string = None
request = None
jsonify = None
urllib = None

def import_required_modules():
    """Import all required modules after dependency check"""
    global requests, json, webbrowser, threading, time, Flask, render_template_string, request, jsonify, urllib
    
    import requests
    import json
    import webbrowser
    import threading
    import time
    from flask import Flask, render_template_string, request, jsonify
    import urllib.parse as urllib

# Configuration
OAUTH_URL = "https://service.authn-prod.fkcloud.in/v3/oauth/token"
AUTH_CLIENT_ID = "lockin-cm-sdet"
AUTH_CLIENT_SECRET = "WaUJxZauchUTesr1Nx37bodep9txujKGVd78ES1KSjbyU9pL"

# Environment configurations
ENVIRONMENT_CONFIGS = {
    "production": {
        "api_root": "http://10.83.37.102/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod"
    },
    "playground": {
        "api_root": "http://10.83.38.15/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod"
    },
    "preprod": {
        "api_root": "http://10.24.16.28/v1/admin",
        "target_client_id": "wallet_flipkart_plus_preprod"
    }
}

# Default environment
DEFAULT_ENVIRONMENT = "playground"

# Flask app and session (will be initialized after imports)
app = None
session = None

def create_app():
    """Create and configure Flask app with routes"""
    global app, session
    app = Flask(__name__)
    session = requests.Session()
    
    # Define routes
    @app.route('/')
    def index():
        return render_template_string(HTML_TEMPLATE)

    @app.route('/onboard', methods=['POST'])
    def onboard():
        """Handle onboarding request"""
        try:
            data = request.json
            print("🟢 Starting onboarding process...")
            print("📋 Received data:", json.dumps(data, indent=2))
            
            # Validate required fields
            required_fields = ['environment', 'partnerClientId', 'partnerName', 'merchantName', 'walletName', 'validTill']
            for field in required_fields:
                if not data.get(field):
                    raise ValueError(f"Missing required field: {field}")
            
            # Validate environment
            environment = data['environment']
            if environment not in ENVIRONMENT_CONFIGS:
                raise ValueError(f"Invalid environment: {environment}")
            
            # Get environment configuration
            env_config = ENVIRONMENT_CONFIGS[environment]
            api_root = env_config['api_root']
            target_client_id = env_config['target_client_id']
            
            print(f"🌍 Using environment: {environment}")
            print(f"🔗 API Root: {api_root}")
            print(f"🎯 Target Client ID: {target_client_id}")
            
            # Validate date format
            if not data['validTill'] or 'T' not in data['validTill']:
                raise ValueError("Invalid date format. Expected datetime-local format.")
            
            # Generate token with environment-specific target client ID
            token = generate_token_with_target(target_client_id)
            
            # Step 1: Create Partner
            partner_payload = {
                "name": data['partnerName'],
                "isActive": False,
                "clientId": data['partnerClientId'],
                "clientMetaData": {
                    "allowedIps": data.get('allowedIps', []),
                    "authenticationType": "FCP_AUTHN" if data['partnerType'] == 1 else "LOCKIN_AUTHN",
                    "communicationEnabled": data.get('communicationEnabled', True),
                    "publicKey": [data['publicKey']] if data.get('publicKey') else [],
                    "coinRedemptionMessage": None,
                    "coinIssuanceMessage": None
                }
            }
            
            # Add partner details if provided
            if data.get('crmPartnerName'):
                partner_payload["clientMetaData"]["partnerDetails"] = {
                    "name": data['crmPartnerName'],
                    "type": data.get('crmPartnerType', '')
                }
            
            partner = admin_request('POST', '/partners', token, data['partnerClientId'], api_root, partner_payload)
            partner_id = partner["partnerId"]
            print("✔ Partner created")
            
            # Step 2: Activate Partner
            activated_partner = admin_request('PUT', f'/partners/{partner_id}', token, data['partnerClientId'], api_root, {
                "partnerId": partner_id,
                "isActive": True,
                "clientId": data['partnerClientId']
            })
            print("✔ Partner activated")
            
            # Step 3: Create Merchant
            # Convert datetime-local format to required format
            try:
                valid_till_formatted = data['validTill'].replace('T', ' ') + ':00'
                print(f"📅 Date formatted: {data['validTill']} -> {valid_till_formatted}")
            except Exception as e:
                print(f"⚠️  Date formatting failed, using default: {e}")
                valid_till_formatted = "2028-03-31 23:59:59"
            
            merchant = admin_request('POST', '/merchants', token, data['partnerClientId'], api_root, {
                "name": data['merchantName'],
                "partnerId": partner_id,
                "isActive": False,
                "clientId": data['partnerClientId'],
                "validTill": valid_till_formatted
            })
            merchant_id = merchant["merchantId"]
            print("✔ Merchant created")
            
            # Step 4: Activate Merchant
            activated_merchant = admin_request('PUT', f'/merchants/{merchant_id}', token, data['partnerClientId'], api_root, {
                "merchantId": merchant_id,
                "isActive": True,
                "validTill": valid_till_formatted
            })
            print("✔ Merchant activated")
            
            # Step 5: Create Wallet
            wallet = admin_request('POST', f'/merchants/{merchant_id}/wallet', token, data['partnerClientId'], api_root, {
                "name": data['walletName'],
                "merchantId": merchant_id,
                "version": 1,
                "walletType": data['walletType'],
                "validTill": "2028-12-31 23:59:59",
                "fragmentCount": data['fragmentCount'],
                "coinCreditLimit": data['coinCreditLimit'],
                "overdraftPct": data.get('overdraftPct', 0),
                "coinsCredited": 0,
                "coinsRefunded": 0,
                "refreshFrequency": 1,
                "isActive": False,
                "coinExpiryMonths": data['expiryMonths']
            })
            wallet_id = wallet["walletId"]
            print("✔ Wallet created")
            
            # Step 6: Activate Wallet
            activated_wallet = admin_request('PUT', f'/merchants/{merchant_id}/wallet/{wallet_id}', token, data['partnerClientId'], api_root, {
                "walletId": wallet_id,
                "name": data['walletName'],
                "validTill": "2028-12-31 23:59:59",
                "coinCreditLimit": data['coinCreditLimit'],
                "isActive": True
            })
            print("✔ Wallet activated")
            
            print("✅ Onboarding completed successfully!")
            
            return jsonify({
                "success": True,
                "message": "Onboarding completed successfully",
                "data": {
                    "partner": activated_partner,
                    "merchant": activated_merchant,
                    "wallet": activated_wallet
                }
            })
            
        except Exception as e:
            print(f"❌ Onboarding failed: {str(e)}")
            return jsonify({
                "success": False,
                "message": f"Onboarding failed: {str(e)}"
            }), 500
    
    return app

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Coin Manager Onboarding</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background-color: #f8f9fa; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        .card { border: none; border-radius: 12px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); }
        .card-header { border-radius: 12px 12px 0 0 !important; border-bottom: none; }
        .form-control, .form-select { border-radius: 8px; border: 2px solid #e9ecef; }
        .form-control:focus, .form-select:focus { border-color: #007bff; box-shadow: 0 0 0 0.2rem rgba(0, 123, 255, 0.25); }
        .btn { border-radius: 8px; font-weight: 600; }
        .btn-success { background: linear-gradient(135deg, #28a745 0%, #20c997 100%); border: none; }
        .btn-success:hover { background: linear-gradient(135deg, #218838 0%, #1ea085 100%); transform: translateY(-1px); }
        .bg-primary { background: linear-gradient(135deg, #007bff 0%, #0056b3 100%) !important; }
        .progress-step { display: flex; align-items: center; margin-bottom: 1rem; padding: 0.75rem; border-radius: 8px; background-color: #f8f9fa; border-left: 4px solid #dee2e6; }
        .progress-step.active { background-color: #e3f2fd; border-left-color: #2196f3; }
        .progress-step.completed { background-color: #e8f5e8; border-left-color: #4caf50; }
        .progress-step-icon { width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 1rem; font-size: 1.2rem; }
        .progress-step-icon.pending { background-color: #dee2e6; color: #6c757d; }
        .progress-step-icon.active { background-color: #2196f3; color: white; }
        .progress-step-icon.completed { background-color: #4caf50; color: white; }
        .result-card { border: 2px solid #e9ecef; border-radius: 8px; margin-bottom: 1rem; overflow: hidden; }
        .result-card-header { background-color: #f8f9fa; padding: 1rem; border-bottom: 1px solid #e9ecef; font-weight: 600; }
        .result-item { display: flex; justify-content: space-between; align-items: center; padding: 0.5rem 0; border-bottom: 1px solid #f1f3f4; }
        .result-value { color: #007bff; font-family: 'Courier New', monospace; background-color: #f8f9fa; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.875rem; }
        #externalPartnerFields { background-color: #f8f9fa; border-radius: 8px; padding: 1.5rem; margin-top: 1rem; }
        #partnerDetailsFields { background-color: #f8f9fa; border-radius: 8px; padding: 1.5rem; margin-top: 1rem; }
        .production-warning { background-color: #f8d7da; border: 1px solid #f5c6cb; border-radius: 8px; padding: 1rem; margin-bottom: 1rem; text-align: center; }
        .production-warning .alert-heading { color: #721c24; font-weight: bold; }
        .production-warning .alert-text { color: #721c24; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container-fluid">
        <!-- Header -->
        <div class="row bg-primary text-white py-3">
            <div class="col-12">
                <h1 class="text-center mb-0">
                    <i class="fas fa-coins me-2"></i>
                    Coin Manager Onboarding
                </h1>
            </div>
        </div>

        <!-- Production Warning -->
        <div id="productionWarning" class="row mt-3" style="display: none;">
            <div class="col-12">
                <div class="production-warning">
                    <div class="text-center">
                        <i class="fas fa-exclamation-triangle mb-2" style="font-size: 1.5rem; color: #721c24;"></i>
                        <h5 class="alert-heading mb-1">⚠️ Caution: Production Environment</h5>
                        <p class="alert-text mb-0">You are using production environment. Please verify all details before submitting.</p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Main Content -->
        <div class="row">
            <!-- Form Section -->
            <div class="col-lg-8 col-md-12">
                <div class="card mt-4">
                    <div class="card-header bg-success text-white">
                        <h4 class="mb-0">
                            <i class="fas fa-user-plus me-2"></i>
                            New Client Onboarding Form
                        </h4>
                    </div>
                    <div class="card-body">
                        <form id="onboardingForm">
                            <!-- Environment Selection -->
                            <div class="row mb-3">
                                <div class="col-md-6">
                                    <label for="environment" class="form-label fw-bold">Environment *</label>
                                    <select class="form-select" id="environment" required>
                                        <option value="preprod">Preprod</option>
                                        <option value="playground" selected>Playground</option>
                                        <option value="production">Production</option>
                                    </select>
                                    <div class="form-text">Select the target environment for onboarding</div>
                                </div>
                            </div>

                            <!-- Partner Type Selection -->
                            <div class="row mb-3">
                                <div class="col-12">
                                    <label class="form-label fw-bold">Partner Type *</label>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="partnerType" id="externalPartner" value="0" checked>
                                        <label class="form-check-label" for="externalPartner">External Partner</label>
                                    </div>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="partnerType" id="internalPartner" value="1">
                                        <label class="form-check-label" for="internalPartner">Flipkart Internal Partner</label>
                                    </div>
                                </div>
                            </div>

                            <!-- Basic Information -->
                            <div class="row mb-3">
                                <div class="col-md-6">
                                    <label for="partnerClientId" class="form-label fw-bold">Partner Client ID *</label>
                                    <input type="text" class="form-control" id="partnerClientId" required>
                                </div>
                                <div class="col-md-6">
                                    <label for="partnerName" class="form-label fw-bold">Partner Name</label>
                                    <input type="text" class="form-control" id="partnerName" placeholder="Auto-filled from Client ID">
                                </div>
                            </div>

                            <!-- Merchant Information -->
                            <div class="row mb-3">
                                <div class="col-md-6">
                                    <label for="merchantName" class="form-label fw-bold">Merchant Name</label>
                                    <input type="text" class="form-control" id="merchantName" placeholder="Auto-filled from Client ID">
                                </div>
                                <div class="col-md-6">
                                    <label for="walletName" class="form-label fw-bold">Wallet Name</label>
                                    <input type="text" class="form-control" id="walletName" placeholder="Auto-filled from Client ID">
                                </div>
                            </div>

                            <!-- Wallet Configuration -->
                            <div class="row mb-3">
                                <div class="col-md-4">
                                    <label for="validTill" class="form-label fw-bold">Validity Date</label>
                                    <input type="datetime-local" class="form-control" id="validTill" value="2028-03-31T23:59">
                                </div>
                                <div class="col-md-4">
                                    <label for="walletType" class="form-label fw-bold">Wallet Type</label>
                                    <select class="form-select" id="walletType">
                                        <option value="POSTPAID_ON_ISSUANCE" selected>POSTPAID_ON_ISSUANCE</option>
                                        <option value="PREPAID">PREPAID</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label for="expiryMonths" class="form-label fw-bold">Expiry Months</label>
                                    <select class="form-select" id="expiryMonths">
                                        <option value="1">1 Month</option>
                                        <option value="3">3 Months</option>
                                        <option value="6">6 Months</option>
                                        <option value="12" selected>12 Months</option>
                                    </select>
                                </div>
                            </div>

                            <!-- Wallet Limits -->
                            <div class="row mb-3">
                                <div class="col-md-4">
                                    <label for="fragmentCount" class="form-label fw-bold">Fragment Count</label>
                                    <input type="number" class="form-control" id="fragmentCount" value="10" min="1">
                                </div>
                                <div class="col-md-4">
                                    <label for="coinCreditLimit" class="form-label fw-bold">Coin Credit Limit</label>
                                    <input type="number" class="form-control" id="coinCreditLimit" value="1000000" min="1">
                                </div>
                                <div class="col-md-4">
                                    <label for="overdraftPct" class="form-label fw-bold">Overdraft Percentage</label>
                                    <input type="number" class="form-control" id="overdraftPct" value="0" min="0" max="100">
                                </div>
                            </div>

                            <!-- Partner Details Fields (Available for both types) -->
                            <div id="partnerDetailsFields">
                                <hr class="my-4">
                                <h5 class="text-primary mb-3">
                                    <i class="fas fa-user-cog me-2"></i>
                                    Partner Configuration
                                </h5>

                                <div class="row mb-3">
                                    <div class="col-md-6">
                                        <label class="form-label fw-bold">Communication Enabled</label>
                                        <div class="form-check">
                                            <input class="form-check-input" type="checkbox" id="communicationEnabled" checked>
                                            <label class="form-check-label" for="communicationEnabled">Enable communication</label>
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <label for="crmPartnerName" class="form-label fw-bold">CRM Partner Name</label>
                                        <input type="text" class="form-control" id="crmPartnerName" placeholder="Optional">
                                    </div>
                                </div>

                                <div class="row mb-3">
                                    <div class="col-md-6">
                                        <label for="crmPartnerType" class="form-label fw-bold">CRM Partner Type</label>
                                        <select class="form-select" id="crmPartnerType">
                                            <option value="">Select type (optional)</option>
                                            <option value="ONE_P">ONE_P</option>
                                            <option value="TWO_P">TWO_P</option>
                                            <option value="THREE_P">THREE_P</option>
                                        </select>
                                    </div>
                                </div>
                            </div>

                            <!-- External Partner Specific Fields -->
                            <div id="externalPartnerFields">
                                <hr class="my-4">
                                <h5 class="text-primary mb-3">
                                    <i class="fas fa-external-link-alt me-2"></i>
                                    External Partner Configuration
                                </h5>

                                <div class="row mb-3">
                                    <div class="col-md-6">
                                        <label for="allowedIps" class="form-label fw-bold">Allowed IPs</label>
                                        <input type="text" class="form-control" id="allowedIps" placeholder='Example: "10.0.0.0","12.0.0.0"'>
                                        <div class="form-text">Comma-separated IP addresses</div>
                                    </div>
                                    <div class="col-md-6">
                                        <label for="publicKey" class="form-label fw-bold">Public Key</label>
                                        <textarea class="form-control" id="publicKey" rows="3" placeholder="Enter public key (optional)"></textarea>
                                    </div>
                                </div>
                            </div>

                            <!-- Submit Button -->
                            <div class="row mt-4">
                                <div class="col-12 text-center">
                                    <button type="submit" class="btn btn-success btn-lg px-5" id="submitBtn">
                                        <i class="fas fa-rocket me-2"></i>
                                        Start Onboarding
                                    </button>
                                </div>
                            </div>
                        </form>
                    </div>
                </div>
            </div>

            <!-- Progress Section -->
            <div class="col-lg-4 col-md-12">
                <div class="card mt-4">
                    <div class="card-header bg-info text-white">
                        <h5 class="mb-0">
                            <i class="fas fa-tasks me-2"></i>
                            Progress
                        </h5>
                    </div>
                    <div class="card-body">
                        <div id="progressContainer">
                            <div class="text-center text-muted">
                                <i class="fas fa-clock fa-2x mb-2"></i>
                                <p>Ready to start onboarding process</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Results Section -->
        <div id="resultsSection" class="row mt-4" style="display: none;">
            <div class="col-12">
                <div class="card">
                    <div class="card-header bg-success text-white">
                        <h4 class="mb-0">
                            <i class="fas fa-check-circle me-2"></i>
                            Onboarding Complete
                        </h4>
                    </div>
                    <div class="card-body">
                        <div id="resultsContent"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Loading Modal -->
    <div class="modal fade" id="loadingModal" tabindex="-1" data-bs-backdrop="static" data-bs-keyboard="false">
        <div class="modal-dialog modal-dialog-centered">
            <div class="modal-content">
                <div class="modal-body text-center">
                    <div class="spinner-border text-primary mb-3" role="status">
                        <span class="visually-hidden">Loading...</span>
                    </div>
                    <h5 id="loadingMessage">Processing...</h5>
                    <p class="text-muted" id="loadingDetails">Please wait while we process your request.</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Error Modal -->
    <div class="modal fade" id="errorModal" tabindex="-1">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header bg-danger text-white">
                    <h5 class="modal-title">
                        <i class="fas fa-exclamation-triangle me-2"></i>
                        Error
                    </h5>
                    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <p id="errorMessage"></p>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // Global flag to prevent duplicate submissions
        let isProcessing = false;
        
        // Initialize form
        document.addEventListener('DOMContentLoaded', function() {
            // Auto-fill functionality
            const partnerClientId = document.getElementById('partnerClientId');
            partnerClientId.addEventListener('input', function() {
                const clientId = this.value.trim();
                if (clientId) {
                    document.getElementById('partnerName').value = clientId;
                    document.getElementById('merchantName').value = clientId + '_merchant';
                    document.getElementById('walletName').value = clientId + '_merchantWallet';
                }
            });

            // Environment change
            document.getElementById('environment').addEventListener('change', function() {
                const environment = this.value;
                const warning = document.getElementById('productionWarning');
                
                if (environment === 'production') {
                    warning.style.display = 'block';
                } else {
                    warning.style.display = 'none';
                }
            });

            // Partner type change
            document.querySelectorAll('input[name="partnerType"]').forEach(radio => {
                radio.addEventListener('change', function() {
                    const externalFields = document.getElementById('externalPartnerFields');
                    const crmPartnerType = document.getElementById('crmPartnerType');
                    
                    if (this.value === '0') {
                        // External partner
                        externalFields.style.display = 'block';
                        // Set partner type options for external (only THREE_P)
                        crmPartnerType.innerHTML = `
                            <option value="">Select type (optional)</option>
                            <option value="THREE_P">THREE_P</option>
                        `;
                    } else {
                        // Internal partner
                        externalFields.style.display = 'none';
                        // Set partner type options for internal (ONE_P, TWO_P)
                        crmPartnerType.innerHTML = `
                            <option value="">Select type (optional)</option>
                            <option value="ONE_P">ONE_P</option>
                            <option value="TWO_P">TWO_P</option>
                        `;
                    }
                });
            });

            // Form submission
            document.getElementById('onboardingForm').addEventListener('submit', handleFormSubmission);
        });

        // Handle form submission
        async function handleFormSubmission(event) {
            event.preventDefault();
            
            // Prevent duplicate submissions
            if (isProcessing) {
                console.log('Onboarding already in progress, ignoring duplicate submission');
                return;
            }
            
            const submitBtn = document.getElementById('submitBtn');
            if (submitBtn.disabled) {
                return;
            }
            
            try {
                // Validate form
                if (!validateForm()) {
                    return;
                }

                // Set processing flag and disable submit button
                isProcessing = true;
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing...';

                // Get form data
                const formData = getFormData();
                
                // Start onboarding process
                await startOnboarding(formData);
                
            } catch (error) {
                console.error('Onboarding failed:', error);
                showError('Onboarding failed: ' + error.message);
            } finally {
                // Reset processing flag and re-enable submit button
                isProcessing = false;
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fas fa-rocket me-2"></i>Start Onboarding';
            }
        }

        // Validate form
        function validateForm() {
            const partnerClientId = document.getElementById('partnerClientId').value.trim();
            
            if (!partnerClientId) {
                showError('Partner Client ID is required');
                return false;
            }

            return true;
        }

        // Get form data
        function getFormData() {
            const partnerType = parseInt(document.querySelector('input[name="partnerType"]:checked').value);
            
            return {
                environment: document.getElementById('environment').value,
                partnerType: partnerType,
                partnerClientId: document.getElementById('partnerClientId').value.trim(),
                partnerName: document.getElementById('partnerName').value.trim(),
                merchantName: document.getElementById('merchantName').value.trim(),
                walletName: document.getElementById('walletName').value.trim(),
                validTill: document.getElementById('validTill').value,
                walletType: document.getElementById('walletType').value,
                fragmentCount: parseInt(document.getElementById('fragmentCount').value),
                coinCreditLimit: parseInt(document.getElementById('coinCreditLimit').value),
                overdraftPct: parseInt(document.getElementById('overdraftPct').value),
                expiryMonths: parseInt(document.getElementById('expiryMonths').value),
                allowedIps: partnerType === 0 ? parseIpList(document.getElementById('allowedIps').value.trim()) : [],
                publicKey: partnerType === 0 ? cleanPublicKey(document.getElementById('publicKey').value.trim()) : '',
                communicationEnabled: document.getElementById('communicationEnabled').checked,
                crmPartnerName: document.getElementById('crmPartnerName').value.trim(),
                crmPartnerType: document.getElementById('crmPartnerType').value
            };
        }

        // Start onboarding
        async function startOnboarding(formData) {
            try {
                showLoading('Starting onboarding process...');
                initializeProgress();
                
                // Make API call to backend
                const response = await fetch('/onboard', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formData)
                });
                
                const result = await response.json();
                
                if (result.success) {
                    updateAllProgress('completed');
                    hideLoading();
                    showResults(result.data);
                } else {
                    throw new Error(result.message);
                }
                
            } catch (error) {
                hideLoading();
                throw error;
            }
        }

        // Helper functions
        function parseIpList(ipInput) {
            if (!ipInput || !ipInput.trim()) return [];
            const ips = ipInput.split(',').map(ip => ip.trim().replace(/['"]/g, ''));
            return ips.filter(ip => ip);
        }

        function cleanPublicKey(publicKeyInput) {
            if (!publicKeyInput) return '';
            let cleaned = publicKeyInput.trim();
            if ((cleaned.startsWith('"') && cleaned.endsWith('"')) || 
                (cleaned.startsWith("'") && cleaned.endsWith("'"))) {
                cleaned = cleaned.slice(1, -1);
            }
            return cleaned;
        }

        function initializeProgress() {
            const steps = [
                { id: 'token', title: 'Generate Token', icon: 'fas fa-key' },
                { id: 'partner', title: 'Create Partner', icon: 'fas fa-user-plus' },
                { id: 'partnerActivate', title: 'Activate Partner', icon: 'fas fa-check-circle' },
                { id: 'merchant', title: 'Create Merchant', icon: 'fas fa-store' },
                { id: 'merchantActivate', title: 'Activate Merchant', icon: 'fas fa-check-circle' },
                { id: 'wallet', title: 'Create Wallet', icon: 'fas fa-wallet' },
                { id: 'walletActivate', title: 'Activate Wallet', icon: 'fas fa-check-circle' }
            ];
            
            document.getElementById('progressContainer').innerHTML = steps.map(step => `
                <div class="progress-step" id="step-${step.id}">
                    <div class="progress-step-icon pending">
                        <i class="${step.icon}"></i>
                    </div>
                    <div class="progress-step-content">
                        <div class="progress-step-title">${step.title}</div>
                        <div class="progress-step-details">Waiting to start...</div>
                    </div>
                </div>
            `).join('');
        }

        function updateAllProgress(status) {
            const steps = ['token', 'partner', 'partnerActivate', 'merchant', 'merchantActivate', 'wallet', 'walletActivate'];
            steps.forEach(stepId => {
                const stepElement = document.getElementById(`step-${stepId}`);
                if (stepElement) {
                    const iconElement = stepElement.querySelector('.progress-step-icon');
                    const detailsElement = stepElement.querySelector('.progress-step-details');
                    
                    stepElement.className = 'progress-step';
                    iconElement.className = 'progress-step-icon';
                    
                    stepElement.classList.add(status);
                    iconElement.classList.add(status);
                    
                    if (status === 'completed') {
                        detailsElement.textContent = stepId.replace(/([A-Z])/g, ' $1').replace(/^./, str => str.toUpperCase()) + ' completed successfully';
                    }
                }
            });
        }

        function showLoading(message) {
            document.getElementById('loadingMessage').textContent = message;
            new bootstrap.Modal(document.getElementById('loadingModal')).show();
        }

        function hideLoading() {
            bootstrap.Modal.getInstance(document.getElementById('loadingModal')).hide();
        }

        function showError(message) {
            document.getElementById('errorMessage').textContent = message;
            new bootstrap.Modal(document.getElementById('errorModal')).show();
        }

        function showResults(data) {
            const { partner, merchant, wallet } = data;
            
            document.getElementById('resultsContent').innerHTML = `
                <div class="row">
                    <div class="col-md-4">
                        <div class="result-card">
                            <div class="result-card-header">
                                <i class="fas fa-user me-2"></i>
                                Partner Details
                            </div>
                            <div class="card-body">
                                <div class="result-item">
                                    <span class="fw-bold">Partner ID:</span>
                                    <span class="result-value">${partner.partnerId}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Name:</span>
                                    <span class="result-value">${partner.name}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Client ID:</span>
                                    <span class="result-value">${partner.clientId}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Status:</span>
                                    <span class="result-value">${partner.isActive ? 'Active' : 'Inactive'}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="col-md-4">
                        <div class="result-card">
                            <div class="result-card-header">
                                <i class="fas fa-store me-2"></i>
                                Merchant Details
                            </div>
                            <div class="card-body">
                                <div class="result-item">
                                    <span class="fw-bold">Merchant ID:</span>
                                    <span class="result-value">${merchant.merchantId}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Name:</span>
                                    <span class="result-value">${merchant.name}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Partner ID:</span>
                                    <span class="result-value">${merchant.partnerId}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Status:</span>
                                    <span class="result-value">${merchant.isActive ? 'Active' : 'Inactive'}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="col-md-4">
                        <div class="result-card">
                            <div class="result-card-header">
                                <i class="fas fa-wallet me-2"></i>
                                Wallet Details
                            </div>
                            <div class="card-body">
                                <div class="result-item">
                                    <span class="fw-bold">Wallet ID:</span>
                                    <span class="result-value">${wallet.walletId}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Name:</span>
                                    <span class="result-value">${wallet.name}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Type:</span>
                                    <span class="result-value">${wallet.walletType}</span>
                                </div>
                                <div class="result-item">
                                    <span class="fw-bold">Status:</span>
                                    <span class="result-value">${wallet.isActive ? 'Active' : 'Inactive'}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="row mt-4">
                    <div class="col-12 text-center">
                        <div class="alert alert-success">
                            <h5><i class="fas fa-check-circle me-2"></i>Onboarding Complete!</h5>
                            <p class="mb-0">Partner, Merchant, and Wallet have been successfully created and activated.</p>
                        </div>
                    </div>
                </div>
            `;
            
            document.getElementById('resultsSection').style.display = 'block';
            document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth' });
        }
    </script>
</body>
</html>
'''

# Helper functions
def generate_token_with_target(target_client_id):
    """Generate OAuth token with specific target client ID"""
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = {
        "grant_type": "client_credentials",
        "target_client_id": target_client_id,
        "client_id": AUTH_CLIENT_ID,
        "client_secret": AUTH_CLIENT_SECRET
    }
    
    response = session.post(OAUTH_URL, headers=headers, data=data)
    response.raise_for_status()
    
    result = response.json()
    print("✔ Token generated successfully")
    return result["access_token"]

def generate_token():
    """Generate OAuth token with default target client ID"""
    return generate_token_with_target(ENVIRONMENT_CONFIGS[DEFAULT_ENVIRONMENT]['target_client_id'])

def admin_request(method, path, token, partner_client_id, api_root, payload=None):
    """Make admin API request"""
    url = api_root + path
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "X-Client-ID": AUTH_CLIENT_ID,
        "X-Partner-Client-ID": partner_client_id
    }
    
    print(f"▶ {method.upper()} {url}")
    print("Request Headers:", json.dumps(headers, indent=2))
    print("Request Body:", json.dumps(payload, indent=2))
    
    try:
        response = session.request(method, url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response Status: {e.response.status_code}")
            print(f"Response Headers: {dict(e.response.headers)}")
            try:
                error_body = e.response.json()
                print(f"Error Response: {json.dumps(error_body, indent=2)}")
            except:
                print(f"Error Response Text: {e.response.text}")
        raise
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        raise

def parse_ip_list(ip_input):
    """Parse comma-separated IP addresses"""
    if not ip_input or not ip_input.strip():
        return []
    
    ips = [ip.strip().strip('"').strip("'") for ip in ip_input.split(",")]
    return [ip for ip in ips if ip]

def clean_public_key(public_key_input):
    """Clean public key input"""
    if not public_key_input:
        return ""
    
    cleaned = public_key_input.strip()
    if (cleaned.startswith('"') and cleaned.endswith('"')) or \
       (cleaned.startsWith("'") and cleaned.endswith("'")):
        cleaned = cleaned[1:-1]
    
    return cleaned



def open_browser():
    """Open browser after a short delay"""
    time.sleep(1.5)
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    # Check and install dependencies first
    check_and_install_dependencies()
    
    # Import required modules after dependency check
    import_required_modules()
    
    # Create Flask app with routes
    app = create_app()
    
    print("🚀 Starting Coin Manager Onboarding Web UI")
    print("📱 Opening browser automatically...")
    print("🌐 Web interface will be available at: http://localhost:5000")
    print("")
    
    # Start browser in background thread
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Start Flask app
    app.run(host='0.0.0.0', port=5000, debug=False) 