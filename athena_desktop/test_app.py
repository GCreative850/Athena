import unittest
import tempfile
from pathlib import Path
from app import Athena, MODELS


class TestAthena(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.profile = {'name':'Test','projects':{'A':'Design','B':'Video'}}
        self.app = Athena(Path(self.folder.name),self.profile,self.fake)

    def fake(self,path,body=None):
        if path=='tags':
            return {'models':[{'name':MODELS[0]},{'name':'other:cloud'}]}
        self.assertEqual(body['keep_alive'],0)
        self.assertIn('purple',body['messages'][0]['content'])
        return {'message':{'content':'Example'}}

    def test_models(self):
        out=self.app.run({'action':'status','project':'A'})
        self.assertEqual(out['models'],[MODELS[0]])

    def test_sessions(self):
        req={'project':'A','action':'read'}
        self.app.run(dict(req,action='notes',notes=['purple']))
        self.app.run(dict(req,action='ask',text='draft',model=MODELS[0]))
        self.assertEqual(len(self.app.run(req)['history']),2)
        self.assertEqual(self.app.run(dict(req,project='B'))['history'],[])
        self.app.run(dict(req,action='clear'))
        self.assertEqual(self.app.run(req)['history'],[])
        self.assertEqual(self.app.run(req)['notes'],['purple'])

    def test_reject_unknown_model(self):
        with self.assertRaises(ValueError):
            self.app.run(dict(project='A',action='ask',model='other:cloud',text='hello'))

    def tearDown(self):
        self.app.db.close()
        self.folder.cleanup()


if __name__=='__main__':
    unittest.main()
