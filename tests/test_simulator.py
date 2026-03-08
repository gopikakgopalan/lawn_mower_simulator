'''Unit Test cases for Mower Simulator Class'''

import unittest
from app.simulator import MowerSimulator

class TestMowerSimulator(unittest.TestCase):
    
    #Setting up initial values of lawn
    def setUp(self):
        self.lawn_length = 3
        self.lawn_breadth = 2
        self.rocks = [[1,1]]
        self.sim = MowerSimulator(self.lawn_length, self.lawn_breadth, self.rocks)
        
    #Mower staying in starting point by only cutting the grass at starting point
    def test_starting_condition(self):
        report = self.sim.generate_report()
        self.assertEqual(report["uncut_grass_count"], 4)
        self.assertFalse(report["mower_crash_status"])
        
    #Mower traversing successfully over the lawn without any crash
    def test_normal_path(self):
        report = self.sim.run_mower(["DOWN"])
        self.assertEqual(report["uncut_grass_count"], 3)
        self.assertFalse(report["mower_crash_status"])
       
    #Mower crashing into fence terminates simulation 
    def test_fence_crash(self):
        report = self.sim.run_mower(["LEFT"])
        self.assertTrue(report["mower_crash_status"])
        self.assertEqual(report["reason_for_mower_crash"], "Crashed into fence.")
        
    #Mower crashing into a rock terminates the simulation.
    def test_rock_crash(self):
        report = self.sim.run_mower(["DOWN", "RIGHT"])
        self.assertTrue(report["mower_crash_status"])
        self.assertEqual(report["reason_for_mower_crash"], "Crashed into rock.")
        
    #Ensure invalid cmd sor other garbage triggers a crash
    def test_invalid_command_garbage(self):
        report = self.sim.run_mower(["abcd"])
        self.assertTrue(report["mower_crash_status"])
        self.assertIn("Invalid command", report["reason_for_mower_crash"])
    
    #Empty path should return the initial state safely
    def test_empty_path(self):
        report = self.sim.run_mower([])
        self.assertFalse(report["mower_crash_status"])
        self.assertEqual(report["uncut_grass_count"], 4)
        

if __name__ == "__main__":
    unittest.main()