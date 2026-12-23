# Presentation Notes – Smart Home Energy Simulator

## 1. Introduction
Our project is called **Smart Home Energy Consumption and Cost Simulation Using Python and Streamlit**. It models how common household appliances consume electricity and estimates the cost.

## 2. Problem statement
Households use several electrical appliances every day. People may not know which appliances contribute most to electricity consumption or how much energy could be saved by changing usage habits. This simulator helps explore those questions.

## 3. Objectives
- Simulate electricity consumption for common household appliances.
- Allow users to change appliance power ratings and daily usage hours.
- Introduce random daily usage variation.
- Estimate electricity cost using a user-entered rate.
- Compare normal usage with energy-saving usage.
- Visualize results through charts and tables.

## 4. Tools and technologies
- Python: main programming language.
- Streamlit: interactive web dashboard.
- Pandas: organizing simulation data.
- NumPy: random number generation and repeatable simulation.
- Matplotlib: graphs and charts.

## 5. How it works
For each appliance, the user supplies power in watts and usage hours per day. The model calculates:
**Energy (kWh) = Power (W) × Hours ÷ 1000**
It repeats this for each simulated day. Random variation represents day-to-day changes in usage. It then calculates the estimated cost:
**Cost = Total kWh × Electricity rate**
The second scenario reduces operating hours by the selected energy-saving percentage.

## 6. Two scenarios
- Scenario 1 – Normal usage: appliance operating hours vary randomly around the entered daily usage.
- Scenario 2 – Energy-saving usage: the same daily hours are reduced by the selected percentage.
We compare total energy and estimated cost.

## 7. Dashboard explanation
- Sidebar: simulation period, electricity rate, random variation, and appliance settings.
- Summary metrics: normal kWh, energy-saving kWh, estimated bill savings, and percentage energy saved.
- Scenario comparison: bar charts for energy and cost.
- Daily consumption: line chart comparing each day.
- Appliance analysis: bar chart showing which appliances use the most energy.
- Data table: detailed observations and CSV download.

## 8. Conclusion
The simulator demonstrates that reducing appliance operating hours can reduce total electricity consumption and estimated cost. The appliance analysis helps identify where energy-saving efforts may have the greatest impact.

## 9. Limitations
The model assumes constant appliance power and a single electricity rate. It does not include taxes, fixed charges, tariff slabs, standby power, solar panels, or thermostat-based cycling. Therefore, the displayed bill is an educational estimate, not an official utility bill.

## 10. Possible future improvements
- Add actual electricity tariff slabs and taxes.
- Add solar panel generation and battery storage.
- Import real smart-meter data.
- Model appliance power changes over time.
