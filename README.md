# GUI-Based Daily Calorie Calculator

A desktop calorie calculator built with Python and Tkinter. It estimates Basal Metabolic Rate (BMR) using the Mifflin-St Jeor equation and daily maintenance calories (TDEE) using an activity multiplier.

## Features
- Tkinter desktop GUI
- Age, sex, height, weight, and activity inputs
- BMR and estimated TDEE calculations
- Maintenance, weight-loss estimate (-500 kcal), and weight-gain estimate (+300 kcal)
- Input validation and reset button
- No third-party Python packages required

## Requirements
- Python 3.10 or later
- Tkinter (usually included with standard Python installations)

## Run
```bash
python app.py
```

On Windows, if `python` is not recognized, try:
```bash
py app.py
```

## Calculation
Mifflin-St Jeor:
- Male: `BMR = 10W + 6.25H - 5A + 5`
- Female: `BMR = 10W + 6.25H - 5A - 161`

Where W is weight in kg, H is height in cm, and A is age in years.

Estimated TDEE = BMR × activity multiplier.

## Disclaimer
This application provides estimates for adults and is for educational purposes only. It is not medical advice. Calorie needs vary between individuals; consult a qualified healthcare professional for personalized guidance. It is not designed for children, pregnancy, or medical nutrition management.
