from config import DEFAULT_THRESHOLD, DEFAULT_BUFFER,DEFAULT_OP_START ,DEFAULT_OP_END
class DecisionEngine:
    def __init__(self):
        self.ac_state = False
        self.last_reason = "Simulation Starting "
    def evaluate(self,data,threshould = DEFAULT_THRESHOLD,buffer = DEFAULT_BUFFER,
        op_start = DEFAULT_OP_START ,op_end = DEFAULT_OP_END):
        temp = data["temperature"]
        occupancy = data["occupancy"]
        hour = data["hour"]
        upper = round(threshould + buffer ,1)
        lower = round(threshould - buffer,1)
        #Rule 1
        if occupancy == 0:
            self.ac_state = False
            self.last_reason = "Rule 1: Room is unoccupied -> AC OFF"
            return self.ac_state
        #Rule 2
        if not(op_start <= hour< op_end):
            self.last_reason = f"Rule 2: outside operation hour ({hour:02d}:00) -> AC off"
            return self.ac_state
        #Rule 3
        if temp >upper:
            self.ac_state = True
            self.last_reason = f"rule 3: {temp}C > upper threshould {upper} C -> AC ON"
            return self.ac_state
        #Rule 4
        if temp <lower:
            self.ac_state = False
            self.last_reason = f"rule 4: {temp}C < lower threshould {lower} C -> AC OFF"
            return self.ac_state
        #Rule 5
        state_str = "ON" if self.ac_state else "OFF"
        self.last_reason = (
            f"Rule 5 : {temp} C within band ({lower}C - {upper}C)"
            f"-> Holding {state_str}"

        )

        return self.ac_state
