import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(run({'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com.evil.test','action':'read'}]})[0]['status'],'denied')
    def test_case_2(self):
        self.assertEqual(run({'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com','action':'submit'}]})[0]['status'],'approval_required')
    def test_gated_actions_require_explicit_boolean(self):
        for action in ('click','type','submit','download'):
            for value in ('false','true',1,{'approved':True},[True],None,False,True):
                with self.subTest(action=action,value=value):
                    data={'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com','action':action,'approved':value}]}
                    self.assertEqual(run(data)[0]['status'],'allowed' if value is True else 'approval_required')
    def test_approval_does_not_override_denial(self):
        data={'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://evil.test','action':'submit','approved':True}]}
        self.assertEqual(run(data)[0]['status'],'denied')
    def test_ungated_read_remains_allowed(self):
        data={'allowed_hosts':['example.com'],'actions':[{'id':'1','url':'https://example.com','action':'read','approved':False}]}
        self.assertEqual(run(data)[0]['status'],'allowed')
    def test_malformed_authorities_are_denied_without_aborting_batch(self):
        for url in ('https://@example.com','https://:@example.com','https://example.com:bad','https://example.com:65536','https://[invalid','https://example.com\t','https://example.com\\','https://example.com:'):
            with self.subTest(url=url):
                data={'allowed_hosts':['example.com'],'actions':[{'id':'1','url':url,'action':'read'},{'id':'2','url':'https://example.com:443','action':'read'}]}
                self.assertEqual(run(data),[{'id':'1','status':'denied'},{'id':'2','status':'allowed'}])
