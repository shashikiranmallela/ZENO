"""ZENO language preferences and short, exact desktop requests."""
import re
import unicodedata

# Language identifiers and display names. Model coverage depends on the account.
NAMES="""aa Afar|ab Abkhaz|ae Avestan|af Afrikaans|ak Akan|am Amharic|an Aragonese|ar Arabic|as Assamese|av Avaric|ay Aymara|az Azerbaijani
ba Bashkir|be Belarusian|bg Bulgarian|bh Bihari|bi Bislama|bm Bambara|bn Bengali|bo Tibetan|br Breton|bs Bosnian
ca Catalan|ce Chechen|ch Chamorro|co Corsican|cr Cree|cs Czech|cu Church Slavic|cv Chuvash|cy Welsh
da Danish|de German|dv Divehi|dz Dzongkha|ee Ewe|el Greek|en English|eo Esperanto|es Spanish|et Estonian|eu Basque
fa Persian|ff Fulah|fi Finnish|fo Faroese|fr French|fy Frisian|ga Irish|gd Gaelic|gl Galician|gn Guarani|gu Gujarati|gv Manx
ha Hausa|he Hebrew|hi Hindi|hi-Latn Hinglish|ho Hiri Motu|hr Croatian|ht Haitian Creole|hu Hungarian|hy Armenian|hz Herero
ia Interlingua|id Indonesian|ie Interlingue|ig Igbo|ii Sichuan Yi|ik Inupiaq|io Ido|is Icelandic|it Italian|iu Inuktitut
ja Japanese|jv Javanese|ka Georgian|kg Kongo|ki Kikuyu|kj Kuanyama|kk Kazakh|kl Greenlandic|km Khmer|kn Kannada|ko Korean|kr Kanuri|ks Kashmiri|ku Kurdish|kv Komi|kw Cornish|ky Kyrgyz
la Latin|lb Luxembourgish|lg Ganda|li Limburgish|ln Lingala|lo Lao|lt Lithuanian|lu Luba-Katanga|lv Latvian
mg Malagasy|mh Marshallese|mi Maori|mk Macedonian|ml Malayalam|mn Mongolian|mr Marathi|ms Malay|mt Maltese|my Burmese
na Nauru|nb Norwegian Bokmal|nd Northern Ndebele|ne Nepali|ng Ndonga|nl Dutch|nn Norwegian Nynorsk|no Norwegian|nr Southern Ndebele|nv Navajo|ny Chichewa
oc Occitan|oj Ojibwa|om Oromo|or Odia|os Ossetian|pa Punjabi|pi Pali|pl Polish|ps Pashto|pt Portuguese|pt-BR Brazilian Portuguese|pt-PT European Portuguese
qu Quechua|rm Romansh|rn Rundi|ro Romanian|ru Russian|rw Kinyarwanda
sa Sanskrit|sc Sardinian|sd Sindhi|se Northern Sami|sg Sango|si Sinhala|sk Slovak|sl Slovenian|sm Samoan|sn Shona|so Somali|sq Albanian|sr Serbian|ss Swati|st Southern Sotho|su Sundanese|sv Swedish|sw Swahili
ta Tamil|te Telugu|tg Tajik|th Thai|ti Tigrinya|tk Turkmen|tl Tagalog|tn Tswana|to Tongan|tr Turkish|ts Tsonga|tt Tatar|tw Twi|ty Tahitian
ug Uyghur|uk Ukrainian|ur Urdu|uz Uzbek|ve Venda|vi Vietnamese|vo Volapuk|wa Walloon|wo Wolof|xh Xhosa|yi Yiddish|yo Yoruba|za Zhuang|zh Chinese|zu Zulu
zh-Hans Simplified Chinese|zh-Hant Traditional Chinese|yue Cantonese|haw Hawaiian|fil Filipino|bho Bhojpuri|mai Maithili|sat Santali|kok Konkani|mni Manipuri|doi Dogri|brx Bodo|tcy Tulu|te-Latn Roman Telugu|gom Goan Konkani|pa-Arab Shahmukhi Punjabi|sr-Latn Roman Serbian
ace Acehnese|ast Asturian|awa Awadhi|bal Balochi|ban Balinese|bem Bemba|ckb Central Kurdish|dyo Jola-Fonyi|fon Fon|gsw Swiss German|hil Hiligaynon|hmn Hmong|ilo Ilocano|kab Kabyle|kam Kamba|lua Luba-Lulua|mos Mossi|nds Low German|new Newar|nso Northern Sotho|pcm Nigerian Pidgin|raj Rajasthani|scn Sicilian|syr Syriac|wal Wolaytta|zgh Standard Moroccan Tamazight|az-Arab Azerbaijani in Arabic script"""
HINTS=set('en zh de es ru ko fr ja pt tr pl ca nl ar sv it id hi fi vi he uk el ms cs ro da hu ta no th ur hr bg lt la mi ml cy sk te fa lv bn sr az sl kn et mk br eu is hy ne mn bs kk sq sw gl mr pa si km sn yo so af oc ka be tg sd gu am yi lo uz fo ht ps tk nn mt sa lb my bo tl mg as tt haw ln ha ba jw su'.split())
LOCAL={'te':'తెలుగు','hi':'हिन्दी','ta':'தமிழ்','kn':'ಕನ್ನಡ','ml':'മലയാളം','bn':'বাংলা','ur':'اردو','mr':'मराठी','gu':'ગુજરાતી','pa':'ਪੰਜਾਬੀ'}
# Each row supplies down, up, calculator, browser and optional new tab.
QUICK={
 'en':'Scroll down|Scroll up|Open calculator|Open browser|New tab',
 'te':'కిందికి స్క్రోల్ చేయి|పైకి స్క్రోల్ చేయి|కాలిక్యులేటర్ తెరువు|బ్రౌజర్ తెరువు|కొత్త ట్యాబ్ తెరువు',
 'te-Latn':'kindaki scroll chey|paiki scroll chey|calculator teruvu|browser teruvu|kotha tab teruvu',
 'hi':'नीचे स्क्रॉल करो|ऊपर स्क्रॉल करो|कैलकुलेटर खोलो|ब्राउज़र खोलो|नया टैब खोलो',
 'hi-Latn':'neeche scroll karo|upar scroll karo|calculator kholo|browser kholo|naya tab kholo',
 'ta':'கீழே நகர்த்து|மேலே நகர்த்து|கணிப்பானைத் திற|உலாவியைத் திற|புதிய தாவலைத் திற',
 'kn':'ಕೆಳಗೆ ಸ್ಕ್ರಾಲ್ ಮಾಡಿ|ಮೇಲೆ ಸ್ಕ್ರಾಲ್ ಮಾಡಿ|ಕ್ಯಾಲ್ಕುಲೇಟರ್ ತೆರೆಯಿರಿ|ಬ್ರೌಸರ್ ತೆರೆಯಿರಿ',
 'es':'baja la página|sube la página|abre la calculadora|abre el navegador|nueva pestaña',
 'fr':'descends la page|remonte la page|ouvre la calculatrice|ouvre le navigateur|nouvel onglet',
 'de':'nach unten scrollen|nach oben scrollen|rechner öffnen|browser öffnen|neuer tab',
 'pt':'rolar para baixo|rolar para cima|abrir calculadora|abrir navegador|nova guia',
 'ja':'下にスクロール|上にスクロール|電卓を開く|ブラウザを開く|新しいタブ',
 'zh':'向下滚动|向上滚动|打开计算器|打开浏览器|新建标签页',
 'it':'scorri in basso|scorri in alto|apri la calcolatrice|apri il browser|nuova scheda',
 'ru':'прокрути вниз|прокрути вверх|открой калькулятор|открой браузер|новая вкладка',
 'ar':'مرر للأسفل|مرر للأعلى|افتح الآلة الحاسبة|افتح المتصفح|علامة تبويب جديدة'
}
def label_key(value):
    return ' '.join(unicodedata.normalize('NFKC',value).casefold().split()).rstrip('.!?।。؟')
actions=[('key','scroll down'),('key','scroll up'),('open','calculator'),('open','chrome'),('key','new tab')]
languages={'auto':dict(label='Automatic',token='auto',prompt='Use the language the speaker chose in their latest message.')}
index={}
for item in sorted(NAMES.replace('\n','|').split('|'),key=lambda row:row.split(' ',1)[1]):
    code,name=item.split(' ',1)
    root=code.partition('-')[0]
    hint={'nb':'no','jv':'jw','fil':'tl'}.get(root,root)
    samples=QUICK.get(code,QUICK.get(root,'')).split('|') if root in QUICK else []
    prompt='Write the response in '+name+' unless asked for a different language. Leave proper nouns intact.'
    if code=='hi-Latn':prompt='Use casual Hindi and English together, spelled with Latin letters.'
    languages[code]=dict(label=name,native=LOCAL.get(code,name),token=hint if hint in HINTS else None,examples=samples,prompt=prompt)
    for example,action in zip(samples,actions):
        index.setdefault(label_key(example),{})[code]=action

def shortcut(text,lang):
    choices=index.get(label_key(text),{})
    if lang=='auto' and len(set(choices.values()))==1:return next(iter(choices.values()))
    return choices.get(lang)

def recall(text):
    words=label_key(text).split()
    if set(words)&set('click open close press activate send search type delete play move scroll window tab screen page button'.split()):return False
    sentence=' '.join(words)
    return bool(re.search(r'\b(?:last (?:reply|question|answer)|previous (?:reply|answer)|what did (?:we|you|i)|tell me more|say that again|i meant|do you remember|make (?:it|that) shorter|translate (?:it|that)|our discussion|repeat your|explain that again)\b',sentence))

def safe_chat(steps):
    if len(steps)==1 and steps[0][0]=='answer':return steps
    raise ValueError('An answer was required')
