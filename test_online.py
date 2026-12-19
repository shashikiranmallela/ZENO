import unittest,io,wave,threading
from unittest.mock import patch,MagicMock
from engine import *
from audioin import Segment
class Tests(unittest.TestCase):
    def test_chain_browser(self):
        self.assertEqual(split('Open Chrome and search for YouTube.'),['open chrome','open youtube'])
    def test_calc_after(self):self.assertEqual(direct('type 22 plus 2 in calculator'),('calc','22+2'))
    def test_open(self):
        for n in APPS+tuple(SITES):self.assertEqual(direct('Open '+n),('open',n))
    def test_compound(self):
        self.assertEqual(split('open Chrome and open YouTube'),['open Chrome','open YouTube'])
        self.assertEqual(direct('scroll down a bit')[0],'wheel')
    def test_search(self):
        self.assertEqual(direct('Search for Doomsday','youtube'),('search',('youtube','doomsday')))
        self.assertIn('a%26b',search_url('youtube','a&b'))
    def test_alias(self):self.assertEqual(direct('Open You Too.'),('open','youtube'))
    def test_cred(self):self.assertEqual(direct('type my password')[0],'answer')
    def test_mouse(self):
        self.assertEqual(direct('move my mouse to the center'),('move',('center',140)))
        self.assertEqual(direct('click that'),('click','that'))
    def test_calc(self):self.assertEqual(direct('Open calculator and type 22 plus 2'),('calc','22+2'))
    def test_bounds(self):
        self.assertEqual(point([100,200,300,400],1000,500),(300,100))
        for b in (None,[0,0,1000,1000],[0,0,1001,2],[True,1,2,3],[3,4,1,2]):self.assertRaises(ValueError,point,b,100,100)
    def test_allowlist(self):
        for op in ('run','powershell','delete','type','send','install'):
            self.assertRaises(ValueError,validate,{'steps':[{'op':op,'arg':'anything'}]})
    def test_audio(self):
        s=Segment()
        for _ in range(10):self.assertIsNone(s.feed(bytes(960),True))
        for _ in range(11):self.assertIsNone(s.feed(bytes(960),False))
        with wave.open(io.BytesIO(s.feed(bytes(960),False))) as f:self.assertEqual(f.getnframes(),22*480)
    def test_fallback(self):
        calls=[]
        def reply(r):
            calls.append(r.url.host)
            if r.url.host=='api.groq.com':return httpx.Response(429)
            return httpx.Response(200,json={'candidates':[{'content':{'parts':[{'text':'open Chrome'}]}}]})
        c=Cloud(dict(Groq='test',Gemini='test'),lambda s:None,httpx.Client(transport=httpx.MockTransport(reply)))
        for _ in range(2):self.assertEqual(c.call('speech','test',b'wav'),'open Chrome')
        self.assertEqual(calls,['api.groq.com','generativelanguage.googleapis.com','generativelanguage.googleapis.com'])
    def test_no_screen_fallback(self):
        c=Cloud({'Groq':'test'},lambda s:None,MagicMock())
        self.assertRaises(RuntimeError,c.call,'vision','x',b'image')
        c.http.post.assert_not_called()
    def test_json(self):
        data={'steps':[{'op':'key','arg':'new tab'}]}
        def reply(r):return httpx.Response(200,json={'choices':[{'message':{'content':json.dumps(data)}}]})
        c=Cloud({'Groq':'test'},lambda s:None,httpx.Client(transport=httpx.MockTransport(reply)))
        self.assertEqual(c.plan('another tab',''),[('key','new tab')])
    def test_simulated_input(self):
        mocks={k:MagicMock() for k in ('win32gui','win32api','win32process','psutil','PIL')}
        with patch.dict(sys.modules,mocks):
            sys.modules.pop('desktop',None)
            import desktop as d
            d.w.GetForegroundWindow.return_value=10
            d.w.GetWindowRect.return_value=(0,0,800,600)
            d.a.GetSystemMetrics.side_effect=lambda k:0 if k<78 else 1000
            pos=[(10,10)]
            d.a.GetCursorPos.side_effect=lambda:pos[-1]
            d.a.SetCursorPos.side_effect=pos.append
            stop=threading.Event()
            d.glide(10,(400,300),stop)
            self.assertEqual(pos[-1],(400,300))
            stop.set();self.assertRaises(RuntimeError,d.glide,10,(100,100),stop)
            self.assertRaises(RuntimeError,d.shot,10,threading.Event(),lambda:False)
            mocks['PIL'].ImageGrab.grab.assert_not_called()
            d.w.GetForegroundWindow.return_value=22
            self.assertRaises(RuntimeError,d.glide,10,(400,300),threading.Event())
    def test_repeat(self):
        from conversation import Session
        s=Session()
        s.remember(1,'scroll down',('key','scroll down'),'sent')
        self.assertEqual(s.resolve('a bit more',1,''),('key','scroll down'))
        self.assertIsNone(s.resolve('again',2,''))
    def test_flow(self):
        from conversation import Session
        s=Session()
        for voice,title,expected in [
            ('open youtube','',('open','youtube')),
            ('now search for Doomsday','',('search',('youtube','doomsday'))),
            ('play the first video','youtube',('click','first video')),
            ('go back in YouTube','youtube',('key','go back')),
            ('now the second one','youtube',('click','second video')),
            ('play the second one','youtube',('click','second video')),
            ('open up a new tab','youtube',('key','new tab')),
            ('search for it on google','',('search',('google','doomsday')))]:
            step=s.resolve(voice,12,s.active(12,title))
            self.assertEqual(step,expected)
            if step:s.remember(12,voice,step,'sent')
        self.assertEqual(len(s.context('chrome')['recent']),6)
    def test_pause_mid_search(self):
        from conversation import Session
        s=Session()
        self.assertEqual(s.resolve('search for',1,'youtube')[0],'answer')
        self.assertEqual(s.resolve('Doomsday',1,'youtube'),('search',('youtube','doomsday')))
        s.resolve('search for',1,'youtube')
        self.assertEqual(s.resolve('open a new tab',1,'youtube'),('key','new tab'))
    def test_no_context_leak(self):
        from conversation import Session
        s=Session()
        s.remember(1,'open youtube',('open','youtube'),'sent')
        self.assertEqual(s.active(2,'github'),'github')
        s.remember(2,'type private',('type','private'),'sent')
        self.assertNotIn('private',str(s.context('word')))
        s.last-=301
        self.assertFalse(s.active(1,''))
        self.assertFalse(s.turns)
    def test_context_plan(self):
        c=Cloud({},lambda x:None,MagicMock())
        c.call=MagicMock()
        c.plan('something similar','youtube',{'last_query':'doomsday'})
        self.assertIn('doomsday',c.call.call_args.args[1])
        c.plan('that one','youtube',{},b'image')
        self.assertEqual(c.call.call_args.args[0],'vision')
    def test_desktop_flow(self):
        from conversation import Session
        mocks={k:MagicMock() for k in ('win32gui','win32api','win32process','psutil','PIL')}
        with patch.dict(sys.modules,mocks):
            sys.modules.pop('desktop',None)
            import desktop as d
            d.w.GetForegroundWindow.return_value=10
            d.w.GetWindowText.return_value='Doomsday - YouTube - Google Chrome'
            d.w.GetWindowRect.return_value=(0,0,800,600)
            d.w.WindowFromPoint.return_value=10
            d.a.GetSystemMetrics.side_effect=lambda k:0 if k<78 else 1000
            pos=[(10,10)]
            d.a.GetCursorPos.side_effect=lambda:pos[-1]
            d.a.SetCursorPos.side_effect=pos.append
            d.process=lambda h:'chrome.exe'
            d.keys=MagicMock()
            d.local_label=lambda h,q:(240,310)
            d.limited=lambda *a,**k:True
            approve=MagicMock(return_value=False)
            def run(step):return d.execute(step,10,None,threading.Event(),lambda:False,approve)
            run(('search',('youtube','doomsday')))
            d.keys.type_text.assert_called_once_with('https://www.youtube.com/results?search_query=doomsday')
            run(('click','first video'))
            self.assertEqual(pos[-1],(240,310))
            self.assertEqual(d.a.mouse_event.call_count,2)
            for cmd,codes in [('go back',[18,37]),('new tab',[17,84]),('next tab',[17,9]),('go forward',[18,39])]:
                run(('key',cmd))
                self.assertEqual([c for c,_,up in d.keys._send.call_args.args[0] if not up],codes)
            approve.assert_not_called()
            d.limited=lambda *a,**k:False
            self.assertEqual(run(('click','delete')),'Cancelled')
            self.assertEqual(d.a.mouse_event.call_count,2)

class KeyboardTests(unittest.TestCase):
    def test_unicode(self):
        import native_input
        with patch.object(native_input,'_send') as send:
            native_input.type_text('A😀\n')
            self.assertEqual([e[1] for e in send.call_args.args[0][::2]],[65,0xd83d,0xde00,0])
            self.assertEqual(send.call_args.args[0][-1],(13,0,2))
    def test_windows_layout(self):
        import native_input
        self.assertEqual(native_input._RECORD.size,40)
        self.assertEqual(native_input._RECORD.pack(1,17,0,0,0,0)[8],17)
    def test_navigation(self):
        self.assertEqual(navigation('go back'),('shortcut',(18,37)))
        self.assertEqual(navigation('next tab'),('shortcut',(17,9)))
        self.assertEqual(navigation('zoom in'),('shortcut',(17,187)))
        self.assertEqual(split('search for rock and roll'),['search for rock and roll'])
    def test_languages(self):
        from multilingual import languages,shortcut
        for code,info in languages.items():
            for example in info.get('examples',[]):
                self.assertTrue(shortcut(example,code))
if __name__=='__main__':unittest.main()
