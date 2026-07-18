from config import RATE_ON ,RATE_OFF

class EnergyCalculator:
    def __init__(self):
        self.comulative = 0.0
        self.rate_on = RATE_ON
        self.rate_off = RATE_OFF
    def compute(self,ac_state):
        cycle_energy = self.rate_on if ac_state else self.rate_off
        self.comulative += cycle_energy
        return cycle_energy
    def get_comulative(self):
        return round(self.comulative,2)
    def reset(self):
        self.comulative = 0.0
        
