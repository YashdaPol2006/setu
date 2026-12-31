"""
Lessons 1 and 2 (v2) for phy11_laws_of_motion, Hindi + Marathi.

Follows the topics of NCERT Class 11 Physics, Chapter "Laws of Motion" (force, contact/non-contact
forces, Aristotle's idea, Galileo's slopes, inertia, Newton's first law). L6 is textbook-style English
written for SETU (not copied from the book); swap in the exact NCERT sentence where wanted.

Levels: 1 mother tongue · 2 mother tongue + English terms in brackets · 3 code-mixed ·
        4 English + mother-tongue glosses · 5 simple English · 6 textbook English.

Run from the repo root:  python content/pipeline/lessons_1_2_v2.py
It replaces lessons l1 and l2 in content/chapter_hi.json and content/chapter_mr.json
(and the frontend mock fixture for Hindi). Needs native-speaker review before the demo.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# ---------- sentence data: id, terms, glosses{lang}, levels{lang: [L1..L5]}, L6 ----------
S = []


def sent(sid, terms, l6, hi, mr, g_hi, g_mr):
    S.append(dict(id=sid, terms=terms, l6=l6, hi=hi, mr=mr, g_hi=g_hi, g_mr=g_mr))


# ===== Lesson 1: Force =====
# P1 — what a force is
sent('l1p1s1', ['force'], 'A force is a push or a pull on an object.',
     ['किसी वस्तु पर लगाया गया धक्का या खिंचाव बल कहलाता है।',
      'किसी वस्तु पर लगाया गया धक्का (push) या खिंचाव (pull) बल (force) कहलाता है।',
      'किसी object पर लगाया गया push या pull, force कहलाता है।',
      'A force (बल) is a push (धक्का) or a pull (खिंचाव) on an object (वस्तु).',
      'A force is a push or a pull.'],
     ['एखाद्या वस्तूवर दिलेला धक्का किंवा ओढ म्हणजे बल.',
      'एखाद्या वस्तूवर दिलेला धक्का (push) किंवा ओढ (pull) म्हणजे बल (force).',
      'एखाद्या object वर दिलेला push किंवा pull म्हणजे force.',
      'A force (बल) is a push (धक्का) or a pull (ओढ) on an object (वस्तू).',
      'A force is a push or a pull.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p1s2', ['force'], 'We cannot see a force, but we can see what it does to an object.',
     ['हम बल को देख नहीं सकते, पर वह वस्तु पर जो असर करता है, उसे देख सकते हैं।',
      'हम बल (force) को देख नहीं सकते, पर वह वस्तु (object) पर जो असर (effect) करता है, उसे देख सकते हैं।',
      'हम force को देख नहीं सकते, पर object पर उसका effect ज़रूर दिखता है।',
      'We cannot see a force (बल), but we can see its effect (असर) on an object.',
      'We cannot see a force, but we can see what it does.'],
     ['आपण बल पाहू शकत नाही, पण ते वस्तूवर काय परिणाम करते ते पाहू शकतो.',
      'आपण बल (force) पाहू शकत नाही, पण ते वस्तूवर (object) काय परिणाम (effect) करते ते पाहू शकतो.',
      'आपण force पाहू शकत नाही, पण object वर त्याचा effect नक्की दिसतो.',
      'We cannot see a force (बल), but we can see its effect (परिणाम) on an object.',
      'We cannot see a force, but we can see what it does.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p1s3', ['force'],
     'A force can start or stop motion, change the speed of an object, or change its direction.',
     ['बल किसी गति को शुरू या बंद कर सकता है, वस्तु की चाल बदल सकता है, या उसकी दिशा बदल सकता है।',
      'बल (force) किसी गति (motion) को शुरू या बंद कर सकता है, वस्तु की चाल (speed) बदल सकता है, या उसकी दिशा (direction) बदल सकता है।',
      'Force किसी motion को start या stop कर सकता है, speed बदल सकता है, या direction बदल सकता है।',
      'A force (बल) can start or stop motion (गति), change speed (चाल), or change direction (दिशा).',
      'A force can start or stop a moving thing, make it faster or slower, or turn it.'],
     ['बल एखादी गती सुरू किंवा बंद करू शकते, वस्तूची चाल बदलू शकते, किंवा तिची दिशा बदलू शकते.',
      'बल (force) एखादी गती (motion) सुरू किंवा बंद करू शकते, वस्तूची चाल (speed) बदलू शकते, किंवा तिची दिशा (direction) बदलू शकते.',
      'Force एखादी motion start किंवा stop करू शकते, speed बदलू शकते, किंवा direction बदलू शकते.',
      'A force (बल) can start or stop motion (गती), change speed (चाल), or change direction (दिशा).',
      'A force can start or stop a moving thing, make it faster or slower, or turn it.'],
     {'force': 'बल'}, {'force': 'बल'})

# P2 — contact and non-contact forces
sent('l1p2s1', ['force'], 'Some forces act only when two objects touch each other; these are called contact forces.',
     ['कुछ बल तभी लगते हैं जब दो वस्तुएँ एक-दूसरे को छूती हैं; इन्हें संपर्क बल कहते हैं।',
      'कुछ बल (forces) तभी लगते हैं जब दो वस्तुएँ एक-दूसरे को छूती (touch) हैं; इन्हें संपर्क बल (contact forces) कहते हैं।',
      'कुछ forces तभी लगते हैं जब दो objects touch करते हैं; इन्हें contact forces कहते हैं।',
      'Some forces (बल) act only when two objects touch (छूना); they are called contact forces (संपर्क बल).',
      'Some forces work only when two things touch. These are contact forces.'],
     ['काही बले तेव्हाच लागतात जेव्हा दोन वस्तू एकमेकांना स्पर्श करतात; त्यांना संपर्क बले म्हणतात.',
      'काही बले (forces) तेव्हाच लागतात जेव्हा दोन वस्तू एकमेकांना स्पर्श (touch) करतात; त्यांना संपर्क बले (contact forces) म्हणतात.',
      'काही forces तेव्हाच लागतात जेव्हा दोन objects touch करतात; त्यांना contact forces म्हणतात.',
      'Some forces (बल) act only when two objects touch (स्पर्श); they are called contact forces (संपर्क बल).',
      'Some forces work only when two things touch. These are contact forces.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p2s2', ['force'], 'Pushing a box or kicking a football are examples of contact forces.',
     ['डिब्बे को धकेलना या फ़ुटबॉल को किक मारना संपर्क बल के उदाहरण हैं।',
      'डिब्बे को धकेलना (pushing a box) या फ़ुटबॉल को किक मारना (kicking) संपर्क बल (contact force) के उदाहरण (examples) हैं।',
      'Box को push करना या football को kick करना contact force के examples हैं।',
      'Pushing (धकेलना) a box or kicking (किक मारना) a football are examples of contact forces (संपर्क बल).',
      'Pushing a box and kicking a ball are contact forces.'],
     ['खोका ढकलणे किंवा फुटबॉलला लाथ मारणे ही संपर्क बलाची उदाहरणे आहेत.',
      'खोका ढकलणे (pushing a box) किंवा फुटबॉलला लाथ मारणे (kicking) ही संपर्क बलाची (contact force) उदाहरणे (examples) आहेत.',
      'Box ला push करणे किंवा football ला kick करणे ही contact force ची examples आहेत.',
      'Pushing (ढकलणे) a box or kicking (लाथ मारणे) a football are examples of contact forces (संपर्क बल).',
      'Pushing a box and kicking a ball are contact forces.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p2s3', ['force', 'mass'], 'Gravity is a force that acts without touching: the Earth pulls every object that has mass.',
     ['गुरुत्व बल बिना छुए लगता है: पृथ्वी हर उस वस्तु को खींचती है जिसमें द्रव्यमान है।',
      'गुरुत्व बल (gravity force) बिना छुए लगता है: पृथ्वी (Earth) हर उस वस्तु को खींचती (pulls) है जिसमें द्रव्यमान (mass) है।',
      'Gravity एक force है जो बिना touch किए लगता है: Earth हर उस object को pull करती है जिसमें mass है।',
      'Gravity is a force (बल) that acts without touching: the Earth pulls (खींचना) every object that has mass (द्रव्यमान).',
      'Gravity is a force that works without touching. The Earth pulls everything that has mass.'],
     ['गुरुत्वाकर्षण बल स्पर्श न करता लागते: पृथ्वी वस्तुमान असलेल्या प्रत्येक वस्तूला ओढते.',
      'गुरुत्वाकर्षण बल (gravity force) स्पर्श न करता लागते: पृथ्वी (Earth) वस्तुमान (mass) असलेल्या प्रत्येक वस्तूला ओढते (pulls).',
      'Gravity हे एक force आहे जे touch न करता लागते: Earth mass असलेल्या प्रत्येक object ला pull करते.',
      'Gravity is a force (बल) that acts without touching: the Earth pulls (ओढते) every object that has mass (वस्तुमान).',
      'Gravity is a force that works without touching. The Earth pulls everything that has mass.'],
     {'force': 'बल', 'mass': 'द्रव्यमान'}, {'force': 'बल', 'mass': 'वस्तुमान'})

# P3 — Aristotle's idea and friction
sent('l1p3s1', ['force'], 'Aristotle believed that a body keeps moving only as long as a force keeps pushing it.',
     ['अरस्तू मानते थे कि कोई पिंड तभी तक चलता रहता है जब तक कोई बल उसे धकेलता रहे।',
      'अरस्तू (Aristotle) मानते थे कि कोई पिंड (body) तभी तक चलता रहता है जब तक कोई बल (force) उसे धकेलता (push) रहे।',
      'Aristotle मानते थे कि कोई body तभी तक move करती है जब तक कोई force उसे push करता रहे।',
      'Aristotle (अरस्तू) believed a body (पिंड) moves only while a force (बल) keeps pushing it.',
      'Aristotle thought a thing moves only while a force keeps pushing it.'],
     ['ॲरिस्टॉटलच्या मते, एखादा पदार्थ तोपर्यंतच हलत राहतो जोपर्यंत एखादे बल त्याला ढकलत राहते.',
      'ॲरिस्टॉटलच्या (Aristotle) मते, एखादा पदार्थ (body) तोपर्यंतच हलत राहतो जोपर्यंत एखादे बल (force) त्याला ढकलत (push) राहते.',
      'Aristotle च्या मते, एखादी body तोपर्यंतच move करते जोपर्यंत force तिला push करत राहतो.',
      'Aristotle (ॲरिस्टॉटल) believed a body (पदार्थ) moves only while a force (बल) keeps pushing it.',
      'Aristotle thought a thing moves only while a force keeps pushing it.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p3s2', ['friction'], 'In daily life, a rolling ball slows down and stops because friction acts on it.',
     ['रोज़मर्रा के जीवन में, लुढ़कती गेंद धीमी होकर रुक जाती है क्योंकि उस पर घर्षण लगता है।',
      'रोज़मर्रा के जीवन में, लुढ़कती (rolling) गेंद धीमी होकर रुक जाती है क्योंकि उस पर घर्षण (friction) लगता है।',
      'Daily life में rolling ball slow होकर रुक जाती है क्योंकि उस पर friction लगता है।',
      'In daily life, a rolling (लुढ़कती) ball slows down and stops because friction (घर्षण) acts on it.',
      'A rolling ball stops because of friction.'],
     ['रोजच्या जीवनात, घरंगळणारा चेंडू हळू होऊन थांबतो कारण त्यावर घर्षण लागते.',
      'रोजच्या जीवनात, घरंगळणारा (rolling) चेंडू हळू होऊन थांबतो कारण त्यावर घर्षण (friction) लागते.',
      'Daily life मध्ये rolling ball slow होऊन थांबतो कारण त्यावर friction लागते.',
      'In daily life, a rolling (घरंगळणारा) ball slows down and stops because friction (घर्षण) acts on it.',
      'A rolling ball stops because of friction.'],
     {'friction': 'घर्षण'}, {'friction': 'घर्षण'})
sent('l1p3s3', ['friction', 'force'], 'If there were no friction, a moving ball would keep moving without any force.',
     ['अगर घर्षण न होता, तो चलती गेंद बिना किसी बल के चलती ही रहती।',
      'अगर घर्षण (friction) न होता, तो चलती गेंद बिना किसी बल (force) के चलती ही रहती।',
      'अगर friction न होता, तो moving ball बिना किसी force के move करती ही रहती।',
      'If there were no friction (घर्षण), a moving ball would keep moving without any force (बल).',
      'With no friction, a moving ball would keep moving without any force.'],
     ['घर्षण नसते, तर हलणारा चेंडू कोणत्याही बलाशिवाय हलतच राहिला असता.',
      'घर्षण (friction) नसते, तर हलणारा चेंडू कोणत्याही बलाशिवाय (force) हलतच राहिला असता.',
      'Friction नसते, तर moving ball कोणत्याही force शिवाय move करतच राहिला असता.',
      'If there were no friction (घर्षण), a moving ball would keep moving without any force (बल).',
      'With no friction, a moving ball would keep moving without any force.'],
     {'friction': 'घर्षण', 'force': 'बल'}, {'friction': 'घर्षण', 'force': 'बल'})

# P4 — balanced and unbalanced forces
sent('l1p4s1', ['force'], 'Often more than one force acts on an object at the same time.',
     ['अक्सर किसी वस्तु पर एक ही समय में एक से ज़्यादा बल लगते हैं।',
      'अक्सर किसी वस्तु (object) पर एक ही समय में एक से ज़्यादा बल (force) लगते हैं।',
      'अक्सर किसी object पर एक ही time पर एक से ज़्यादा force लगते हैं।',
      'Often more than one force (बल) acts on an object (वस्तु) at the same time.',
      'Many times, more than one force acts on a thing at once.'],
     ['बऱ्याचदा एखाद्या वस्तूवर एकाच वेळी एकापेक्षा जास्त बले लागतात.',
      'बऱ्याचदा एखाद्या वस्तूवर (object) एकाच वेळी एकापेक्षा जास्त बल (force) लागतात.',
      'बऱ्याचदा एखाद्या object वर एकाच time ला एकापेक्षा जास्त force लागतात.',
      'Often more than one force (बल) acts on an object (वस्तू) at the same time.',
      'Many times, more than one force acts on a thing at once.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p4s2', ['force'], 'In a tug of war, if both teams pull with equal force, the rope does not move: the forces are balanced.',
     ['रस्साकशी में, अगर दोनों टीमें बराबर बल से खींचें, तो रस्सी नहीं हिलती: बल संतुलित हैं।',
      'रस्साकशी (tug of war) में, अगर दोनों टीमें बराबर (equal) बल (force) से खींचें, तो रस्सी नहीं हिलती: बल संतुलित (balanced) हैं।',
      'Tug of war में, अगर दोनों teams equal force से pull करें, तो rope नहीं हिलती: forces balanced हैं।',
      'In a tug of war (रस्साकशी), if both teams pull with equal force (बल), the rope does not move: the forces are balanced (संतुलित).',
      'In a tug of war, if both teams pull with the same force, the rope stays still. The forces are balanced.'],
     ['रस्सीखेचमध्ये, दोन्ही संघांनी समान बलाने ओढले, तर दोर हलत नाही: बले संतुलित आहेत.',
      'रस्सीखेचमध्ये (tug of war), दोन्ही संघांनी समान (equal) बलाने (force) ओढले, तर दोर हलत नाही: बले संतुलित (balanced) आहेत.',
      'Tug of war मध्ये, दोन्ही teams नी equal force ने pull केले, तर rope हलत नाही: forces balanced आहेत.',
      'In a tug of war (रस्सीखेच), if both teams pull with equal force (बल), the rope does not move: the forces are balanced (संतुलित).',
      'In a tug of war, if both teams pull with the same force, the rope stays still. The forces are balanced.'],
     {'force': 'बल'}, {'force': 'बल'})
sent('l1p4s3', ['net_force'], 'If one team pulls harder, there is a net force, and the rope moves towards that team.',
     ['अगर एक टीम ज़्यादा ज़ोर से खींचे, तो नेट बल बनता है और रस्सी उस टीम की ओर चलती है।',
      'अगर एक टीम ज़्यादा ज़ोर से (harder) खींचे, तो नेट बल (net force) बनता है और रस्सी उस टीम की ओर (towards) चलती है।',
      'अगर एक team ज़्यादा ज़ोर से pull करे, तो net force बनता है और rope उस team की ओर move करती है।',
      'If one team pulls harder (ज़्यादा ज़ोर से), there is a net force (नेट बल), and the rope moves towards (की ओर) that team.',
      'If one team pulls harder, there is a net force, and the rope moves to that team.'],
     ['एका संघाने जास्त जोरात ओढले, तर परिणामी बल तयार होते आणि दोर त्या संघाकडे सरकतो.',
      'एका संघाने जास्त जोरात (harder) ओढले, तर परिणामी बल (net force) तयार होते आणि दोर त्या संघाकडे (towards) सरकतो.',
      'एका team ने जास्त जोरात pull केले, तर net force तयार होते आणि rope त्या team कडे move होतो.',
      'If one team pulls harder (जास्त जोरात), there is a net force (परिणामी बल), and the rope moves towards (कडे) that team.',
      'If one team pulls harder, there is a net force, and the rope moves to that team.'],
     {'net_force': 'नेट बल'}, {'net_force': 'परिणामी बल'})

# ===== Lesson 2: Inertia and Newton's first law =====
# P1 — Galileo's slopes
sent('l2p1s1', [], 'Galileo rolled balls on smooth slopes and watched how their speed changed.',
     ['गैलीलियो ने चिकनी ढलानों पर गेंदें लुढ़काईं और देखा कि उनकी चाल कैसे बदलती है।',
      'गैलीलियो (Galileo) ने चिकनी ढलानों (smooth slopes) पर गेंदें लुढ़काईं और देखा कि उनकी चाल (speed) कैसे बदलती है।',
      'Galileo ने smooth slopes पर balls roll कीं और देखा कि उनकी speed कैसे बदलती है।',
      'Galileo (गैलीलियो) rolled balls on smooth slopes (चिकनी ढलान) and watched their speed (चाल) change.',
      'Galileo rolled balls on smooth slopes and watched their speed.'],
     ['गॅलिलिओने गुळगुळीत उतारांवर चेंडू घरंगळवले आणि त्यांची चाल कशी बदलते ते पाहिले.',
      'गॅलिलिओने (Galileo) गुळगुळीत उतारांवर (smooth slopes) चेंडू घरंगळवले आणि त्यांची चाल (speed) कशी बदलते ते पाहिले.',
      'Galileo ने smooth slopes वर balls roll केले आणि त्यांची speed कशी बदलते ते पाहिले.',
      'Galileo (गॅलिलिओ) rolled balls on smooth slopes (गुळगुळीत उतार) and watched their speed (चाल) change.',
      'Galileo rolled balls on smooth slopes and watched their speed.'],
     {}, {})
sent('l2p1s2', [], 'A ball rolling down a slope speeds up, and a ball rolling up a slope slows down.',
     ['ढलान से नीचे लुढ़कती गेंद तेज़ होती जाती है, और ढलान पर ऊपर जाती गेंद धीमी होती जाती है।',
      'ढलान से नीचे (down a slope) लुढ़कती गेंद तेज़ (speeds up) होती जाती है, और ऊपर (up) जाती गेंद धीमी (slows down) होती जाती है।',
      'Slope से down roll होती ball speed up करती है, और up जाती ball slow down होती है।',
      'A ball rolling down a slope speeds up (तेज़ होती है); a ball rolling up slows down (धीमी होती है).',
      'Down a slope a ball gets faster. Up a slope it gets slower.'],
     ['उतारावरून खाली घरंगळणारा चेंडू वेगवान होतो, आणि चढावर वर जाणारा चेंडू हळू होतो.',
      'उतारावरून खाली (down a slope) घरंगळणारा चेंडू वेगवान (speeds up) होतो, आणि चढावर वर (up) जाणारा चेंडू हळू (slows down) होतो.',
      'Slope वरून down roll होणारा ball speed up करतो, आणि up जाणारा ball slow down होतो.',
      'A ball rolling down a slope speeds up (वेगवान होतो); a ball rolling up slows down (हळू होतो).',
      'Down a slope a ball gets faster. Up a slope it gets slower.'],
     {}, {})
sent('l2p1s3', ['friction'], 'On a smooth flat surface the ball kept rolling for a long distance, because friction was very small.',
     ['चिकनी समतल सतह पर गेंद बहुत दूर तक लुढ़कती रही, क्योंकि घर्षण बहुत कम था।',
      'चिकनी समतल सतह (smooth flat surface) पर गेंद बहुत दूर तक लुढ़कती रही, क्योंकि घर्षण (friction) बहुत कम था।',
      'Smooth flat surface पर ball बहुत दूर तक roll करती रही, क्योंकि friction बहुत कम था।',
      'On a smooth flat surface (चिकनी समतल सतह) the ball rolled far, because friction (घर्षण) was very small.',
      'On a smooth flat floor the ball rolled far, because there was little friction.'],
     ['गुळगुळीत सपाट पृष्ठभागावर चेंडू खूप दूरपर्यंत घरंगळत राहिला, कारण घर्षण खूप कमी होते.',
      'गुळगुळीत सपाट पृष्ठभागावर (smooth flat surface) चेंडू खूप दूरपर्यंत घरंगळत राहिला, कारण घर्षण (friction) खूप कमी होते.',
      'Smooth flat surface वर ball खूप दूरपर्यंत roll करत राहिला, कारण friction खूप कमी होते.',
      'On a smooth flat surface (गुळगुळीत सपाट पृष्ठभाग) the ball rolled far, because friction (घर्षण) was very small.',
      'On a smooth flat floor the ball rolled far, because there was little friction.'],
     {'friction': 'घर्षण'}, {'friction': 'घर्षण'})

# P2 — inertia
sent('l2p2s1', [], 'Every object tends to stay at rest, or to keep moving in a straight line at the same speed.',
     ['हर वस्तु विराम में रहना चाहती है, या एक ही चाल से सीधी रेखा में चलते रहना चाहती है।',
      'हर वस्तु विराम (rest) में रहना चाहती है, या एक ही चाल (same speed) से सीधी रेखा (straight line) में चलते रहना चाहती है।',
      'हर object rest में रहना चाहता है, या same speed से straight line में move करते रहना चाहता है।',
      'Every object tends to stay at rest (विराम) or keep moving in a straight line (सीधी रेखा) at the same speed (चाल).',
      'Things like to stay still, or keep moving straight at the same speed.'],
     ['प्रत्येक वस्तू विराम अवस्थेत राहण्याचा, किंवा त्याच चालीने सरळ रेषेत हलत राहण्याचा प्रयत्न करते.',
      'प्रत्येक वस्तू विराम (rest) अवस्थेत राहण्याचा, किंवा त्याच चालीने (same speed) सरळ रेषेत (straight line) हलत राहण्याचा प्रयत्न करते.',
      'प्रत्येक object rest मध्ये राहण्याचा, किंवा same speed ने straight line मध्ये move करत राहण्याचा प्रयत्न करतो.',
      'Every object tends to stay at rest (विराम) or keep moving in a straight line (सरळ रेषा) at the same speed (चाल).',
      'Things like to stay still, or keep moving straight at the same speed.'],
     {}, {})
sent('l2p2s2', ['inertia'], 'This property of an object is called inertia.',
     ['वस्तु के इस गुण को जड़त्व कहते हैं।',
      'वस्तु के इस गुण (property) को जड़त्व (inertia) कहते हैं।',
      'Object की इस property को inertia कहते हैं।',
      'This property (गुण) of an object is called inertia (जड़त्व).',
      'This is called inertia.'],
     ['वस्तूच्या या गुणधर्माला जडत्व म्हणतात.',
      'वस्तूच्या या गुणधर्माला (property) जडत्व (inertia) म्हणतात.',
      'Object च्या या property ला inertia म्हणतात.',
      'This property (गुणधर्म) of an object is called inertia (जडत्व).',
      'This is called inertia.'],
     {'inertia': 'जड़त्व'}, {'inertia': 'जडत्व'})
sent('l2p2s3', ['inertia', 'mass'], 'An object with more mass has more inertia, so it is harder to start or stop.',
     ['जिस वस्तु का द्रव्यमान अधिक होता है, उसका जड़त्व भी अधिक होता है, इसलिए उसे चलाना या रोकना कठिन होता है।',
      'जिस वस्तु का द्रव्यमान (mass) अधिक होता है, उसका जड़त्व (inertia) भी अधिक होता है, इसलिए उसे चलाना (start) या रोकना (stop) कठिन होता है।',
      'जिस object का mass ज़्यादा, उसकी inertia भी ज़्यादा, इसलिए उसे start या stop करना मुश्किल होता है।',
      'An object with more mass (द्रव्यमान) has more inertia (जड़त्व), so it is harder to start or stop (रोकना).',
      'Things with more mass have more inertia. They are harder to start or stop.'],
     ['ज्या वस्तूचे वस्तुमान जास्त, तिचे जडत्वही जास्त, म्हणून तिला हलवणे किंवा थांबवणे कठीण असते.',
      'ज्या वस्तूचे वस्तुमान (mass) जास्त, तिचे जडत्वही (inertia) जास्त, म्हणून तिला हलवणे (start) किंवा थांबवणे (stop) कठीण असते.',
      'ज्या object चे mass जास्त, तिची inertia पण जास्त, म्हणून तिला start किंवा stop करणे कठीण असते.',
      'An object with more mass (वस्तुमान) has more inertia (जडत्व), so it is harder to start or stop (थांबवणे).',
      'Things with more mass have more inertia. They are harder to start or stop.'],
     {'inertia': 'जड़त्व', 'mass': 'द्रव्यमान'}, {'inertia': 'जडत्व', 'mass': 'वस्तुमान'})

# P3 — Newton's first law
sent('l2p3s1', ['net_force'],
     "Newton's first law states that a body stays at rest or in uniform motion unless a net force from outside acts on it.",
     ['न्यूटन का प्रथम नियम कहता है कि कोई पिंड विराम में या एकसमान गति में तब तक रहता है जब तक उस पर बाहर से कोई नेट बल न लगे।',
      'न्यूटन का प्रथम नियम (first law) कहता है कि कोई पिंड विराम (rest) में या एकसमान गति (uniform motion) में तब तक रहता है जब तक उस पर बाहर से कोई नेट बल (net force) न लगे।',
      'Newton का first law कहता है कि body rest में या uniform motion में तब तक रहती है जब तक बाहर से net force न लगे।',
      "Newton's first law (प्रथम नियम): a body stays at rest (विराम) or in uniform motion (एकसमान गति) unless a net force (नेट बल) from outside acts on it.",
      'A thing stays still or keeps moving the same way until a net force from outside acts on it.'],
     ['न्यूटनचा पहिला नियम सांगतो की एखादा पदार्थ विराम अवस्थेत किंवा एकसमान गतीत तोपर्यंत राहतो जोपर्यंत त्यावर बाहेरून परिणामी बल लागत नाही.',
      'न्यूटनचा पहिला नियम (first law) सांगतो की एखादा पदार्थ विराम (rest) अवस्थेत किंवा एकसमान गतीत (uniform motion) तोपर्यंत राहतो जोपर्यंत त्यावर बाहेरून परिणामी बल (net force) लागत नाही.',
      'Newton चा first law सांगतो की body rest मध्ये किंवा uniform motion मध्ये तोपर्यंत राहते जोपर्यंत बाहेरून net force लागत नाही.',
      "Newton's first law (पहिला नियम): a body stays at rest (विराम) or in uniform motion (एकसमान गती) unless a net force (परिणामी बल) from outside acts on it.",
      'A thing stays still or keeps moving the same way until a net force from outside acts on it.'],
     {'net_force': 'नेट बल'}, {'net_force': 'परिणामी बल'})
sent('l2p3s2', ['inertia'], 'When a bus stops suddenly, passengers fall forward because of inertia: their bodies tend to keep moving.',
     ['जब बस अचानक रुकती है, तो यात्री आगे की ओर गिरते हैं क्योंकि उनका शरीर चलते रहना चाहता है — यही जड़त्व है।',
      'जब बस अचानक (suddenly) रुकती है, तो यात्री (passengers) आगे की ओर (forward) गिरते हैं क्योंकि उनका शरीर चलते रहना चाहता है — यही जड़त्व (inertia) है।',
      'जब bus suddenly रुकती है, तो passengers forward गिरते हैं क्योंकि उनकी body move करते रहना चाहती है — यही inertia है।',
      'When a bus stops suddenly (अचानक), passengers (यात्री) fall forward (आगे) because of inertia (जड़त्व): their bodies tend to keep moving.',
      'When a bus stops fast, people fall forward because of inertia.'],
     ['बस अचानक थांबली की प्रवासी पुढे झुकतात, कारण त्यांचे शरीर हलत राहण्याचा प्रयत्न करते — हेच जडत्व.',
      'बस अचानक (suddenly) थांबली की प्रवासी (passengers) पुढे (forward) झुकतात, कारण त्यांचे शरीर हलत राहण्याचा प्रयत्न करते — हेच जडत्व (inertia).',
      'Bus suddenly थांबली की passengers forward झुकतात, कारण त्यांची body move करत राहण्याचा प्रयत्न करते — हीच inertia.',
      'When a bus stops suddenly (अचानक), passengers (प्रवासी) fall forward (पुढे) because of inertia (जडत्व): their bodies tend to keep moving.',
      'When a bus stops fast, people fall forward because of inertia.'],
     {'inertia': 'जड़त्व'}, {'inertia': 'जडत्व'})
sent('l2p3s3', ['net_force'], 'To change the state of rest or motion of a body, a net force must act on it.',
     ['किसी पिंड की विराम या गति की अवस्था बदलने के लिए उस पर नेट बल लगना ज़रूरी है।',
      'किसी पिंड की विराम (rest) या गति (motion) की अवस्था (state) बदलने के लिए उस पर नेट बल (net force) लगना ज़रूरी है।',
      'किसी body की rest या motion की state बदलने के लिए उस पर net force लगना ज़रूरी है।',
      'To change the state (अवस्था) of rest or motion of a body, a net force (नेट बल) must act on it.',
      'To start, stop or turn a thing, a net force must act on it.'],
     ['एखाद्या पदार्थाची विराम किंवा गतीची अवस्था बदलण्यासाठी त्यावर परिणामी बल लागणे आवश्यक आहे.',
      'एखाद्या पदार्थाची विराम (rest) किंवा गतीची (motion) अवस्था (state) बदलण्यासाठी त्यावर परिणामी बल (net force) लागणे आवश्यक आहे.',
      'एखाद्या body ची rest किंवा motion ची state बदलण्यासाठी त्यावर net force लागणे आवश्यक आहे.',
      'To change the state (अवस्था) of rest or motion of a body, a net force (परिणामी बल) must act on it.',
      'To start, stop or turn a thing, a net force must act on it.'],
     {'net_force': 'नेट बल'}, {'net_force': 'परिणामी बल'})

# ---------- questions per paragraph: (pid, subject{hi,mr}, english) ----------
# subject question follows the team's mixed-language style (English term inside the mother tongue)
Q = {
    'l1p1': (
        {'hi': ('Bat से ball को hit करने पर क्या बदल सकता है?', ['केवल ball का colour', 'Ball की speed और direction', 'Ball का mass']),
         'mr': ('Bat ने ball hit केल्यावर काय बदलू शकते?', ['फक्त ball चा colour', 'Ball ची speed आणि direction', 'Ball चे mass']),
         'answer': 1, 'terms': ['force'],
         'exp': {'hi': 'Force किसी object की speed और direction बदल सकता है, colour या mass नहीं।',
                 'mr': 'Force एखाद्या object ची speed आणि direction बदलू शकते, colour किंवा mass नाही.'}},
        ('Which of these is NOT an effect of a force?', ['Starting a motion', 'Changing the direction of motion', 'Changing the colour of an object'], 2,
         ['force'], 'A force changes motion (start, stop, speed, direction). It does not change colour.')),
    'l1p2': (
        {'hi': ('इनमें से कौन-सा force बिना touch किए लगता है?', ['Gravity (गुरुत्व बल)', 'Box को push करना', 'Football को kick करना']),
         'mr': ('यापैकी कोणते force touch न करता लागते?', ['Gravity (गुरुत्वाकर्षण)', 'Box ला push करणे', 'Football ला kick करणे']),
         'answer': 0, 'terms': ['force'],
         'exp': {'hi': 'Gravity दूर से ही pull करता है; push और kick contact forces हैं।',
                 'mr': 'Gravity दुरूनच pull करते; push आणि kick ही contact forces आहेत.'}},
        ('A contact force acts only when two objects ___.', ['are far apart', 'touch each other', 'are moving fast'], 1,
         ['force'], 'Contact forces need the objects to touch.')),
    'l1p3': (
        {'hi': ('Rolling ball आख़िर में क्यों रुक जाती है?', ['Friction (घर्षण) के कारण', 'Ball थक जाती है', 'Ball का colour बदलने से']),
         'mr': ('Rolling ball शेवटी का थांबतो?', ['Friction (घर्षण) मुळे', 'Ball थकतो म्हणून', 'Ball चा colour बदलल्यामुळे']),
         'answer': 0, 'terms': ['friction'],
         'exp': {'hi': 'Friction motion का विरोध करता है, इसलिए ball slow होकर रुकती है।',
                 'mr': 'Friction motion ला विरोध करते, म्हणून ball slow होऊन थांबतो.'}},
        ('According to Aristotle, a body keeps moving only when ___.', ['a force keeps acting on it', 'it is very light', 'it has no mass'], 0,
         ['force'], 'Aristotle thought a force was always needed to keep a body moving.')),
    'l1p4': (
        {'hi': ('Tug of war (रस्साकशी) में दोनों teams बराबर force से pull करती हैं। Rope का क्या होगा?', ['Rope नहीं हिलेगी', 'Rope टूट जाएगी', 'Rope तेज़ी से एक side जाएगी']),
         'mr': ('Tug of war (रस्सीखेच) मध्ये दोन्ही teams समान force ने pull करतात. Rope चे काय होईल?', ['Rope हलणार नाही', 'Rope तुटेल', 'Rope वेगाने एका side ला जाईल']),
         'answer': 0, 'terms': ['force'],
         'exp': {'hi': 'बराबर और उलटे forces balanced होते हैं, net force zero है, इसलिए rope नहीं हिलती।',
                 'mr': 'समान आणि विरुद्ध forces balanced असतात, net force zero, म्हणून rope हलत नाही.'}},
        ('When one team pulls harder, the rope moves because there is a ___.', ['net force', 'balanced force', 'zero force'], 0,
         ['net_force'], 'Unequal pulls leave a net force, which moves the rope.')),
    'l2p1': (
        {'hi': ('Smooth, flat surface पर ball बहुत दूर तक क्यों roll करती रही?', ['Friction बहुत कम था', 'Ball बहुत heavy थी', 'Slope बहुत steep था']),
         'mr': ('Smooth, flat surface वर ball खूप दूर का roll होत राहिला?', ['Friction खूप कमी होते', 'Ball खूप heavy होता', 'Slope खूप steep होता']),
         'answer': 0, 'terms': ['friction'],
         'exp': {'hi': 'कम friction का मतलब motion का कम विरोध, इसलिए ball दूर तक गई।',
                 'mr': 'कमी friction म्हणजे motion ला कमी विरोध, म्हणून ball दूर गेला.'}},
        ('A ball rolling down a slope ___.', ['slows down', 'speeds up', 'stops at once'], 1,
         ['friction'], 'Going down a slope, the ball gets faster.')),
    'l2p2': (
        {'hi': ('एक ही speed से चल रहे इनमें से किसे रोकना सबसे कठिन है?', ['Bicycle', 'Truck', 'Football']),
         'mr': ('एकाच speed ने चालणाऱ्या यापैकी कोणाला थांबवणे सर्वात कठीण?', ['Bicycle', 'Truck', 'Football']),
         'answer': 1, 'terms': ['inertia', 'mass'],
         'exp': {'hi': 'Truck का mass सबसे ज़्यादा है, इसलिए उसकी inertia भी सबसे ज़्यादा है।',
                 'mr': 'Truck चे mass सर्वात जास्त, म्हणून त्याची inertia पण सर्वात जास्त.'}},
        ('The tendency of an object to stay at rest or keep moving is called ___.', ['friction', 'inertia', 'gravity'], 1,
         ['inertia'], 'This tendency is inertia.')),
    'l2p3': (
        {'hi': ('Bus अचानक रुकने पर passengers आगे की ओर क्यों गिरते हैं?', ['Inertia (जड़त्व) के कारण', 'Friction बढ़ने के कारण', 'Bus light होने के कारण']),
         'mr': ('Bus अचानक थांबल्यावर passengers पुढे का झुकतात?', ['Inertia (जडत्व) मुळे', 'Friction वाढल्यामुळे', 'Bus light असल्यामुळे']),
         'answer': 0, 'terms': ['inertia'],
         'exp': {'hi': 'Body motion में रहना चाहती है (inertia of motion), इसलिए आगे की ओर गिरती है।',
                 'mr': 'Body motion मध्ये राहण्याचा प्रयत्न करते (inertia of motion), म्हणून पुढे झुकते.'}},
        ("By Newton's first law, a body changes its state of motion only when ___ acts on it.", ['a net external force', 'its own weight', 'no force'], 0,
         ['net_force'], 'Only a net external force can change the state of rest or motion.')),
}

TITLES = {
    'l1': {'en': 'Force', 'hi': 'बल', 'mr': 'बल', 'as': 'বল'},
    'l2': {'en': "Inertia and Newton's first law", 'hi': 'जड़त्व और न्यूटन का प्रथम नियम',
           'mr': 'जडत्व आणि न्यूटनचा पहिला नियम', 'as': 'জড়তা আৰু নিউটনৰ প্ৰথম সূত্ৰ'},
}


def build(lang):
    lessons = []
    for lid in ['l1', 'l2']:
        paras = []
        for pn in sorted({int(x['id'][3]) for x in S if x['id'].startswith(lid + 'p')}):
            pid = f'{lid}p{pn}'
            sents = []
            for s in [x for x in S if x['id'].startswith(pid + 's')]:
                lv = {str(i + 1): t for i, t in enumerate(s[lang])}
                lv['6'] = s['l6']
                sents.append({'id': s['id'], 'terms': s['terms'], 'levels': lv,
                              'glosses': s['g_' + lang], 'audio': {}})
            subj, eng = Q[pid]
            text, opts = subj[lang]
            qs = [
                {'id': f'{pid}q1', 'type': 'subject', 'lang': lang, 'text': text, 'options': opts,
                 'answer_index': subj['answer'], 'terms': subj['terms'], 'explanation': subj['exp'][lang]},
                {'id': f'{pid}q2', 'type': 'english', 'lang': 'en', 'text': eng[0], 'options': eng[1],
                 'answer_index': eng[2], 'terms': eng[3], 'explanation': eng[4]},
            ]
            paras.append({'id': pid, 'sentences': sents, 'questions': qs})
        lessons.append({'id': lid, 'title': TITLES[lid], 'paragraphs': paras})
    return lessons


def splice(path, lang):
    ch = json.loads(path.read_text(encoding='utf-8'))
    new = {l['id']: l for l in build(lang)}
    ch['lessons'] = [new.get(l['id'], l) for l in ch['lessons']]
    path.write_text(json.dumps(ch, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    n = sum(len(p['sentences']) for l in ch['lessons'] if l['id'] in new for p in l['paragraphs'])
    print(f'{path.relative_to(ROOT)}: lessons l1+l2 now {n} sentences')


if __name__ == '__main__':
    splice(ROOT / 'content/chapter_hi.json', 'hi')
    splice(ROOT / 'content/chapter_mr.json', 'mr')
    splice(ROOT / 'src/api/fixtures/chapter_hi.json', 'hi')
