import unittest
from agent import validate,connect
class Tests(unittest.TestCase):
    def setUp(self):
        self.x=dict(kind='incoming_promise',task='Send report',party='a@example.com',due='2026-12-10',evidence='I will send the report')
    def check(self): return validate({'items':[self.x]},'I will send the report',{'a@example.com'})
    def test_valid(self): self.assertEqual(len(self.check()),1)
    def test_invented_evidence(self):
        self.x['evidence']='fake'; self.assertEqual(self.check(),[])
    def test_unknown_party(self):
        self.x['party']='other@example.com'; self.assertEqual(self.check(),[])
    def test_scope(self):
        self.x['kind']='send_email'; self.assertEqual(self.check(),[])
    def test_date(self):
        self.x['due']='tomorrow'; self.assertEqual(self.check(),[])
    def test_db(self):
        db=connect(':memory:'); self.assertEqual(db.execute('SELECT count(*) FROM items').fetchone()[0],0); db.close()
if __name__=='__main__': unittest.main()
