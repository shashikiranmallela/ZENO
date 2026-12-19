"""Parse browser destinations, ordinal selectors and coordinated requests before search."""
import re

NUMBERS='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
ORDINALS='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split()
ALIASES={'whats app':'whatsapp','whats up':'whatsapp','what sap':'whatsapp','whatsapp web':'whatsapp','web whatsapp':'whatsapp','you tube':'youtube','g mail':'gmail','git hub':'github','google maps':'maps','google drive':'drive','linked in':'linkedin','instagram':'instagram'}
def clean(text):
    t=re.sub(r'[,!?]+',' ',text.lower()).strip(' .')
    t=re.sub(r"\s+"," ",t)
    return re.sub(r'^(?:(?:please|just|okay|now|then|can you|could you|zeno|hey zeno|and) )+', '',t).removesuffix(' please')
def tab(text):
    t=clean(text)
    m=re.fullmatch(r'(?:(?:open|select|switch to|show|go to|take me to|activate|bring up|jump to|click|move to|focus|opne|open up) )?(?:the )?(?:(\w+) (?:browser )?tab|tab (?:number )?(\w+))(?: (?:on|in) (?:chrome|edge|my browser))?',t)
    if not m:return
    item=m[1] or m[2]
    if item=='last':return 'last'
    for options in (NUMBERS,ORDINALS):
        if item in options:return str(1+options.index(item))
    if re.fullmatch(r'[1-9]\d?(?:th|st|nd|rd)?',item):return re.match(r'\d+',item)[0]

FOLLOW=r'\s+(?:and |and then |then )?(?:open|launch|visit|go to|click(?: on)?) (?:it|that|the (?:first|top) (?:result|link|one))$'
def browser_request(text,sites):
    t=clean(text)
    if t.startswith(('type ','write ','enter ')):return
    n=tab(t)
    if n:return [('tab',n)]
    prefix=r'^(?:(?:open |create )?(?:in )?(?:a |the )?(?:new|another|fresh) tab(?: and then| and| then)? |(?:open |create )?(?:a |the )?new tab to )'
    suffix=r' (?:in|on) (?:a |the )?(?:new|another|fresh) tab$'
    body=re.sub(suffix,'',re.sub(prefix,'',t))
    new=body!=t
    body=re.sub('^(?:then |to )','',body)
    follow=bool(re.search(FOLLOW,body))
    body=re.sub(FOLLOW,'',body)
    if re.search(suffix,body):new=True;body=re.sub(suffix,'',body)
    if follow and re.search(r'\b(?:delete|send|share|buy|order|install|purchase|transfer|pay)\b',body):return
    if not new and not follow and not body.startswith(('open ','go to ','launch ','visit ')):return
    m=re.fullmatch(r'(open|go to|launch|visit|look up|find|search(?: for)?|google) (.+)',body)
    if not m:return
    verb,q=m.groups()
    destination=ALIASES.get(q,q)
    steps=[('key','new tab')] if new else []
    if destination in sites and (follow or verb in ('open','go to','launch','visit')):
        return steps+[('open',destination)]
    if verb in ('open','go to','launch','visit'):return
    if re.search(r'\b(?:and then|then|and (?:play|send|click|open|download|delete|type|close))\b',q):return
    yt=re.fullmatch(r'youtube (?:for )?(.+)|(.+) on youtube',q)
    return steps+[('search',('youtube',yt[1] or yt[2]) if yt else ('google',q))]+([('click','first video' if yt else 'first organic search result')] if follow else [])

def complex_request(t):
    return not clean(t).startswith('type ') and bool(re.search(r'\b(?:search|find|look up|open|click)\b.*\b(?:then|and (?:play|click|send|type|go|download|open|close|delete|show|select|read|summarize|search))\b',clean(t)))
