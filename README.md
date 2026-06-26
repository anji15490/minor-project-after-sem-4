# Traffic Pattern Analysis

This project provides a basic pipeline for loading, preprocessing, analyzing, visualizing, and predicting traffic patterns from sensor data.

## Structure

- `Dataset/traffic_data.csv` - sample traffic dataset.
- `Source_Code/` - Python source files for each pipeline stage.
- `Output/` - generated graphs, reports, and prediction artifacts.
- `requirements.txt` - Python dependencies.

## Materials Required

- A traffic dataset in CSV format with columns: `timestamp`, `location`, `vehicle_count`, `average_speed`, `weather`, `incident`.
- Python 3.10 or newer.
- Packages listed in `requirements.txt`.
- Output directories are created automatically by the script.

## Usage

You can run the project either manually or with the included helper scripts.

### Option 1: Run with the included script

- Windows batch file: `run_project.bat`
- PowerShell script: `run_project.ps1`

To run the batch file, open a command prompt in the project root and execute:
```bat
run_project.bat
```

To run the PowerShell script, open PowerShell in the project root and execute:
```powershell
.\run_project.ps1
```

### Option 2: Run manually

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Run the analysis from the project root:
   ```powershell
   python .\Source_Code\main.py
   ```

## Output

- `Output/Graphs/` contains generated charts.
- `Output/Reports/` contains the JSON report.
- `Output/Predictions/` contains the trained model artifact.

## Notes

- Replace the sample dataset with your full traffic data as needed.
- Expand the analysis and prediction modules for more advanced modeling.
