''' CLI entry point for Robotic Lawn Mower Simulator 
--------------------------------------------------------
Description - Handles JSON input parsing, parameter extraction and report generation
'''
import json 
import sys 
import argparse 
from app.simulator import MowerSimulator


def main():
    #CLI argument parsing
    parser = argparse.ArgumentParser(description="Robotic Lawn Mover CLI")
    parser.add_argument("input_file", help="Path to JSON input file")
    args = parser.parse_args() 
    
    try:
        #load JSON file
        with open(args.input_file, 'r') as f: 
            data = json.load(f) 
        
        #Extract JSON data
        lawn_info = data.get("lawn_info", {})
        lawn_length = lawn_info.get("lawn_length", 0)
        lawn_breadth = lawn_info.get("lawn_breadth", 0)
        rocks_pos = lawn_info.get("rocks_position", [])
        path = data.get("lawn_mower_path", [])
        
        #initialise and run simulator
        sim = MowerSimulator(lawn_length, lawn_breadth, rocks_pos)
        report = sim.run_mower(path)#report in dictionary format
        
        #print data in JSON format 
        print(json.dumps(report, indent = 4))
    
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found") 
        sys.exit(1)
        
    except JSONDecodeError:
        print("Error: Invalid JSON format in input")
        sys.exit(1)
        
    except Exception as e: 
        print(e)
        sys.exit(1)
    

if __name__ == '__main__': 
    main() 
        