''' Robotic Lawn Mower Simulator 
--------------------------------------------------------
Description - Core logic responsible for simulating lawn mower in a 2D grid. Responsible for collision detectiona and simulation of mower '''


from typing import Dict

class MowerSimulator:
    
    #Initialization of data
    def __init__(self, lawn_length, lawn_breadth, rocks_pos):
        self.lawn_length = lawn_length
        self.lawn_breadth = lawn_breadth
        self.rocks_pos = set(tuple(rocks) for rocks in rocks_pos)
        self.mower_covered_pos = {(0,0)}
        self.mower_current_pos = [0,0]
        self.is_crashed = False
        self.crash_reason = "None"     

    def run_mower(self, directions):
        x, y = self.mower_current_pos #Grid representation of lawn eg: [2, 5]
        valid_moves = {"UP", "DOWN", "LEFT", "RIGHT"} # can update later if any other movement required eg: diagonal left
        
        for move in directions:
            
            move_cmd = move.upper() #converting user input to uppercase
            
            #Check if the command is valid eg: 'lef', 'rig'
            if move_cmd not in valid_moves:
                self.is_crashed = True
                self.crash_reason = f"Invalid command received: '{move}'"
                break
            
            #updating mower path
            if move_cmd == 'UP':
                x -= 1 
            elif move_cmd == 'DOWN':
                x += 1
            elif move_cmd == 'LEFT':
                y -= 1
            elif move_cmd == 'RIGHT':
                y += 1
                
            #Checking if mover crashed into fence
            if not (0 <= x < self.lawn_length and 0 <= y < self.lawn_breadth):
                self.is_crashed = True
                self.crash_reason = "Crashed into fence."
                break
            #Checking if mover crashed into rock
            elif (x,y) in self.rocks_pos:
                self.is_crashed = True
                self.crash_reason = "Crashed into rock."
                break
            #Normal operation and updates the mower position
            else:
                self.mower_current_pos = [x,y]
                self.mower_covered_pos.add((x, y))
    
        return self.generate_report()
    
    #Function to generate report in dictionary format
    def generate_report(self) -> Dict:
        total_squares = self.lawn_length * self.lawn_breadth
        
        grass_to_cut = total_squares - len(self.rocks_pos)
        
        grass_already_cut = len(self.mower_covered_pos)
        
        uncut_grass = grass_to_cut - grass_already_cut

        return {
            "all_grass_cut" : uncut_grass == 0,
            "uncut_grass_count" : max(0, uncut_grass),
            "mower_crash_status" : self.is_crashed,
            "reason_for_mower_crash" : self.crash_reason,
        }
        
                
