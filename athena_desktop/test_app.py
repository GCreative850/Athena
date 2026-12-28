import unittest
import json
from unittest.mock import patch
from app import NVIDIA_MODEL, CloudError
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

    @patch('app.http.client.HTTPSConnection')
    def test_cloud(self, connection):
        key = 'nvapi-' + 'fake' * 8
        remote = connection.return_value
        response = remote.getresponse.return_value
        response.status = 200
        response.read.return_value = b'{"choices":[{"message":{"content":"OK"}}]}'
        req = dict(project='A', action='verify', key=key)
        self.assertTrue(self.app.run(req)['verified'])
        connection.assert_called_with('integrate.api.nvidia.com', timeout=60)
        self.assertEqual(remote.request.call_args.args[1], '/v1/chat/completions')
        self.assertEqual(remote.request.call_args.args[3]['Authorization'], 'Bearer '+key)
        self.app.run(dict(project='A', action='notes', notes=['purple']))
        req.update(action='ask', model=NVIDIA_MODEL, text='hello')
        self.app.run(req)
        self.app.run(req)
        body = json.loads(remote.request.call_args.args[2])
        self.assertEqual(len(body['messages']), 2)
        self.assertNotIn('purple', str(body))
        self.assertNotIn('Design', str(body))
        self.assertNotIn(key, str(body))
        self.app.run(dict(req, share=True))
        self.assertIn('purple', remote.request.call_args.args[2])
        self.assertIn('Design', remote.request.call_args.args[2])
        for file in Path(self.folder.name).iterdir():
            if file.is_file():
                self.assertNotIn(key.encode(), file.read_bytes())
        for code in (401, 403, 429, 500):
            response.status = code
            with self.assertRaises(CloudError) as caught:
                self.app.run(req)
            self.assertNotIn(key, str(caught.exception))

    def tearDown(self):
        self.app.db.close()
        self.folder.cleanup()


if __name__=='__main__':
    unittest.main()
