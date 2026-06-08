# Coin Manager Onboarding Script

**Author: Varsha Tolani**

A web-based UI for onboarding clients into the Coin Manager system.

## Quick Start

### Option 1: Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows

# Run the script
python3 cm_onboarding_automation_ui.py
```

### Option 2: Direct Run
```bash
python3 cm_onboarding_automation_ui.py
```

The script will automatically:
- Check for required dependencies
- Install missing packages if needed
- Open a web browser with the UI
- Start the local server at http://localhost:5000

## Features

- **Environment Selection**: Choose between preprod, playground, and production
- **Partner Types**: Support for both internal and external partners
- **Auto-dependency Management**: Automatically installs required packages
- **Web Interface**: Modern, responsive UI with real-time progress tracking
- **Production Warning**: Clear warning when production environment is selected

## Requirements

- Python 3.7 or higher
- Internet connection (for package installation)

## Access

Once running, open your browser and go to: http://localhost:5000
