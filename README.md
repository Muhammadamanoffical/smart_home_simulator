# Smart Home Energy Simulator

## Project overview
A Python + Streamlit dashboard that simulates household electricity use for configurable appliances. It compares:
1. Normal usage
2. Energy-saving usage

It reports energy consumption (kWh), estimated electricity cost (PKR), savings, daily trends, and appliance-level comparisons.

## Requirements
- Python 3.9 or newer
- Streamlit
- Pandas
- NumPy
- Matplotlib

## Setup (Windows)
1. Extract the ZIP folder.
2. Open the folder in VS Code.
3. Open Terminal in VS Code.
4. (Recommended) Create a virtual environment:
   `python -m venv venv`
5. Activate it:
   `venv\Scripts\activate`
6. Install packages:
   `pip install -r requirements.txt`
7. Run:
   `streamlit run app.py`
8. A browser tab should open with the dashboard. If not, copy the Local URL shown in the terminal (usually http://localhost:8501).

## How to demonstrate
1. Keep the default appliance values and run the dashboard.
2. Show total normal and energy-saving kWh and estimated bill.
3. Open Scenario comparison and explain the two bar charts.
4. Change the energy-saving reduction from 20% to 40%, then observe savings.
5. Change the number of simulation days or appliance hours and show the dashboard updates.
6. Download the CSV from the Data table tab.

## Model
Energy (kWh) = Power (W) × Usage hours ÷ 1000
Estimated cost = Total energy (kWh) × Electricity rate (PKR/kWh)

Daily usage receives a random variation selected by the user. The random seed allows repeatable results. Energy-saving usage is modeled as a percentage reduction in normal simulated operating hours.

## Important assumptions
- Power is constant while an appliance is operating.
- Electricity rate is a single user-defined rate.
- Taxes, fixed charges, tariff slabs, standby power, solar generation, and appliance cycling are excluded.
- This is an educational simulation, not a real bill calculator.

## Suggested project title
Smart Home Energy Consumption and Cost Simulation Using Python and Streamlit
