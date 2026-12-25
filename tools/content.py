# Hunter: all chart-specific copy, written in plain English for someone new to astrology.
# Vedic = Lahiri sidereal, whole-sign houses. Leo Rising: Le1 Vi2 Li3 Sc4 Sg5 Cp6 Aq7 Pi8 Ar9 Ta10 Ge11 Cn12.
def H_(name, topic, area, natal): return dict(name=name, topic=topic, area=area, natal=natal)
HOUSES = {
 1:H_('You + Your Presence','how you show up','how you show up, your body and your energy','Your Sun, Mercury and Rising all live here. It is the loudest part of your chart.'),
 2:H_('Money + What You Value','money and values','money, what you own, what you value and how you speak','Your Venus lives here.'),
 3:H_('Voice + Everyday Courage','communication','messages, conversations, siblings, short trips and everyday courage',''),
 4:H_('Home + Foundation','home and family','home, family, roots and feeling safe',''),
 5:H_('Creativity + Play','creativity and fun','creativity, joy, romance, kids and whatever lights you up','Ketu lives here. Creating comes naturally to you.'),
 6:H_('Daily Habits + Health','habits and health','routines, health, work tasks and solving problems',''),
 7:H_('Partnership','partnerships','partners, close one-on-one relationships and agreements',''),
 8:H_('Deep Change + Trust','big changes','big change, shared money, trust and what sits under the surface',''),
 9:H_('Faith + Big Adventures','faith, learning and travel','faith, learning, travel, mentors and meaning',''),
 10:H_('Career + Reputation','your work','career, reputation and what you are known for','Your Jupiter and Saturn both live here.'),
 11:H_('Friends + Goals','friendships and goals','friends, community, income from your work and long-term goals','Rahu lives here. This is where you are growing.'),
 12:H_('Rest + Inner World','rest and inner life','rest, sleep, prayer, imagination and time alone','Your Moon and Mars both live here.'),
}
# Each Moon stretch lasts 2-3 days, so every house gets three different days of guidance.
# (headline, guidance, do, skip)
G = {
1:[('Be seen today','This is your home turf. You feel more like yourself, and people notice you without you trying. Show up as you are and let things come to you.','Say yes to the one thing that makes you feel lit up.','Starting five things because you have the energy for five.'),
   ('Use your energy well','Your energy is still high and people are still paying attention. Point it at one thing that matters so it does not scatter.','Move your body, then go straight to your most important task.','Taking over something just because you could do it faster.'),
   ('Finish strong, then ease off','You have been "on" for a couple of days. Wrap up what you started and notice how your body feels.','Finish one thing you started this week.','Pushing past tired just to prove you can.')],
2:[('Get clear on money','Good day for simple, practical things. Look at what is coming in, what is going out, and whether it matches what you care about.','Look at one number you have been avoiding.','Buying something to change your mood.'),
   ('Know what you are worth','You can be harder on yourself than anyone else is. Today is a good day to notice what you do well and let it count.','Write down three things you did well this month.','Picking apart something that is already good.'),
   ('Keep it simple','Slow and steady wins today. Take care of what you already have before you add more.','Fix, clean or organize one thing you own.','Saying yes to a price or deal that feels off.')],
3:[('Say the thing','Your words land well today. If there is a message, call or conversation you have been putting off, this is a good time.','Send the message. Keep it short and honest.','Rewriting it ten times.'),
   ('Get your ideas out','Your mind is quick today. Write things down, record a voice note, or talk it through with someone you trust.','Get one idea out of your head and onto paper.','Promising a big yes in the middle of an exciting talk.'),
   ('Listen as much as you talk','You will learn something today if you leave space for it. Ask one more question than you normally would.','Check in on a sibling or a close friend.','Filling every quiet moment.')],
4:[('Come home to yourself','Your energy is quieter today and that is okay. Home, family and comfort will feel better than being out in the world.','Do one small thing that makes your space feel good.','Forcing a big social or work day.'),
   ('Look after your foundation','What you build out in the world sits on top of how you feel at home. Give that part some attention.','Call or sit with someone who feels like family.','Bringing work stress into the house.'),
   ('Let feelings settle','Old memories or feelings may come up. You do not have to fix them. Notice them and let them pass through.','Go to bed a little earlier.','Making a big decision about where or how you live today.')],
5:[('Have some fun','This is a playful, creative day. You make your best stuff when you are enjoying it, so let that lead.','Spend 20 minutes making something just because you want to.','Turning every fun idea into a project.'),
   ('Create without judging it','Ideas come easily to you here, almost too easily. Pick one and play with it. It does not have to be good yet.','Share something you made with one person.','Comparing it to someone else\'s.'),
   ('Follow the joy','Notice what makes you lose track of time. That is good information about where your energy wants to go.','Do something you loved as a kid.','Feeling guilty for enjoying your day.')],
6:[('Get things done','Good day for your to-do list. Small tasks, workouts and errands will feel satisfying once you start.','Pick your top three and finish them before you add more.','Trying to fix your whole life in one day.'),
   ('Tighten up one habit','You move fast, so you sometimes skip steps. Go back and catch the one you missed.','Choose one tiny habit you can repeat tomorrow.','Being hard on yourself about the habits you dropped.'),
   ('Look after your body','Your body does a lot for you. Give it water, real food and movement today.','Take a walk with no phone.','Saying yes to someone else\'s emergency by default.')],
7:[('Focus on one person','Today is about one-on-one time. You connect best when you go deep with one person instead of being everywhere.','Give someone your full attention with your phone away.','Assuming you know what they are thinking.'),
   ('Do it together','You do not have to carry everything alone. Someone may offer help or bring you something worth saying yes to.','Ask for help with one thing.','Doing it all yourself because it is quicker.'),
   ('Be fair and honest','Good day to talk about what is working between you and someone else, and what is not.','Say what you need in one clear sentence.','Agreeing just to keep the peace.')],
8:[('Slow down and go deeper','Feelings may run a little heavier today. Nothing is wrong. Something under the surface just wants your attention.','Name one thing you have been avoiding. You only have to name it.','Acting on a feeling the second it shows up.'),
   ('Let something go','Good day to clear out what is finished, like an old plan, an old worry or something you are still carrying for someone else.','Delete, donate or cancel one thing.','Digging for problems that are not there.'),
   ('Trust takes time','You do not have to share everything with everyone. Notice who actually feels safe to you.','Have one honest conversation, or write it down privately.','Lending money or signing anything today without sleeping on it.')],
9:[('Think bigger','Your mind wants to stretch. Learn something, plan a trip, or spend time with the big questions.','Read, watch or listen to something that lifts you up.','Arguing just to be right.'),
   ('Feed your faith','This is a good day for prayer, scripture, church, nature or anything that reminds you what this is all for.','Spend 15 quiet minutes with something that builds your faith.','Preaching when someone just needs you to listen.'),
   ('Share what you have learned','Something you have been through could really help somebody else today.','Teach or encourage one person.','Planning so far ahead that you miss today.')],
10:[('Take one visible step','People notice your work today. You are building something that lasts, so choose the step that will still matter in a year.','Do the one work task that moves things forward.','Measuring your whole life by today\'s progress.'),
   ('Build it to last','Part of you wants to grow fast and part of you wants to do it right. You need both. Today, let "do it right" lead.','Fix the part you rushed.','Launching something half ready because you feel behind.'),
   ('Lead by example','People are watching how you do things as much as what you do. Quiet, steady work speaks for you today.','Follow through on something you promised.','Taking feedback as a verdict on who you are.')],
11:[('Find your people','Good day for friends, community and teamwork. Your biggest growth in life comes through people, so do not sit this one out.','Reach out to a friend you have been meaning to text.','Saying yes to every invite.'),
   ('Check in on your goals','Step back and look at where you are headed. Is the goal still yours, or did it used to be?','Write down one goal for the next three months.','Chasing something only because it looks impressive.'),
   ('Give and receive','The right people give back. Notice where the energy goes both ways today.','Introduce two people, or join in on something.','Overgiving to people who only take.')],
12:[('Rest is the plan','These are your most important rest days of the month. Your feelings live here, so you may feel tired, tender or extra tuned in.','Block off real quiet time. Prayer, sleep, music or nature.','Thinking that needing rest means you are falling behind.'),
   ('Go inward','You process things privately, and people do not always see it. Give yourself space to feel it without explaining it.','Write one honest page that nobody will read.','Hiding out if you really need a hug or a talk.'),
   ('Refuel before you go again','Your energy comes back soon. Let today be slow so you are ready when it does.','Do the easy version of everything.','Starting something new today.')],
}
ENERGY = {1:3,2:2,3:3,4:1,5:3,6:2,7:2,8:1,9:3,10:3,11:3,12:1}
WHY = {
 1:'The Moon is passing over your Sun, Mercury and Rising sign, so your personality is turned up.',
 2:'The Moon is in the part of your chart about money and self-worth, near your Venus.',
 3:'The Moon is in the part of your chart about your voice and conversations.',
 4:'The Moon is in the part of your chart about home and family.',
 5:'The Moon is in the part of your chart about creativity and fun, near a point called Ketu that shows what comes naturally to you.',
 6:'The Moon is in the part of your chart about habits, work tasks and health.',
 7:'The Moon is in the part of your chart about partnership, directly across from your Sun.',
 8:'The Moon is in the part of your chart about deep change and trust.',
 9:'The Moon is in the part of your chart about faith, learning and travel.',
 10:'The Moon is in the part of your chart about career, near your Jupiter (growth) and Saturn (discipline).',
 11:'The Moon is in the part of your chart about friends and goals, near a point called Rahu that shows where you are growing.',
 12:'The Moon is back where it was when you were born, in the part of your chart about rest and inner life. This happens once a month and works like an emotional reset.',
}
PRACTICE_BY_HOUSE = {1:'Move your body for 10 minutes',2:'Check one thing in your money, calmly',3:'Send one message you have been putting off',4:'Do one small thing that makes home feel better',5:'Spend 15 minutes on something just for fun',6:'Finish one task from start to end',7:'Give one person your full attention',8:'Name one thing you have been avoiding',9:'Read or listen to something that builds you up',10:'Take one visible step on your work',11:'Reach out to a friend',12:'Take 15 quiet minutes with no screen'}
DESIGN_PRACTICES = [
 'Notice what gives you a quick gut "yes" today, and follow that one',
 'Sleep on any big decision. Your clear answer comes tomorrow or later',
 'Before you switch directions, tell the people it affects',
 'If you feel frustrated, slow down and check whether you skipped a step',
 'Notice your mood without fixing it. Is it high, low or in the middle?',
 'Wait for something real to respond to before you push',
 'Talk to one of your close people. Your best doors open through them']
DOW_PRACTICES = {0:'Sunday: rest, worship, and do something that makes you feel like yourself',1:'Monday: ask yourself how you really feel before you start the week',2:'Tuesday: take one bold first step',3:'Wednesday: write down your best idea before you lose it',4:'Thursday: learn something or help someone grow',5:'Friday: make time for people you love',6:'Saturday: finish something small, then really rest'}
JOURNAL_BY_HOUSE = {
 1:['When do I feel most like myself?','What do I want people to feel when I walk in the room?','What does my body need from me?'],
 2:['What do I really value, and does my spending show it?','What am I good at that I brush off?','What would "enough" look like for me?'],
 3:['What have I been meaning to say, and to whom?','What idea keeps coming back to me?','Who would I love to hear from? Can I reach out first?'],
 4:['What makes me feel safe?','What did my family give me that I want to keep?','What is one thing I can let settle instead of solve?'],
 5:['What would I make if nobody was watching?','What did I love as a kid that I could bring back?','When did I last lose track of time in a good way?'],
 6:['Which habit helps me the most right now?','What small thing would make my days easier?','What is my body asking me for?'],
 7:['Who is one person I could go deeper with?','Where could I let someone help me?','What do I need to say out loud in a relationship?'],
 8:['What am I ready to let go of?','What fear has been quietly running the show?','Who do I really trust, and why?'],
 9:['What do I believe now that I did not believe five years ago?','Where have I seen God show up for me lately?','What have I been through that could help someone else?'],
 10:['What do I want to be known for?','What am I rushing that deserves more time?','What have I built that I am proud of?'],
 11:['Who are my people right now?','What goal am I working toward, and is it still mine?','Where does the energy go both ways in my life?'],
 12:['What am I feeling that I have not told anyone?','Where do I need more rest than I am allowing?','What would I pray for if I were completely honest?']}
NEW_MOON_PROMPT='New moon: what is one thing I want to start this month?'
FULL_MOON_PROMPT='Full moon: what is ready to be seen, finished or let go?'
SEED={1:'a fresh start for yourself, like your health, your look or your energy',2:'a money goal',3:'a conversation you want to have or a new way to speak up',4:'something you want for your home or family',5:'a creative project or something fun',6:'one new healthy habit',7:'something you want in a relationship',8:'something you are ready to change',9:'something you want to learn, or a trip',10:'a goal for your work',11:'a goal that involves your friends or community',12:'a prayer or rest practice'}
WEEK_HOUSE={h:(G[h][0][0],t) for h,t in {
 1:'High energy and high visibility. A good time to show up and start what feels right.',2:'Good for budgets, practical things and remembering your worth.',3:'Good for messages, calls, writing and speaking up.',4:'Quieter days. Tend your home and the people closest to you.',5:'Make something, play and enjoy yourself.',6:'Great for to-do lists, workouts and routines.',7:'Close relationships come first. Listen a little more than usual.',8:'Go slow. Good for honest talks and letting things go.',9:'Learn, explore and feed your faith.',10:'Good for visible work and steady progress.',11:'See friends, join in and look at your long-term goals.',12:'Your monthly reset. Protect your sleep and your quiet.'}.items()}

# explainer: title, coords, what it means, you, use it, nakshatra, body key for live "right now"
def X(t,c,what,you,use,nak='',body=''): return dict(t=t,c=c,what=what,you=you,use=use,nak=nak,body=body)
EXPLAINER={
'rising':X('Leo Rising','1st House · Your chart ruler is the Sun','Your Rising sign is the sign that was coming up on the horizon when you were born. It is how you meet the world and what people feel first.','Leo Rising gives you a warm, noticeable presence. People tend to look your way even when you are quiet. Leo is ruled by the Sun, so your Sun steers your whole chart.','You do not have to perform. When you simply show up as yourself, people follow.','Purva Phalguni, the star of rest and enjoyment. Your charm is easy, not forced, and you do better when life has some fun in it.'),
'sun':X('Sun in Leo ★','1st House · In its own sign','The Sun is your core self. It shows your confidence and what makes you feel alive.','Your Sun is in Leo, the sign it rules, so it is strong. It sits in your 1st house, which is all about you. Being a leader is not something you have to learn. It is something you have to allow.','Do one thing a week that is fully yours. When you dim yourself, your whole chart goes quiet.','Magha, the royal star. It is about family line, legacy and respect for those who came before you. You carry something forward.','sun'),
'moon':X('Moon in Cancer ★','12th House · In its own sign','The Moon is your feelings, and what you need to feel safe.','Your Moon is in Cancer, the sign it rules, so your heart is deep and caring. It sits in your 12th house, the private one. You feel a lot more than you show.','Give yourself time alone to work through feelings, and let one or two safe people in on it.','Punarvasu, "the return of the light." After hard times you find your way back. You really do bounce back.','moon'),
'mercury':X('Mercury in Leo','1st House · Right beside your Rising','Mercury is how you think and talk.','Yours sits right on your Rising point, so your mind and your words are a big part of how people know you. You speak with heart and confidence.','Teach, write, talk, record. Your voice is one of your best tools.','Purva Phalguni. You explain things in a way that feels warm and easy to be around.','mercury'),
'venus':X('Venus in Virgo','2nd House · Money + What You Value','Venus is love, beauty and what you enjoy.','You show love by helping, fixing and paying attention to small things. Venus has to work a little harder in Virgo, so you can be picky, most of all with yourself.','Let "good" be good. Tell people you love them in words too, because they may not notice the quiet ways you show it.','Uttara Phalguni, the star of loyal friendship. You keep your promises.','venus'),
'mars':X('Mars in Cancer','12th House · Rest + Inner World','Mars is your drive and how you handle anger.','Your drive runs on feeling. When you care, nobody works harder. When you do not, it is hard to move. Because it is in your private house, you may hold frustration in until it spills over.','Move your body when you are upset. Say "that bothered me" while it is still small.','Ashlesha, a sharp and perceptive star. You can read what is really going on under the surface.','mars'),
'jupiter':X('Jupiter in Taurus','10th House · Career + Reputation','Jupiter is growth, blessings and wisdom.','It sits in your career house, so your work is where life wants to open doors for you. In Taurus, that growth is steady and real, not overnight.','Choose the slow yes over the fast one. What you build patiently keeps paying you back.','Rohini, the star of growth. Things you tend to really do grow.','jupiter'),
'saturn':X('Saturn in Taurus','10th House · Career + Reputation','Saturn is discipline, time and lessons.','It sits next to Jupiter in your career house. One wants to grow and the other wants it done right. It can feel like pushing the gas and the brake together, but it is why your work can last.','When you feel behind, remember Saturn rewards the people who stay. Your work gets stronger with age.','Krittika, a star of fire and focus. You can cut through what does not matter.','saturn'),
'rahu':X('Rahu in Gemini','11th House · Friends + Goals','Rahu is not a planet. It is a point that shows what you are hungry for and growing toward.','Yours points to community, ideas and bringing people together. It might feel new or stretch you a bit. That is how you know it is the right direction.','Put yourself in rooms with people who think big. You grow faster in a group than alone.','Punarvasu, the same star as your Moon. Your growth is about bringing light back to people.','rahu'),
'ketu':X('Ketu in Sagittarius','5th House · Creativity + Play','Ketu is the point across from Rahu. It shows what already comes naturally.','Creativity, belief and big ideas come so easily to you that you may not see them as gifts.','Use the gift, then share it. Creating by yourself is comfortable. Bringing it to people is the growth.','Uttara Ashadha, the star of lasting victory. What you believe in holds up.','ketu'),
'dasha':X('Your Life Chapter: Mercury','June 2023 to June 2040','Vedic astrology splits life into long chapters, each led by one planet.','You are in a Mercury chapter until 2040. It is about ideas, words, learning, technology and business. Mercury sits right on your Rising point, so this chapter is a very personal one.','Since November 2026 you have also been in a smaller Venus chapter, until September 2029. It brings in relationships, money, beauty and things people enjoy using. Build things that are both useful and lovely.'),
'rising-w':X('Western Rising: Virgo','Virgo 8°','This is how you come across, using the Western system that most apps use.','You seem thoughtful, observant and put together. People trust you with details.','Your Vedic Rising is Leo. Both are true. You have a warm presence with a careful eye.'),
'sun-w':X('Western Sun: Virgo','Virgo 3° · 12th House','This is your "what\'s your sign?" answer.','Virgo Suns like to be useful and get it right. You notice what others miss. Yours is in the quiet 12th house, so a lot of your best work happens behind the scenes.','Let people see the work before it is perfect.'),
'moon-w':X('Western Moon: Cancer','Cancer 24° · 11th House','This is your emotional side in the Western system.','Cancer is protective, loyal and caring. Your Moon is Cancer in both systems, so this one is a sure thing. It sits exactly beside your North Node, the point that shows where you are growing.','Friends become family for you. Choose them well.'),
'mercury-w':X('Western Mercury: Virgo','Virgo 8° · 12th House, right on your Rising','How you think and talk.','You have a sharp, detailed mind, and it is one of the first things people notice about you.','Write things down. Your mind relaxes when it is organized.'),
'venus-w':X('Western Venus: Virgo','Virgo 24° · 1st House','How you love.','You show love through actions and small, thoughtful things.','Let people do things for you too.'),
'mars-w':X('Western Mars: Leo','Leo 16° · 12th House','Your drive.','You have a lot of fire and pride, and you keep most of it private.','Let people see that you want it.'),
'jupiter-w':X('Western Jupiter: Gemini','Gemini 9° · 10th House','Where life opens doors.','Your luck in work comes through ideas, teaching, writing and connecting people.','Keep learning out loud.'),
'saturn-w':X('Western Saturn: Gemini','Gemini 0° · 9th House','Your lessons.','You take faith and knowledge seriously, and you want to know something is true before you teach it.','You can share what you know now. You do not have to know it all first.'),
'uranus-w':X('Western Uranus: Aquarius ℞','Aquarius 18° · 6th House','Where you break the mold. Everyone born within a few years of you shares this sign, so the house is the personal part.','You do not do well with a boring routine. You need to invent your own.','Change up your routine before you quit it.'),
'neptune-w':X('Western Neptune: Aquarius ℞','Aquarius 4° · 5th House','Imagination and dreams. The sign is shared by your whole generation.','You have a big creative imagination, and it is tied to helping people.','Make room for daydreaming.'),
'pluto-w':X('Western Pluto: Sagittarius','Sagittarius 10° · 4th House','Deep change. The sign is shared by your whole generation.','Home and family have probably shaped you in powerful ways.','You get to decide what your own family pattern looks like.'),
'node-w':X('Western North Node: Cancer','Cancer 24° · 11th House','Where you are growing.','It sits exactly beside your Moon, so your growth and your heart point the same way, toward caring for a community.','When you are lost, go back to who you care about.'),
'hdtype':X('Manifesting Generator','Human Design · Your type','Human Design is a system that maps how your energy works. Your type is the big picture.','You are fast, and you are built to do more than one thing. You have steady energy when you love what you are doing, and almost none when you do not.','Wait for something to spark a gut "yes," then go. Tell people before you change direction. If you feel satisfied, you are on track. If you feel frustrated, you probably skipped a step or said yes to the wrong thing.'),
'authority':X('Emotional Authority','Human Design · How you decide','Your authority is the most reliable way for you to make a decision.','Your feelings move in waves, up and down. At the top everything sounds amazing. At the bottom nothing does. Neither one is the real answer.','Sleep on it. If it is still a yes after a few days, once the excitement or the worry wears off, it is a real yes. "Let me get back to you" is your best sentence.'),
'profile':X('Profile 4/6','Human Design · Your role','Your profile is the role you tend to play in life.','The 4 means your opportunities come through people you already know. The 6 means you learn by trying things until about age 30, then you step back, and later people look to you as an example.','Take care of your friendships. And go easy on yourself about mistakes in your 20s. That is you doing it right.'),
}
CENTER_INFO={
 'head':('Head','Open','Questions and inspiration. You pick up other people\'s questions. Not every one of them is yours to answer.'),
 'ajna':('Mind','Open','How you make sense of things. You can see many sides. You do not have to be certain to be right.'),
 'throat':('Throat ✦','Defined. Steady for you','Speaking and doing. Yours is connected right to your energy, so you go from idea to action fast.'),
 'g':('Identity','Open','Direction and love. The places and people around you affect you a lot. Pick the right rooms and the right direction shows up.'),
 'heart':('Heart ✦','Defined. Steady for you','Willpower and promises. When you give your word you can keep it, so only promise what you mean.'),
 'spleen':('Instinct','Open','Health and safety. You can hold on to things or people too long because they feel safe. Ask if it is still good for you.'),
 'sacral':('Life Energy ✦','Defined. Steady for you','Your engine. It switches on when you love what you are doing. Use it up each day and you will sleep well.'),
 'solarplexus':('Emotions ✦','Defined. This is how you decide','Your feelings come in waves and other people can feel them. Wait for calm before you choose.'),
 'root':('Pressure','Open','Stress and hurry. You can feel rushed by other people. Most "urgent" things can wait.'),
}
GLOSSARY=[
 ('Rising','Rising Sign','Basics','The sign on the horizon the moment you were born.','It is how you meet the world and what people feel first.','Leo in Vedic. Virgo in Western.'),
 ('Houses','Houses','Basics','The 12 areas of life in your chart.','Each house covers one part of life, like money, home or friends.','Your busiest are the 1st (you), the 10th (career) and the 12th (rest).'),
 ('Vedic','Vedic Astrology','Basics','The traditional astrology of India. It follows the real star constellations.','It sits about 24° behind the Western system, so your signs can be different.','Leo Sun, Leo Rising and Cancer Moon.'),
 ('Western','Western Astrology','Basics','The system most apps and horoscopes use. It follows the seasons.','Neither one is wrong. They are two maps of the same sky.','Virgo Sun, Virgo Rising and Cancer Moon.'),
 ('chart ruler','Chart Ruler','Your Chart','The planet that steers your whole chart.','It is the planet that rules your Rising sign.','Yours is the Sun, and it is strong.'),
 ('[Nn]akshatra','Nakshatra','Your Chart','One of 27 smaller sections of the sky used in Vedic astrology.','Think of it as zooming in on a sign for more detail.','Tap any planet in your chart to read yours.'),
 ('Rahu','Rahu','Your Chart','A point that shows what you are growing toward.','It feels new and a bit uncomfortable, and that is the point.','Friends, community and big goals.'),
 ('Ketu','Ketu','Your Chart','A point that shows what already comes naturally.','It is a gift you may not notice.','Creativity and big ideas.'),
 ('[Rr]etrograde','Retrograde','Timing','When a planet looks like it is moving backward.','It is a good time to review and fix things instead of launching new ones.','Your calendar marks each one.'),
 ('New [Mm]oon','New Moon','Timing','The start of the Moon\'s monthly cycle.','A good time to start something small.','Each one on your calendar says what to start.'),
 ('Full [Mm]oon','Full Moon','Timing','The peak of the Moon\'s monthly cycle.','Feelings run higher and things get finished.','Sleep on decisions around these days.'),
 ('[Ee]clipse','Eclipse','Timing','An extra strong new or full moon.','Things can start or end faster than expected.','Watch first, decide later.'),
 ('life chapter','Life Chapter (Dasha)','Timing','A long season of life led by one planet.','Vedic astrology times these from your Moon at birth.','Mercury until 2040, with a Venus chapter inside it until September 2029.'),
 ('Human Design','Human Design','Human Design','A system that maps how your energy works and how you decide.','It mixes astrology with a few older traditions.','You are a Manifesting Generator who decides by waiting out your feelings.'),
 ('Manifesting Generator','Manifesting Generator','Human Design','Fast, multi-passionate energy.','Wait for a gut yes, then move quickly.','That is you.'),
 ('Emotional Authority','Emotional Authority','Human Design','Deciding after your feelings settle.','There is no truth in the heat of the moment, high or low.','Sleep on anything big.'),
 ('Personal Day','Personal Day','Numbers','A number from 1 to 9 that sets the tone of each day.','It comes from your birthday plus the date.','It picks your daily verse.'),
 ('Personal Year','Personal Year','Numbers','The theme of your whole year.','It changes every January.','2026 is an 8 (new chapter). 2027 is a 9 (finish and let go).'),
 ('Life Path','Life Path','Numbers','The main lesson of your life, from your birth date.','It never changes.','9. Finish things and hand them on.'),
]
NUM_DAY={ # personal day: word, plain guidance
 1:('Start','A good day for a first step.'),2:('Together','Go slower and do it with someone.'),3:('Speak','Say the real thing out loud.'),4:('Build','Do the steady, unglamorous work.'),5:('Change','Stay flexible. Plans may shift for a good reason.'),6:('Care','Show up for one person who needs you.'),7:('Reflect','Pull back, pray, think. Let decisions wait.'),8:('New chapter','Clear something out and use your strength well.'),9:('Finish','Wrap something up and let it go.')}
VERSES={ # Hunter's original verses first, then one more for each number (World English Bible, public domain)
 1:[('Isaiah 44:6','"I am the first and I am the last; apart from me there is no God."','Start with God, and the rest gets put in order.'),('Isaiah 43:19','"Behold, I will do a new thing. It springs out now. Don\'t you know it?"','Something new may already be starting. Look for it.')],
 2:[('Ecclesiastes 4:9–10','"Two are better than one... If either of them falls down, one can help the other up."','Let someone help you today, or be the one who helps.'),('Ecclesiastes 4:9','"Two are better than one, because they have a good reward for their labor."','What you are working on may go better with a partner.')],
 3:[('Ecclesiastes 4:12','"...a cord of three strands is not quickly broken."','Lean on the people and the faith that hold you up.'),('Proverbs 16:24','"Pleasant words are a honeycomb, sweet to the soul, and health to the bones."','Your words matter today. Make them kind.')],
 4:[('Isaiah 11:12 (KJV)','"...and gather together the dispersed of Judah from the four corners of the earth."','Bring your scattered pieces back together.'),('Luke 16:10','"He who is faithful in a very little is faithful also in much."','The small task counts. Do it well.')],
 5:[('Ephesians 2:8','"For it is by grace you have been saved, through faith — and this is not from yourselves, it is the gift of God."','You do not have to earn it. Take the pressure off.'),('Galatians 5:1','"Stand firm therefore in the liberty by which Christ has made us free, and don\'t be entangled again with a yoke of bondage."','You are free to choose differently today.')],
 6:[('Genesis 1:31','"God saw all that he had made, and it was very good. And there was evening, and there was morning — the sixth day."','Look at what you have made and let it be good.'),('1 Corinthians 16:14','"Let all that you do be done in love."','A simple test for everything on your list today.')],
 7:[('Genesis 2:2–3','"By the seventh day God had finished the work he had been doing, so on the seventh day he rested from all his work."','Even God rested. You can too.'),('Psalm 46:10','"Be still, and know that I am God."','Find ten still minutes.')],
 8:[('Colossians 3:23','"And whatever you do, work heartily, as for the Lord, and not for men."','Do it with your whole heart, not for the applause.'),('Genesis 17:12','"Every male among you who is eight days old must be circumcised" — the sign of a covenant renewed.','Eight is about renewing a promise. Which one matters to you?')],
 9:[('Matthew 27:45–46 (KJV)','"Now from the sixth hour there was darkness over all the land unto the ninth hour... about the ninth hour Jesus cried with a loud voice."','Hard endings are not the end of the story.'),('Galatians 6:9','"Let us not be weary in doing good, for we will reap in due season, if we don\'t give up."','You are closer than it feels. Keep going.')]}
