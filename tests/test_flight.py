import unittest
from flight import Aircraft, performance, stall_speed, optimum_speeds

class FlightTests(unittest.TestCase):
    def setUp(self): self.a = Aircraft()
    def test_stall(self):
        v = stall_speed(self.a)
        self.assertAlmostEqual(performance(self.a, v)['cl'], self.a.cl_max)
        self.assertFalse(performance(self.a, v*0.9)['above_stall'])
    def test_level_flight(self):
        r = performance(self.a, 50)
        self.assertAlmostEqual(0.5*1.225*50**2*self.a.area*r['cl'], self.a.mass*9.80665)
        self.assertAlmostEqual(r['power_w'], r['drag_n']*50)
    def test_optimum(self):
        v = optimum_speeds(self.a)['min_drag_m_s']
        self.assertLess(performance(self.a, v)['drag_n'], performance(self.a, v*1.1)['drag_n'])
    def test_invalid(self):
        with self.assertRaises(ValueError): Aircraft(mass=-1)
        with self.assertRaises(ValueError): performance(self.a, 0)
        with self.assertRaises(ValueError): stall_speed(self.a, 0)
