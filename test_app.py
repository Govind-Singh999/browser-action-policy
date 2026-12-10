import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(run({'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com.evil.test','action':'read'}]})[0]['status'],'denied')
    def test_case_2(self):
        self.assertEqual(run({'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com','action':'submit'}]})[0]['status'],'approval_required')
