# -*- coding: utf-8 -*-
"""
Updated Jan 21, 2018
The primary goal of this file is to demonstrate a simple unittest implementation

@author: jrr
@author: rk
"""

import unittest
from Triangle import classifyTriangle

class TestTriangles(unittest.TestCase):
    
    # --- Right Triangle Tests ---
    def testRightTriangleA(self): 
        self.assertEqual(classifyTriangle(3,4,5),'Right','3,4,5 is a Right triangle')
    def testRightTriangleB(self): 
        self.assertEqual(classifyTriangle(5,3,4),'Right','5,3,4 is a Right triangle')
    def testRightTriangleC(self): 
        self.assertEqual(classifyTriangle(4,5,3),'Right','4,5,3 is a Right triangle')
        
    # --- Equilateral Tests ---
    def testEquilateralTriangles(self): 
        self.assertEqual(classifyTriangle(1,1,1),'Equilateral','1,1,1 should be equilateral')

    # --- Scalene Tests ---
    def testScaleneTriangle(self):
        self.assertEqual(classifyTriangle(4,5,6),'Scalene','4,5,6 should be scalene')

    # --- Isosceles Tests (testing different orders) ---
    def testIsoscelesTriangleA(self):
        self.assertEqual(classifyTriangle(3,3,4),'Isoceles','3,3,4 should be isosceles')
    def testIsoscelesTriangleB(self):
        self.assertEqual(classifyTriangle(4,3,3),'Isoceles','4,3,3 should be isosceles')
    def testIsoscelesTriangleC(self):
        self.assertEqual(classifyTriangle(3,4,3),'Isoceles','3,4,3 should be isosceles')

    # --- Invalid Input Tests (Bounds and Zeros) ---
    def testInvalidInputNegative(self):
        self.assertEqual(classifyTriangle(-1,5,5),'InvalidInput','-1,5,5 has a negative, should be invalid')
    def testInvalidInputZero(self):
        self.assertEqual(classifyTriangle(0,0,0),'InvalidInput','0,0,0 should be invalid')
    def testInvalidInputTooLarge(self):
        self.assertEqual(classifyTriangle(201,201,201),'InvalidInput','Values > 200 are invalid')

    # --- Invalid Type Tests ---
    def testInvalidInputType(self):
        self.assertEqual(classifyTriangle(1.5, 2.5, 3.5), 'InvalidInput', 'Floats should be invalid')
        
    # --- Not A Triangle Tests (Triangle Inequality Theorem) ---
    def testNotATriangleA(self):
        self.assertEqual(classifyTriangle(1,2,10),'NotATriangle','1,2,10 cannot form a triangle')
    def testNotATriangleB(self):
        self.assertEqual(classifyTriangle(10,1,2),'NotATriangle','10,1,2 cannot form a triangle')

if __name__ == '__main__':
    print('Running unit tests')
    unittest.main()