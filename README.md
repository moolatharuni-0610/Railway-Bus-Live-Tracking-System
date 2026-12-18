# Hyderabad Transit Live

A responsive transit dashboard prototype for Hyderabad that brings together sample information for TSRTC buses, MMTS trains, and Hyderabad Metro.

## Features

- Transit dashboard with bus, MMTS, and metro categories
- Vehicle search and transport-type filters
- Route information and journey-planning interface
- Service alerts and network statistics
- Vehicle and station interaction on the map view
- Flask server to run the web application locally

## Project structure

```text
hyderabad_transit_live_project/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── templates/
    └── index.html
```

## Requirements

- Python 3.9 or later
- pip

## Run locally

1. Extract this project folder.
2. Open a terminal in the project directory.
3. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows PowerShell:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python main.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

## Important note about live tracking

This is currently a **front-end demonstration**. Vehicle locations, speeds, occupancy, arrival estimates, alerts, and statistics are sample/static demonstration data with simulated visual movement. The project does not connect to official TSRTC, MMTS, or Hyderabad Metro GPS/GTFS feeds, and it should not be described as providing verified real-time vehicle tracking.

To make it a production live-tracking system, integrate authorized transport-operator APIs or GPS devices, create backend API endpoints, store vehicle telemetry, and refresh the dashboard with validated location updates.

## Main files

- `main.py` – Flask application entry point and routes.
- `templates/index.html` – Existing dashboard interface, styles, and browser-side interactions.
- `requirements.txt` – Python dependencies.

## License

For academic and demonstration use. Verify data permissions and transport-provider API terms before public deployment.
