#!/usr/bin/env python3
"""ephemeris.json + content.py + template.html + original numerology/scripture -> ../index.html"""
import json,datetime as dt
from zoneinfo import ZoneInfo
import swisseph as swe
import gen_eph as ge
from content import *
E=json.load(open('ephemeris.json')); D=E['daily']; days=sorted(D)
START,END='2026-09-01','2027-12-31'
N=ge.planet_snapshot(ge.BIRTH_JD)
asc=(swe.houses(ge.BIRTH_JD,ge.BIRTH_LAT,ge.BIRTH_LON,b'P')[1][0]-ge.ayanamsha(ge.BIRTH_JD))%360
nk=ge.nakshatra_of(asc); N['rising']=dict(sign=ge.sign_of(asc),deg=round(asc%30,2),house=1,nakshatra=nk[0])
assert N['rising']['sign']=='Leo' and N['moon']['sign']=='Cancer'
daily={}
for d,v in D.items():
    daily[d]={p:(dict(sign=x['sign'],deg=round(x['deg'],1),house=x['house'],retrograde=x['retrograde']) if isinstance(x,dict) else x) for p,x in v.items()}
def local(iso): return dt.datetime.fromisoformat(iso.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat()
nice=lambda d:dt.date.fromisoformat(d).strftime('%b %-d')
H=HOUSES; KD={}
def add(d,ev):
    if not START<=d<=END: return
    if d not in KD: KD[d]=dict(ev);return
    a=KD[d]
    for k,j in (('title',' + '),('body','<br><br>'),('short',' '),('theme',' '),('lead',' ')): a[k]=j.join(x for x in (a.get(k,''),ev.get(k,'')) if x)
    a['big']=a.get('big') or ev.get('big')
    for k in('type','practice'): a[k]=a.get(k) or ev.get(k)
ecl=[e['iso'] for e in E['eclipses']]
def is_ecl(iso):
    t=lambda x:dt.datetime.fromisoformat(x.replace('Z','+00:00')); return any(abs((t(x)-t(iso)).total_seconds())<86400 for x in ecl)
for l in E['lunations']:
    d=local(l['iso']);h=l['house'];ec=is_ecl(l['iso']);t=H[h]['topic'];new=l['type']=='new_moon'
    nm=('Solar eclipse' if new else 'Lunar eclipse') if ec else ('New moon' if new else 'Full moon')
    x=' Eclipses move things faster than a normal moon. Watch what shows up and hold off on big moves for a few days.' if ec else ''
    if new: add(d,dict(type='new',big=True,title=f'{nm}: a fresh start with {t}',lead=f'{nm} today.',short=f'Good day to start {SEED[h]}.',body=f'New moons are for beginnings. This one lands in the part of your chart about {H[h]["area"]}. Pick something small to start, like {SEED[h]}.{x}',theme=f'{nm} on {nice(d)}, a fresh start with {t}.',practice='Write one sentence about what you want to begin'))
    else: add(d,dict(type='full',big=True,title=f'{nm}: a finish line with {t}',lead=f'{nm} today.',short='Feelings run high. Finish something, and wait on big decisions.',body=f'Full moons bring things to light. This one lands in the part of your chart about {H[h]["area"]}. Notice what is ready to be finished, celebrated or let go. Because you decide best when you are calm, wait a few days on anything big.{x}',theme=f'{nm} on {nice(d)}, a finish line with {t}.',practice=f'Name one thing about {t} that is ready to finish'))
PL={'mercury':('messages, tech and travel plans','Mercury'),'venus':('love and money','Venus'),'mars':('energy and drive','Mars'),'jupiter':('growth','Jupiter'),'saturn':('long-term lessons','Saturn')}
for s in E['stations']:
    d=local(s['iso']);w,p=PL[s['planet']];h=s['house'];big=s['planet'] in('mercury','venus','mars')
    if s['direction']=='retrograde': add(d,dict(big=big,title=f'{p} slows down (retrograde)',short=f'Review {w}. Double-check before you launch.',body=f'{p} is about {w}. When it goes retrograde, it is a season to review, fix and finish instead of starting brand new things. For you it shows up most around {H[h]["area"]}.',theme=f'{p} retrograde starts {nice(d)}, so review {w} instead of rushing.'))
    else: add(d,dict(big=big,title=f'{p} moves forward again',short=f'Things loosen up with {w}.',body=f'{p} is moving forward again. Anything stuck around {w} should start to loosen up over the next week or two, most of all around {H[h]["area"]}.',theme=f'{p} moves forward again {nice(d)}.'))
for a,b in zip(days,days[1:]):
    for p in('jupiter','saturn','mars','rahu'):
        x=D[b][p]
        if D[a][p]['sign']==x['sign']: continue
        t=H[x['house']]['topic'];ar=H[x['house']]['area'];back=x['retrograde'] and p!='rahu'
        txt={'jupiter':('Growth','This is where life wants to open doors for you over the next several months'),'saturn':('Patience','This is where slow, steady effort pays off for a good while'),'mars':('Your drive','This is where your energy goes for the next several weeks'),'rahu':('Your hunger to grow','For about 18 months you will want more here')}[p]
        add(b,dict(big=p!='mars',title=f'{txt[0]} {"circles back" if back else "shifts"} to {t}',short=f'{p.title()} moves into a new area of your chart.',body=f'{p.title()} moves into the part of your chart about {ar}. {txt[1]}.'+(' It is a return trip, so finish what you left open.' if back else ''),theme=f'{txt[0]} {"circles back" if back else "shifts"} to {t} on {nice(b)}.' if p!='mars' else ''))
for y in(2026,2027): add(f'{y}-12-25',dict(big=False,title='Merry Christmas, Hunter',lead='Merry Christmas, Hunter.',short='Be with your people. Rest is allowed.',body='"For there is born to you today, in David\'s city, a Savior, who is Christ the Lord." Luke 2:11',theme=''))
add('2027-08-26',dict(big=True,title='Happy 27th birthday, Hunter',lead='Happy birthday, Hunter.',short='A new personal year starts today.',body='The Sun is back where it was when you were born, and Jupiter, the planet of growth and blessings, is close by it. That only happens about once every 12 years. Write down what you want this year to be about, and pray over it.',theme='Your 27th birthday is Aug 26, with Jupiter right by your Sun.',practice='Write a short letter to yourself about the year ahead'))
S=lambda f,t,l,b:{'from':f,'to':t,'label':l,'body':b}
STRETCH=[
 S('2026-08-01','2026-10-30','This season: quiet growth','Jupiter is in your rest and inner life area. The growth is happening inside first. Prayer and time alone are worth more than they look.'),
 S('2026-10-31','2027-01-24','This season: doors are opening','Jupiter (growth) is in the part of your chart about you. It is a good stretch to be seen and to believe in yourself a little more. It has been moving slowly since mid December, so there is no rush.'),
 S('2027-01-10','2027-04-01','Until April 1: your drive is resetting','Mars (energy) is moving backward. You may feel slower or more frustrated than normal. Rework your plan and save the big push for spring.'),
 S('2027-01-25','2027-06-25','This season: growth on the inside','Jupiter is back in your rest and inner life area. Finish healing and heart work you started last fall.'),
 S('2027-02-28','2027-06-20','Until mid June: let old anger go','Ketu, the letting go point, is passing over your Mars. Old frustration may come up so it can leave. Move your body and talk about it early.'),
 S('2027-06-26','2027-11-25','This season: your big year','Jupiter is back in the part of your chart about you, and this time it moves all the way through. Say yes to the things you have already prayed about and slept on.'),
 S('2027-07-31','2027-08-27','Right now: Jupiter is on your Sun','This happens about once every 12 years. Confidence, blessings and being seen all get a lift.'),
 S('2027-08-28','2027-09-17','Right now: Jupiter is on your voice','Great time to teach, publish, speak or share what you have been building.'),
 S('2026-08-01','2027-06-02','Slower lesson: trust','Saturn is in your deep change area until June 2027. It asks you to be careful with shared money and to build trust slowly.'),
 S('2027-06-03','2027-10-19','Slower lesson: faith','Saturn is in your faith and learning area. Regular study and steady habits of faith will hold you up.'),
 S('2027-10-20','2027-12-31','Slower lesson: trust, one more time','Saturn is back in your deep change area to finish up. Close out old debts, promises or resentments.'),
 S('2026-11-09','2027-12-31','Your bigger life chapter','You are in a long Mercury chapter (ideas, words, business) until 2040. Inside it, a Venus chapter (relationships, money, beauty) runs until September 2029.')]
# ---- pages
def card(k,t,short,more='',st=''):
    m=f'<div class="go-deeper-toggle" onclick="toggleDeeper(this)"><span class="arrow">▸</span>Go a little deeper</div><div class="go-deeper-body"><p>{more}</p></div>' if more else ''
    return f'<div class="info-card"{st}><div class="kicker">{k}</div><h4>{t}</h4><p>{short}</p>{m}</div>'
STORY=[
 ('ember','How You Show Up','You have a presence. Your Sun, your Mercury and your Rising sign are all in Leo, in the part of your chart that is all about you. People notice you, listen to you and remember what you said, even on days you are not trying. You were not made to blend in. The lesson is to let yourself be seen without feeling like you have to perform.'),
 ('sea','What People Do Not See','Underneath that is a very soft heart. Your Moon and Mars are both in Cancer, in the private part of your chart. You feel things deeply and usually work through them alone. People may think you are fine when you are carrying a lot. Quiet time, prayer and one or two safe people keep you well.'),
 ('sand','How You Build','Jupiter (growth) and Saturn (discipline) sit side by side in your career area. Part of you wants it to happen now. The other part wants it done right. You are not indecisive. You are built to make something that lasts, and the two sides need to take turns.'),
 ('ember','How You Love','Your Venus is in Virgo, so you show love by helping, fixing and remembering the little things. You can be hard on yourself about not being good enough. You are allowed to be loved before everything is perfect.'),
 ('sea','Where You Are Growing','Your path points toward community. Making things by yourself comes easily. The stretch is bringing people together around it, letting them help and letting them know you. Your opportunities tend to come through people you already know.'),
 ('sand','How You Make Good Choices','You have fast energy and slow clarity. When something lights you up you can move quicker than almost anyone. But big decisions need time, because your feelings rise and fall. The excited yes and the discouraged no are both just the wave. Wait until you feel calm, then choose.'),
 ('ember','The Thread Through Your Numbers','Your Life Path and your Expression are both 9, the number of finishing and giving away. Your heart number is 8, which is about new beginnings. So your life may keep asking you to complete something, hand it to the people who need it, and trust that a new door opens after.')]
CH=[(f's{i+1}',x[1]) for i,x in enumerate(STORY)]
story='\n'.join(f'<div class="story-block story-{c}" id="s{i+1}"><div class="story-block-label">✦ {t}</div><p>{b}</p></div>' for i,(c,t,b) in enumerate(STORY))+'''
<div class="highlight">All together: a leader's presence, a tender heart, and a builder's patience. Show up, feel it fully, sleep on the big stuff, and finish what you were given.</div>
<div class="reflect-label">Which part feels most true right now?</div><div class="reflect-chips" id="storyChips"></div>'''
GL=dict(rising='↑',sun='☉',moon='☽',mercury='☿',venus='♀',mars='♂',jupiter='♃',saturn='♄',rahu='☊',ketu='☋')
o=lambda h:f"{h}{ {1:'st',2:'nd',3:'rd'}.get(h,'th')}"
ved='<table class="ct">'+''.join(f'<tr onclick="openExplainer(\'{p}\')"><td>{GL[p]} {p.title()}{" ★" if p in("sun","moon") else ""}</td><td>{N[p]["sign"]} · {o(N[p]["house"])} · <em>{N[p]["nakshatra"]}</em></td></tr>' for p in GL)+'</table>'
# western, computed
jd=ge.BIRTH_JD; cusps,am=swe.houses(jd,ge.BIRTH_LAT,ge.BIRTH_LON,b'P')
def wh(x): return next(i+1 for i in range(12) if (x-cusps[i])%360<(cusps[(i+1)%12]-cusps[i])%360)
W=[('rising-w','↑ Rising',am[0],None,0)]+[(k+'-w',g+' '+n,*(lambda r:(r[0],wh(r[0]),r[3]))(swe.calc_ut(jd,c,swe.FLG_MOSEPH|swe.FLG_SPEED)[0])) for k,g,n,c in(('sun','☉','Sun',0),('moon','☽','Moon',1),('mercury','☿','Mercury',2),('venus','♀','Venus',3),('mars','♂','Mars',4),('jupiter','♃','Jupiter',5),('saturn','♄','Saturn',6),('uranus','♅','Uranus',7),('neptune','♆','Neptune',8),('pluto','♇','Pluto',9),('node','☊','N. Node',11))]
for k,n,x,h,sp in W: assert f'{ge.sign_of(x)} {int(x%30)}°' in EXPLAINER[k]['c'] and (h is None or o(h) in EXPLAINER[k]['c']),(k,x,h)
for p in N: assert N[p]['sign'] in EXPLAINER[p]['t'] and o(N[p]['house']) in EXPLAINER[p]['c'],p
west='<table class="ct">'+''.join(f'<tr onclick="openExplainer(\'{k}\')"><td>{n}{" ℞" if sp<0 and k!="node-w" else ""}</td><td>{ge.sign_of(x)} <em>{int(x%30)}°</em>{" · "+o(h) if h else ""}</td></tr>' for k,n,x,h,sp in W)+'</table>'
dash='''<div class="dash" onclick="openExplainer('dasha')"><div><span>Life chapter (Mahadasha)</span><b>Mercury</b><small>June 2023 to June 2040</small></div><div><span>Right now (Antardasha)</span><b>Mercury · Venus</b><small>Nov 2026 to Sept 2029</small></div><div><span>Before this</span><b>Mercury · Ketu</b><small>Nov 2025 to Nov 2026</small></div><div><span>Next</span><b>Mercury · Sun</b><small>Starts Sept 2029</small></div></div>'''
hdc='''<div class="dash b"><div onclick="openExplainer('hdtype')"><span>Type</span><b>Manifesting Generator</b><small>On track: satisfied. Off track: frustrated.</small></div><div onclick="openExplainer('authority')"><span>How you decide</span><b>Emotional</b><small>Wait for the gut yes, then sleep on it</small></div><div onclick="openExplainer('profile')"><span>Profile</span><b>4 / 6</b><small>Friend first, then role model</small></div><div onclick="showPage('hd')"><span>Channels</span><b>20–34 · 37–40 · 6–59</b></div></div>'''
numc='''<div class="dash" onclick="showPage('numbers')"><div><span>Life Path + Expression</span><b>9 + 9</b></div><div><span>Soul Urge</span><b>8</b></div><div><span>Personality</span><b>1</b></div></div>'''
t=lambda a,b:f'<div class="sb-t">{a}</div><div class="sb-s">{b}</div>'
hr='<hr class="sb-divider">'
side=t('Vedic chart','tap any planet for your reading')+ved+hr+dash+hr+t('Western chart','what most apps show · tap to read')+west+hr+t('Human Design','tap to learn')+hdc+hr+t('Your numbers','tap for numbers + verses')+numc+'<div class="sb-hint" style="margin-top:12px">★ = in its own sign, extra strong<br>℞ = retrograde at birth</div>'
chart=f'''<div class="two"><div class="info-card">{t('Vedic chart','follows the real stars · sign, house, star')}{ved}</div><div class="info-card">{t('Western chart','follows the seasons · sign, degree, house')}{west}</div></div>
{card('Why there are two','Same sky, two maps','Most apps use the Western chart, where you are a Virgo Sun, Virgo Rising and Cancer Moon. The Vedic chart lines up with the actual stars, about 24° earlier, so there you are a Leo Sun, Leo Rising and Cancer Moon.','Try holding both. Leo is the warm presence people feel. Virgo is the careful mind behind it. Your Moon is Cancer in both, so your heart is the one thing they fully agree on. Your daily guidance in this planner uses the Vedic chart.')}
{card('The loudest part','Leo Sun, Mercury and Rising together','Who you are, how you think and how you come across all sit in one place. What people see is really you.','When three big points land together, that area runs the show. For you it is identity and voice. When you are being yourself, everything else works better. When you shrink, everything feels off. Your Sun also rules your Rising sign, so it steers the whole chart, and it is strong there.')}
{card('The quiet part','Moon and Mars in Cancer','Your feelings and your drive both live in the private part of your chart. You recharge alone and you fight hardest for people you love.','Because Mars (anger, action) sits with your Moon (feelings), you might swallow frustration until it is too full. Getting it out early helps, by moving, writing, praying or just saying it. Cancer also makes you protective. People feel safe with you.')}
{card('Your work','Jupiter and Saturn in Taurus','You are here to build something steady that keeps growing. Fast launches are not the goal for you. Lasting is.','Jupiter and Saturn meet only about every 20 years, and you were born in one of those windows. Jupiter says dream it, Saturn says prove it. In Taurus, patience and quality win. Expect your work to get better and more respected with time.')}
{card('Your direction','Rahu in Gemini, Ketu in Sagittarius','You are growing toward friends, community and sharing ideas with a lot of people. Creating and believing come naturally already.','Rahu can make you feel behind or hungry for more. That is normal. Use it to get into better rooms, not to compare yourself. Ketu means you may overlook your own creative gift because it feels easy.')}
<div class="info-card" style="border-left:3px solid var(--ember)">{t('Your life chapter','tap for what it means')}{dash}</div>'''
g=lambda k,x,y,tx,on,sz=7.5:f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{sz}" fill="{"#fff" if on else "var(--text-light)"}" font-family="Inter" pointer-events="none">{tx}</text>'
def shp(tag,k,on): return f'<{tag} class="bg-shape" fill="var(--{"ember" if on else "card2"})" stroke="var(--border)" stroke-width="1.5" onclick="openCenter(\'{k}\')"/>'
bg='''<div class="info-card" style="text-align:center"><h4>Your Energy Map</h4><div class="hint-blurb" style="text-align:center;margin:0 0 4px">tap any shape</div><svg viewBox="0 0 240 300" class="bodygraph-svg" role="img" aria-label="Human Design map. Throat, Heart, Life Energy and Emotions are defined">'''+''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="var(--ember)" stroke-width="5" stroke-linecap="round"/>' for a,b,c,d in((104,126,104,205),(163,160,180,215),(140,221,170,221)))+\
 shp('polygon points="120,10 90,52 150,52"','head',0)+g('',120,41,'HEAD',0)+shp('polygon points="120,92 90,56 150,56"','ajna',0)+g('',120,71,'MIND',0)+shp('rect x="96" y="100" width="48" height="30" rx="4"','throat',1)+g('',120,118,'THROAT',1)+shp('polygon points="120,136 142,158 120,180 98,158"','g',0)+g('',120,161,'SELF',0)+shp('polygon points="152,142 176,150 167,174 144,165"','heart',1)+g('',160,161,'HEART',1,5.5)+shp('polygon points="40,200 82,222 40,244"','spleen',0)+g('',55,224,'INSTINCT',0,5)+shp('rect x="92" y="200" width="56" height="42" rx="4"','sacral',1)+g('',120,224,'ENERGY',1)+shp('polygon points="204,200 158,222 204,244"','solarplexus',1)+g('',187,224,'EMOTIONS',1,5)+shp('rect x="94" y="254" width="52" height="30" rx="4"','root',0)+g('',120,272,'ROOT',0)+'</svg><div class="bg-legend"><span class="bg-dot on"></span>Steady for you &nbsp; <span class="bg-dot"></span>Open, where you pick up on others</div></div>'
hd='\n'.join([bg,
 card('The one thing to remember','Fast energy, slow decisions','Do quickly what lights you up. Decide slowly on anything that matters.','You have a strong engine, and it connects right to your voice, so you go from "that is a good idea" to doing it in no time. That is a gift for everyday things. For big ones, like money, relationships, moves and partnerships, give yourself a few days.'),
 card('Your type','Manifesting Generator','You are built to do more than one thing, and to do it fast. Wait for something to spark a real gut yes, then go.','You might skip steps and have to circle back. That is normal for you. Changing your mind is normal too. Just tell the people it affects. Feeling satisfied at night means you used your energy well. Feeling frustrated is a sign to stop pushing and see what you are really excited about.'),
 card('How you decide','Emotional Authority','Your clear answer comes after the feeling settles.','Try this: when you are asked for something big, say "let me get back to you." Check how you feel at three different moments, like tired, happy and calm. If it is a yes in all three, it is a yes.'),
 card('Your role','Profile 4/6','Your friendships are your foundation, and your life experience becomes your message.','Until about 30 you learn by trying things, and some of them will not work out. After that you get more perspective. By around 50 people naturally look to you as an example. Your next opportunity will most likely come from someone who already knows you.'),
 card('Your built-in gifts','Three channels','<b>20–34:</b> you act in the moment and people can feel it. <b>37–40:</b> you show up for your community, and you need it to go both ways. <b>6–59:</b> you break down walls and help people feel close fast.','Because you give so much, watch for one-sided deals. The 37–40 gift works best when everyone is clear about what they are giving and getting. The 6–59 gift means people open up to you quickly, so choose carefully who you let in.'),
 card('Where you pick up on others','Your open centers','Head, Mind, Self, Instinct and Root are open. You take in other people\'s stress, questions and opinions there.','If you feel rushed or confused around certain people, step away for an hour. If the feeling leaves, it was not yours.'),
 card('Two systems, one message','Where your chart and design agree','Both say you are here to be seen and to move fast when it is right. Both say your feelings are deep and need private time. Both say people are your path.','',' style="border-left:3px solid var(--ember)"'),
 '<div class="reflect-label">This week, I…</div><div class="reflect-chips" id="hdChips"></div>'])
co=open('code_original.html').read(); no=open('numerology_original.html').read()
vl=''.join(f'<div class="deeper-item"><div class="deeper-item-label">Day {n} · {NUM_DAY[n][0]}</div>'+''.join(f'<div class="deeper-item-body" style="margin-bottom:6px"><i>{v[1]}</i> <b>{v[0]}</b></div>' for v in VERSES[n])+'</div>' for n in range(1,10))
numbers=f'''<p class="page-intro">Your birthday and your name each turn into a few simple numbers. Each one is paired with scripture. Here is the short version, then the full story below it.</p>
<div class="num-grid">
<div class="num-card"><div class="n-label">Life Path · your lesson</div><div class="n-val">9</div><div class="n-body">Finish what you were given and pass it on to people who need it.</div></div>
<div class="num-card"><div class="n-label">Expression · what you build</div><div class="n-val">9</div><div class="n-body">The same number twice. Your work and your life lesson are one and the same.</div></div>
<div class="num-card"><div class="n-label">Soul Urge · what you want</div><div class="n-val">8</div><div class="n-body">A fresh start. Deep down you want renewal, not a repeat.</div></div>
<div class="num-card"><div class="n-label">Personality · first impression</div><div class="n-val">1</div><div class="n-body">People see someone steady who knows who he is.</div></div></div>
{card('Your year in numbers','2026 is an 8. 2027 is a 9.','2026 is about a new chapter and using your strength. 2027 is about finishing, forgiving and handing things on. In 2028 you start a brand new nine year cycle at 1.','A 9 year is not the time to pile on ten new things. Complete what matters, clear out what does not, and leave room for what comes in 2028. Since 9 is your Life Path too, 2027 may feel very "you."')}
<div class="section-heading">Your numbers in scripture</div>
{co}
<div class="section-heading">Your daily verses</div>
<div class="info-card"><p>Each day has a number from 1 to 9, and that number picks the verse on your Today page. Here they all are.</p><div class="go-deeper-toggle" onclick="toggleDeeper(this)"><span class="arrow">▸</span>See all the verses</div><div class="go-deeper-body">{vl}</div></div>
<div class="section-heading">The full math</div>
<div class="info-card"><p>For when you want to see how every number was worked out.</p><div class="go-deeper-toggle" onclick="toggleDeeper(this)"><span class="arrow">▸</span>Show me the math</div><div class="go-deeper-body">{no}</div></div>'''
MONTHS=[[2026,m] for m in range(9,13)]+[[2027,m] for m in range(1,13)]
NATAL={k:{'sign':v['sign'],'deg':v['deg'],'house':v['house']} for k,v in N.items()}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
raw=dict(GUIDE=open('guide.html').read(),SIDE=side,STORY=story,CHART=chart,HD=hd,NUMBERS=numbers)
data=dict(EPHEMERIS={'daily':daily,'dasha':E['dasha']},KEY_DATES=dict(sorted(KD.items())),NATAL=NATAL,MONTHS=MONTHS,STORY_CHIPS=CH,STRETCH=STRETCH,**{k:globals()[k] for k in 'HOUSES G ENERGY WHY NUM_DAY VERSES WEEK_HOUSE PRACTICE_BY_HOUSE DESIGN_PRACTICES DOW_PRACTICES JOURNAL_BY_HOUSE NEW_MOON_PROMPT FULL_MOON_PROMPT EXPLAINER CENTER_INFO GLOSSARY'.split()})
T=open('template.html').read()
for k,v in {**raw,**{k:J(v) for k,v in data.items()}}.items():
    assert f'%%{k}%%' in T,k; T=T.replace(f'%%{k}%%',v)
assert '%%' not in T
open('../index.html','w').write(T); print(len(T)//1024,'KB',len(KD),'key dates')
