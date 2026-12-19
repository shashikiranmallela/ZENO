import unittest,json,httpx
from engine import Cloud
from panel import Panel
from multilingual import shortcut,recall,safe_chat,languages
class Studio(unittest.TestCase):
    def test_telugu(self):
        self.assertEqual(shortcut('బ్రౌజర్ తెరువు','te'),('open','chrome'))
        self.assertEqual(shortcut('కిందికి స్క్రోల్ చేయి','auto'),('key','scroll down'))
        self.assertIsNone(shortcut('కిందికి స్క్రోల్ చేయి','de'))
        self.assertIsNone(shortcut('కిందికి స్క్రోల్ చేయి and delete it','auto'))
    def test_catalog(self):
        self.assertGreater(len(languages),180)
        self.assertEqual(languages['hi-Latn']['token'],'hi')
        self.assertEqual(languages['te']['token'],'te')
    def test_recall(self):
        self.assertTrue(recall('Can you repeat your last answer?'))
        self.assertFalse(recall('open the previous tab'))
        self.assertRaises(ValueError,safe_chat,[('open','chrome')])
    def test_transcription(self):
        bodies=[]
        def reply(r):
            bodies.append(r.content)
            return httpx.Response(200,json={'text':'Hello'})
        c=Cloud({'Groq':'fake'},print,httpx.Client(transport=httpx.MockTransport(reply)))
        c.call('speech','',b'audio')
        c.language='te'
        c.call('speech','',b'audio')
        self.assertNotIn(b'name="language"',bodies[0])
        self.assertIn(b'name="language"\r\n\r\nte',bodies[1])
    def test_continuation(self):
        def reply(r):
            self.assertIn('Mango',json.loads(r.content)['messages'][0]['content'])
            return httpx.Response(200,json={'choices':[{'message':{'content':'{"steps":[{"op":"answer","arg":"Mango"}]}'}}]})
        c=Cloud({'Groq':'fake'},print,httpx.Client(transport=httpx.MockTransport(reply)))
        self.assertEqual(c.chat('What was my choice?',{'recent':['Mango']}),[('answer','Mango')])
    def test_dashboard(self):
        calls=[]
        p=Panel(lambda *a:calls.append(a))
        try:
            with httpx.Client(trust_env=False) as client:
                url='http://'+p.host
                self.assertIn('Voice & language',client.get(url).text)
                self.assertEqual(client.post(url,json=['stop','']).status_code,403)
                h={'Origin':url,'X-Zeno':p.token}
                self.assertEqual(client.post(url,headers=h,json=['submit','hello']).status_code,200)
                self.assertEqual(client.post(url,headers=h,json=['exec','x']).status_code,400)
                self.assertEqual(calls,[('submit','hello')])
        finally:p.server.shutdown();p.server.server_close()
