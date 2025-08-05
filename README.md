# SOVD Simulator

This project simulates a Service-Oriented Vehicle Diagnostics (SOVD) system using Flask.

## Features

- **ECU Overview** (`/ecu-overview`): Returns a list of simulated ECUs with metadata.
- **Fault Memory Readout** (`/fault-memory`): Returns mock fault codes for ECUs.
- **Software Update Trigger** (`/software-update`): Simulates triggering a software update (POST request).
- **Logging Service** (`/logs`): Allows adding and retrieving diagnostic logs.

## Setup Instructions

1. **Install dependencies**:
   ```bash
   pip install flask
   ```


🛠 Step-by-Step Instructions
1. Create the Project Folder
Create a folder named sovd_simulator and place all the provided files inside it, maintaining the structure:

sovd_simulator/
├── app.py
├── services/
│   ├── __init__.py
│   ├── ecu_overview.py
│   ├── fault_memory.py
│   ├── software_update.py
│   └── logging_service.py
├── templates/
│   └── index.html
└── static/
    └── style.css
2. Install Flask
Open a terminal or command prompt and run:


3. Run the Application
Navigate to the project folder:


Then start the Flask server:


4. Access the Simulator
Open your browser and go to:

http://127.0.0.1:5000
You’ll see the homepage with links to:

/ecu-overview
/fault-memory
/logs
You can also use tools like Postman or curl to test the POST endpoints like /software-update and /logs.