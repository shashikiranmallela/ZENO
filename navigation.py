"""Translate navigation intent into platform input primitives."""
import re

CHORDS={
    'new tab':(17,84),'previous tab':(17,16,9),'next tab':(17,9),
    'go back':(18,37),'go forward':(18,39),'refresh':(116,),
    'zoom in':(17,187),'zoom out':(17,189),'reset zoom':(17,48),
    'top':(17,36),'bottom':(17,35)
}
MEDIA={'pause':'k','play':'k','resume':'k','mute':'m','unmute':'m','full screen':'f',
       'fullscreen':'f','skip ahead':'l','rewind':'j'}
def navigation(phrase):
    value=re.sub(r'^(?:(?:please|just|now|then|okay) )+','',phrase)
    amount=3 if re.search(r'\b(bit|little|slightly|touch)\b',value) else 8
    if re.fullmatch(r'(?:(?:scroll|go|page) )?(?:it )?(?:up|down)(?: a (?:little |tiny )?(?:little|bit|touch)| slightly)?',value):
        return 'wheel', amount if 'up' in value else -amount
    if value in ('scroll a little','scroll a bit','scroll slightly'):return 'wheel',-3
    value=re.sub(r'^(?:scroll |go )?to (?:the )?(?:very )?', '',value)
    value={'back':'go back','forward':'go forward','reload':'refresh','refresh this page':'refresh',
           'refresh the page':'refresh','switch tabs':'next tab','switch tab':'next tab',
           'go to next tab':'next tab','go to previous tab':'previous tab'}.get(value,value)
    if value in CHORDS:return 'shortcut',CHORDS[value]
    media=re.sub(r' (?:it|(?:the |this )?(?:video|sound|audio|youtube))$','',value)
    if media in MEDIA:return 'video',MEDIA[media]

def clauses(text):
    # Split only at a command boundary. Preserve conjunctions inside search phrases.
    delimiter=r'(?:,\s*|\s+(?:and then|and|then|next)\s+)(?=(?:open|launch|play|go|switch|close|press|click|find|search|scroll|move|watch|pause|zoom|refresh|show|point|start)\b)'
    return [s.strip() for s in re.split(delimiter,text,flags=re.I) if s.strip()]
