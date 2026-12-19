"""Short-lived conversational context. Never replay an earlier action as an instruction."""
from collections import deque
import time,re
from engine import direct,normalize,SITES,RISK

ORD=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth']
def ordinal(q):
    m=re.fullmatch(r'(?:(?:play|open|click|watch|select|choose) (?:on )?)?(?:the )?(?:video |result |number )?('+'|'.join(ORD)+r'|[1-9]|10)(?:st|nd|rd|th)?(?: video| result| one| link)?',q)
    if m:return int(m[1]) if m[1].isdigit() else ORD.index(m[1])+1

class Session:
    def __init__(self):
        self.turns=deque(maxlen=6)
        self.pending=None
        self.nav=None
        self.repeat=None
        self.query=''
        self.last=0
    def active(self,h,seen):
        if self.last and time.monotonic()-self.last>300:self.__init__()
        if self.nav:
            window,dest,until=self.nav
            if h==window and time.monotonic()<until:
                if seen!=dest:return dest
            self.nav=None
        return seen
    def context(self,app):
        return dict(app=app,recent=list(self.turns),last_query=self.query)
    def remember(self,h,text,step,result):
        op,arg=step
        if result=='Cancelled' or op=='type' or RISK.search(text):return
        self.last=time.monotonic()
        self.repeat=(h,step) if op=='wheel' or op=='key' and arg in ('scroll down','scroll up','zoom in','zoom out','go back','go forward') else None
        if op=='search':
            self.query=arg[1][:160]
            self.nav=(h,arg[0],self.last+3)
        elif op=='open' and arg in SITES:self.nav=(h,arg,self.last+3)
        elif op in ('open','key','tab','shortcut','close site','close app'):self.nav=None
        self.turns.append([text[:160],op,str(arg)[:650 if op=='answer' else 160] if op!='screen' else 'screen question'])
    def resolve(self,text,h,active):
        t=re.sub(r'^(?:(?:okay|ok|now|and|then|just|alright)[, ]+)+','',normalize(text)).rstrip(' .,')
        t=re.sub(r'\byou tube\b','youtube',t)
        if t in ('more','again','a bit more','keep going','do it again','keep scrolling') and self.repeat and self.repeat[0]==h and time.monotonic()-self.last<25:
            return self.repeat[1]
        if t.startswith('type '):return direct(text,active)
        if RISK.search(text):return direct(text,active)
        pending,self.pending=self.pending,None
        if t in ('search','search for','look up','find','search youtube for'):
            self.pending=(h,'youtube' if 'youtube' in t else active or 'google',time.monotonic()+15)
            return ('answer','What should I search for?')
        if re.fullmatch(r'(?:(?:open|make|create|give me|start|add|launch)(?: up)? )?(?:a |one |another )?(?:new |fresh |another )?(?:browser )?tab(?: (?:in|on) (?:chrome|the browser))?',t) and t!='tab':
            return ('key','new tab')
        if re.fullmatch(r'(?:(?:go|take me|come) )?(?:back|backwards|(?:back )?to (?:the )?previous page)(?: (?:in|on|to) youtube)?',t):
            return ('key','go back')
        if t in ('go back to the results','back to results','back to the search results'):return ('key','go back')
        if active=='youtube':
            n=ordinal(t) if not t.isdigit() else None
            if n:return ('click',ORD[n-1]+' video')
            if t in ('pause it','pause the video','resume it','resume','play it','continue playing'):return ('video','k')
        match=re.fullmatch(r'move (?:my |the )?(?:mouse|pointer|cursor) (?:over |to )(?:the )?(.+)',t)
        d=direct(t,active)
        if match and not d:return ('point',match[1])
        if self.query and t in ('same on youtube','same on google','do the same on youtube','do the same on google'):
            return ('search',(t.split()[-1],self.query))
        if d and d[0]=='search':
            dest,q=d[1]
            if q in ('it','that','the same','the same thing','that again'):
                if not self.query:return ('answer','Which search term do you mean?')
                return ('search',(dest,self.query))
        if not d and pending and pending[0]==h and time.monotonic()<pending[2]:
            return ('search',(pending[1],t))
        return d
