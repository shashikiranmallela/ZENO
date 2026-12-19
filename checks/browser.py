from panel import Panel
from playwright.sync_api import sync_playwright
from multilingual import languages
calls=[]
p=Panel(lambda *args:calls.append(args))
p.snapshot=dict(languages=[(k,v['label']) for k,v in languages.items()],mode='Assistant',language='te',label='Telugu',examples=languages['te']['examples'],support='Whisper language hint available · accuracy varies by provider',live=False,screen=False,level=0,history=[],status='Ready',target='Chrome · YouTube',providers=[('Groq','Speech and text',True)])
with sync_playwright() as pw:
 b=pw.chromium.launch()
 page=b.new_page(viewport={'width':1240,'height':740})
 page.on('pageerror',lambda e:print(e))
 page.goto('http://'+p.host+'/#'+p.token)
 page.wait_for_selector('#chips button',timeout=4000)
 page.screenshot(path='home.png')
 page.click('[data-page=voice]')
 page.select_option('#language','hi')
 page.click('[data-page=home]')
 page.fill('#request','Open the fifth tab')
 page.press('#request','Enter')
 page.click('#listen');page.click('#stop')
 page.wait_for_timeout(300)
 print(calls)
 assert ('submit','Open the fifth tab') in calls and ('language','hi') in calls
 p.snapshot['history']=[('user','12:30','<b>hello</b>'),('zeno','12:31','Hello!')]
 page.wait_for_selector('.turn',timeout=3000)
 assert not page.locator('.turn b').count()
 page.set_viewport_size({'width':375,'height':740})
 for name in ['voice','home','providers','activity']:
  page.click('[data-page='+name+']')
  assert page.evaluate('document.documentElement.scrollWidth')<=375,name
 b.close()
