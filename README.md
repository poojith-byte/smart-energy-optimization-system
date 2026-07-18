# Smart AC Energy Manager

Smart AC Energy Manager is a Python-based simulation that manages an air conditioner using room temperature, humidity, occupancy, and operating hours. It generates sensor readings, decides whether the AC should be ON or OFF, and tracks energy consumption during the simulation.

## Features

- Generates simulated temperature, humidity, and occupancy readings
- Controls the AC using temperature thresholds and occupancy
- Uses a temperature buffer to prevent frequent ON/OFF switching
- Restricts AC operation to configured operating hours
- Calculates cycle and cumulative energy consumption
- Displays live simulation results in the terminal
- Stores generated records in memory during the simulation

## Project Structure

```text
main.py        Starts and runs the simulation
sensor.py      Generates simulated sensor data
engine.py      Decides whether the AC should be ON or OFF
calculator.py  Calculates energy consumption
logger.py      Stores simulation records
config.py      Contains simulation settings and default values
```

## Requirements

- Python 3
- No external packages are required

## Run the Project

Clone the repository and open the project directory:

```bash
git clone <repository-url>
cd <repository-folder>
```

Run the program:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

Press `Ctrl+C` to stop the simulation and display the total cycles and energy consumed.

## Configuration

Simulation values can be changed in `config.py`, including:

- Temperature and humidity ranges
- Initial temperature
- AC temperature threshold and buffer
- Operating hours
- Energy rates
- Refresh interval

## How It Works

### 1. Program Setup

When `main.py` starts, it creates objects for the sensor simulator, decision engine, energy calculator, and data logger.

```python
simulator = SensorSimulator()
engine = DecisionEngine()
calculator = EnergyCalculator()
logger = DataLogger()
```

### 2. Sensor Data Generation

The sensor simulator generates one set of readings during every cycle:

- Temperature changes randomly from the previous temperature.
- Humidity is randomly generated between the configured minimum and maximum values.
- Occupancy has a 70% chance of being `1` and a 30% chance of being `0`.
- The current system hour is used to check operating hours.

The previous AC state is sent to the sensor simulator. When the AC is ON, the temperature generally decreases. When the AC is OFF, the temperature generally increases. This creates heating and cooling feedback between simulation cycles.

### 3. AC Decision Process

The decision engine receives the sensor data and applies the rules in order:

1. If the room is unoccupied, the AC is turned OFF.
2. The current hour is checked against the configured operating hours.
3. If the temperature is above the upper threshold, the AC is turned ON.
4. If the temperature is below the lower threshold, the AC is turned OFF.
5. If the temperature is inside the buffer range, the previous AC state is maintained.

With the default threshold of `26.0` and buffer of `1.5`:

- Upper threshold: `27.5`
- Lower threshold: `24.5`
- Above `27.5`: AC ON
- Below `24.5`: AC OFF
- Between `24.5` and `27.5`: maintain the previous state

The buffer prevents the AC from rapidly switching ON and OFF when the temperature stays close to the main threshold.

### 4. Energy Calculation

The energy calculator checks the selected AC state:

- AC ON adds `2.0` energy units for the cycle.
- AC OFF adds `0.1` energy units for the cycle.

The cycle energy is added to the cumulative energy total.

### 5. Record Creation and Display

The program creates a record containing:

- Timestamp
- Temperature
- Humidity
- Occupancy
- AC state
- Cycle energy
- Cumulative energy

The record is stored by `DataLogger` and displayed as a row in the terminal.

### 6. Next Cycle

The program waits for the configured refresh interval, which is two seconds by default. It then repeats the complete process with new sensor readings.

### 7. Stopping the Program

The simulation continues until the user presses `Ctrl+C`. The program then displays the number of completed cycles and the total energy consumed.

## Python Concepts Used

### Modules and Imports

The project is divided into multiple Python files called modules. Classes, functions, and configuration values are imported where they are needed.

```python
from sensor import SensorSimulator
from engine import DecisionEngine
```

The project also uses Python standard-library modules:

- `random` generates simulated sensor values.
- `datetime` provides the current date and hour.
- `time` controls the delay between simulation cycles.

### Classes and Objects

Classes organize related data and behavior. The project creates objects from four main classes:

- `SensorSimulator` generates sensor readings.
- `DecisionEngine` controls the AC state.
- `EnergyCalculator` calculates energy consumption.
- `DataLogger` stores simulation records.

```python
simulator = SensorSimulator()
engine = DecisionEngine()
```

### Constructor Method

The `__init__()` method runs when an object is created. It sets the object's initial values.

```python
def __init__(self):
    self.ac_state = False
```

`self` refers to the current object and allows its data to be used by other methods in the same class.

### Functions and Methods

Functions contain reusable instructions. A function inside a class is called a method.

Important functions and methods in this project include:

- `main()` starts and controls the simulation.
- `get_data()` returns the current simulated sensor readings.
- `_next_temperature()` calculates the next temperature.
- `_clamp()` keeps the temperature inside the configured range.
- `evaluate()` decides whether the AC should be ON or OFF.
- `compute()` calculates energy used during one cycle.
- `store()` saves a simulation record.
- `count()` returns the number of stored records.

### Dictionaries

Sensor readings and simulation records are stored in dictionaries. A dictionary stores values using keys.

```python
data = {
    "temperature": 28.5,
    "humidity": 60.0,
    "occupancy": 1
}
```

A value can be accessed using its key:

```python
temperature = data["temperature"]
```

### Lists

The logger uses a list to keep all simulation records in order.

```python
self.records = []
self.records.append(record)
```

### Conditions

`if`, `else`, and comparison operators are used to apply the AC control rules.

```python
if occupancy == 0:
    self.ac_state = False
```

### Loop

The `while True` loop continuously generates and processes new sensor readings until the user stops the program.

```python
while True:
    data = simulator.get_data(engine.ac_state)
```

### Random Values

The sensor simulator uses:

- `random.uniform()` to generate temperature drift and humidity.
- `random.choices()` to generate weighted occupancy values.

Occupancy has a 70% chance of being `1` and a 30% chance of being `0`.

### Date and Time

`datetime.now()` gets the current date and time. `strftime()` converts it into text for the output.

```python
datetime.now().strftime("%y-%m-%d %H:%M:%S")
```

### Exception Handling

`try` and `except KeyboardInterrupt` allow the simulation to stop safely when the user presses `Ctrl+C`.

```python
try:
    while True:
        pass
except KeyboardInterrupt:
    print("Simulation stopped")
```

### Formatted Output

F-strings are used to insert values into text and align the terminal output into columns.

```python
print(f"{record['timestamp']:<22}")
```

### Configuration Constants

Values such as temperature limits, energy rates, and the refresh interval are stored in `config.py`. Uppercase names show that these values are intended to be constants.

```python
DEFAULT_THRESHOLD = 26.0
REFRESH_INTERVAL = 2
```

Keeping configuration in one file makes the simulation easier to adjust without changing its main logic.
