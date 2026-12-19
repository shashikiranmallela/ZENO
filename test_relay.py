import unittest,sys,threading,httpx,json
from unittest.mock import MagicMock,patch
from engine import SITES,Cloud,validate
from intents import browser_request,complex_request

class Relay(unittest.TestCase):
    def test_tab(self):
        for text in ['open the 5th tab','go to tab five','the fifth tab','switch to the fifth tab in Chrome','select tab number 5','opne the fifth tab']:
            self.assertEqual(browser_request(text,SITES),[('tab','5')])
        for i in range(1,100):
            self.assertEqual(browser_request('open tab '+str(i),SITES),[('tab',str(i))])
        self.assertIsNone(browser_request('open tab 0',SITES))
    def test_search(self):
        for text in ['in new tab search whatsapp and open it','In a new tab, search for WhatsApp and open it.','open a new tab and search whats app and then open it','search for WhatsApp in a new tab and open it','open WhatsApp web in a new tab']:
            self.assertEqual(browser_request(text,SITES),[('key','new tab'),('open','whatsapp')])
        self.assertEqual(browser_request('in new tab search for cats',SITES)[1],('search',('google','cats')))
        self.assertEqual(browser_request('search for pasta and open it',SITES)[0],('search',('google','pasta')))
        self.assertIsNone(browser_request('type open whatsapp in a new tab',SITES))
        self.assertTrue(complex_request('search on youtube and then tell me about the result'))
    def test_schema(self):
        for arg in ['0','100',';','five','-1']:
            self.assertRaises(ValueError,validate,dict(steps=[dict(op='tab',arg=arg)]))
        self.assertEqual(validate(dict(steps=[dict(op='tab',arg='5')])),[('tab','5')])
    def test_backups(self):
        calls=[]
        def reply(r):
            calls.append(r.url.host)
            if r.url.host=='api.groq.com':return httpx.Response(429,headers={'retry-after':'100'})
            if r.url.host=='generativelanguage.googleapis.com':return httpx.Response(503)
            if r.url.host=='api.cloudflare.com':
                self.assertEqual(json.loads(r.content)['audio'],'d2F2')
                return httpx.Response(200,json={'result':{'text':'open tab five'}})
            self.assertEqual(r.url.host,'openrouter.ai')
            self.assertEqual(json.loads(r.content)['model'],'openrouter/free')
            return httpx.Response(200,json={'choices':[{'message':{'content':'{"steps":[{"op":"tab","arg":"5"}]}'}}]})
        c=Cloud({'Groq':'test','Gemini':'test','OpenRouter':'test','Cloudflare':'test','Account ID':'a'*32},lambda s:None,httpx.Client(transport=httpx.MockTransport(reply)))
        self.assertEqual(c.call('speech','',b'wav'),'open tab five')
        self.assertEqual(c.plan('tab five',''),[('tab','5')])
        self.assertRaises(RuntimeError,c.call,'screen','',b'image')
        self.assertEqual(calls[-1],'generativelanguage.googleapis.com')
        self.assertEqual(len(calls),7)
    def test_browser_sequence(self):
        mocks={k:MagicMock() for k in ('win32gui','win32api','win32process','psutil','PIL')}
        with patch.dict(sys.modules,mocks):
            sys.modules.pop('desktop',None)
            import desktop as d
            d.process=lambda h:'chrome.exe'
            d.w.GetForegroundWindow.return_value=15
            d.w.GetWindowText.return_value='New Tab - Google Chrome'
            d.keys=MagicMock()
            approve=MagicMock(return_value=False)
            def run(text):
                for step in browser_request(text,SITES):
                    d.execute(step,15,None,threading.Event(),lambda:False,approve)
            run('open the fifth tab')
            self.assertEqual(d.keys._send.call_args.args[0][1][0],53)
            run('in new tab search whatsapp and open it')
            self.assertEqual(d.keys._send.call_args.args[0][1][0],84)
            d.keys.type_text.assert_called_once_with('https://web.whatsapp.com/')
            d.execute(('key','close tab'),15,None,threading.Event(),lambda:False,approve)
            approve.assert_not_called()
            self.assertTrue(d.DANGER.search('Delete this item'))
            self.assertTrue(d.DANGER.search('Send message'))
            self.assertFalse(d.DANGER.search('search'))
if __name__=='__main__':unittest.main()
