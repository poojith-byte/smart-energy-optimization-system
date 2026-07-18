import time
from datetime import datetime

from config import (
DEFAULT_THRESHOLD, DEFAULT_BUFFER,
DEFAULT_OP_START, DEFAULT_OP_END,
REFRESH_INTERVAL,
)
from sensor import SensorSimulator
from engine import DecisionEngine
from calculator import EnergyCalculator
from logger import DataLogger

def main():
    simulator = SensorSimulator()
    engine = DecisionEngine()
    calculator = EnergyCalculator()
    logger = DataLogger()
    
    print("Smart aenergy optimization system- Emertex Information Technology ")
    print("Start simulator ---- press ctrl+c to stop")
    print("-"*75)
    print(f"{'Time':<22} {'Temp' : >6} {'Hum':>5} {'Occ':>4} {'AC' : >4} {'Cycle' : >7} {'Total' : >8}")

    try:
        while True:
            data = simulator.get_data(engine.ac_state)
            ac_state = engine.evaluate(
                data,
                threshould = DEFAULT_THRESHOLD,
                buffer = DEFAULT_BUFFER,
                op_start= DEFAULT_OP_START,
                op_end= DEFAULT_OP_END,
            )

            cycle_energy = calculator.compute(ac_state)

            record = {
                "timestamp": datetime.now().strftime("%y-%m-%d %H:%M:%S"),
                "temperature ": data["temperature"],
                "humidity" : data["humidity"],
                "occupancy" : data["occupancy"],
                "ac_state" : ac_state,
                "cycle_energy" : cycle_energy,
                "cumulative_energy": calculator.get_comulative()
            }

            logger.store(record)
            print(f"{record['timestamp']:<22} {record['temperature ']:>6.1f} {record['humidity']:>5.1f} {record['occupancy']:>4} {str(record['ac_state']):>4} {record['cycle_energy']:>7.2f} {record['cumulative_energy']:>8.2f}")

            time.sleep(REFRESH_INTERVAL)
        
    except KeyboardInterrupt:
        print("\n"+ "_" *75)
        print(f"Simulation stoped after {logger.count()} cycles.")
        print(f"total energy consumed : {calculator.get_comulative():.2f} units")
              
if __name__ == "__main__":
    main()
