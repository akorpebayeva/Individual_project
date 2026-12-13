import os,tempfile,unittest
from pathlib import Path
import app
class DemoTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();app.DB=Path(self.tmp.name)/'test.sqlite3';app.init_db()
    def tearDown(self): self.tmp.cleanup()
    def test_seed_and_metrics(self):
        d=app.data();self.assertEqual(len(d['projects']),6);self.assertEqual(app.metrics(d)['overdue'],2)
    def test_save_project_and_reload(self):
        p=app.save('projects',dict(title='Demo',description='Sample',result='Test',sector='Other',stage='Idea',priority='Medium',owner='',due=''))
        self.assertIn(p,app.data()['projects']);p['stage']='Awaiting decision';app.save('projects',p);self.assertEqual(app.metrics(app.data())['awaiting'],2)
    def test_invalid_project_reference(self):
        t=dict(title='Task',project_id='P-invalid',description='',criteria='',priority='High',status='To do',owner='',due='')
        with self.assertRaises(ValueError): app.save('tasks',t)
    def test_bad_date(self):
        with self.assertRaises(ValueError): app.valid_date('2026-02-30')
    def test_invalid_model_output(self):
        with self.assertRaises(ValueError): app.validate_output('project',{'title':'x'},app.data())
    def test_ai_requires_synthetic_confirmation(self):
        with self.assertRaises(ValueError): app.ai({'mode':'portfolio','synthetic':False})
    def test_missing_key_manual_mode(self):
        old=app.KEY;app.KEY=''
        try:
            with self.assertRaises(RuntimeError): app.ai({'mode':'portfolio','synthetic':True})
        finally: app.KEY=old
if __name__=='__main__': unittest.main()
