import type { Lang, LocalizedText } from '../api/types'

export const LANGUAGES: Record<Lang, { native: string; english: string; speech: string }> = {
  hi: { native: 'हिन्दी', english: 'Hindi', speech: 'hi-IN' },
  mr: { native: 'मराठी', english: 'Marathi', speech: 'mr-IN' },
  as: { native: 'অসমীয়া', english: 'Assamese', speech: 'as-IN' },
}

/** Read a LocalizedText in the student's language, falling back to English. */
export function localized(text: LocalizedText, lang: Lang): string {
  return text[lang] || text.en
}

/** Small UI strings in each language. Add keys here, never hard-code UI text in screens. */
const STRINGS = {
  continue: { hi: 'आगे बढ़ें', mr: 'पुढे चला', as: 'আগবাঢ়ক', en: 'Continue' },
  finish: { hi: 'पूरा करें', mr: 'पूर्ण करा', as: 'সম্পূৰ্ণ কৰক', en: 'Finish' },
  start: { hi: 'शुरू करें', mr: 'सुरू करा', as: 'আৰম্ভ কৰক', en: 'Start' },
  explain: { hi: 'समझाइए', mr: 'समजावून सांगा', as: 'বুজাই দিয়ক', en: 'Explain' },
  gotIt: { hi: 'समझ गया', mr: 'समजले', as: 'বুজি পালোঁ', en: 'Got it' },
  readerHint: {
    hi: 'वाक्य पर टैप करें = आसान · दबाकर रखें = सुनें',
    mr: 'वाक्यावर टॅप करा = सोपे · दाबून ठेवा = ऐका',
    as: 'বাক্যত টেপ কৰক = সহজ · হেঁচি ধৰক = শুনক',
    en: 'Tap a sentence = easier · Hold = listen',
  },
  scanHint: {
    hi: '− / + = पूरा पेज आसान या ज़्यादा English · वाक्य पर टैप = आसान · दबाकर रखें = सुनें',
    mr: '− / + = पूर्ण पान सोपे किंवा जास्त English · वाक्यावर टॅप = सोपे · दाबून ठेवा = ऐका',
    as: '− / + = গোটেই পৃষ্ঠা সহজ বা বেছি English · বাক্যত টেপ = সহজ · হেঁচি ধৰক = শুনক',
    en: '− / + = whole page easier or more English · Tap a sentence = easier · Hold = listen',
  },
  easier: { hi: 'आसान', mr: 'सोपे', as: 'সহজ', en: 'Easier' },
  moreEnglish: { hi: 'ज़्यादा English', mr: 'जास्त English', as: 'বেছি English', en: 'More English' },
  retry: { hi: 'फिर से कोशिश करें', mr: 'पुन्हा प्रयत्न करा', as: 'আকৌ চেষ্টা কৰক', en: 'Try again' },
  offline: { hi: 'आप ऑफ़लाइन हैं', mr: 'तुम्ही ऑफलाइन आहात', as: 'আপুনি অফলাইন', en: 'You are offline' },
  check: { hi: 'जाँचें', mr: 'तपासा', as: 'পৰীক্ষা কৰক', en: 'Check' },
  correctTitle: { hi: 'बहुत बढ़िया!', mr: 'छान!', as: 'বৰ ভাল!', en: 'Great job!' },
  wrongTitle: { hi: 'कोई बात नहीं', mr: 'हरकत नाही', as: 'একো নাই', en: 'Not quite' },
  correctAnswer: { hi: 'सही उत्तर', mr: 'बरोबर उत्तर', as: 'শুদ্ধ উত্তৰ', en: 'Correct answer' },
  subjectQuestion: { hi: 'विषय प्रश्न', mr: 'विषय प्रश्न', as: 'বিষয় প্ৰশ্ন', en: 'Subject question' },
  englishQuestion: { hi: 'English प्रश्न', mr: 'English प्रश्न', as: 'English প্ৰশ্ন', en: 'English question' },
  chooseAnswer: { hi: 'सही उत्तर चुनें', mr: 'बरोबर उत्तर निवडा', as: 'শুদ্ধ উত্তৰ বাছক', en: 'Choose the right answer' },
  writeTitle: { hi: 'उत्तर लिखें', mr: 'उत्तर लिहा', as: 'উত্তৰ লিখক', en: 'Write an answer' },
  writePlaceholder: { hi: 'हिंदी, English या दोनों मिलाकर लिखें…', mr: 'मराठी, English किंवा दोन्ही मिसळून लिहा…', as: 'অসমীয়া, English বা দুয়োটা মিহলাই লিখক…', en: 'Write in any language or a mix…' },
  checkAnswer: { hi: 'मेरा उत्तर जाँचें', mr: 'माझे उत्तर तपासा', as: 'মোৰ উত্তৰ পৰীক্ষা কৰক', en: 'Check my answer' },
  tryAgain: { hi: 'फिर से लिखें', mr: 'पुन्हा लिहा', as: 'আকৌ লিখক', en: 'Write again' },
  pickQuestion: { hi: 'एक प्रश्न चुनें', mr: 'एक प्रश्न निवडा', as: 'এটা প্ৰশ্ন বাছক', en: 'Pick a question' },
  needsInternet: { hi: 'इसके लिए इंटरनेट चाहिए', mr: 'यासाठी इंटरनेट हवे', as: 'ইয়াৰ বাবে ইণ্টাৰনেট লাগিব', en: 'This needs internet' },
  scanTitle: { hi: 'पेज स्कैन करें', mr: 'पान स्कॅन करा', as: 'পৃষ্ঠা স্কেন কৰক', en: 'Scan a page' },
  openCamera: { hi: 'कैमरा खोलें', mr: 'कॅमेरा उघडा', as: 'কেমেৰা খোলক', en: 'Open camera' },
  useThisPart: { hi: 'यह हिस्सा पढ़ें', mr: 'हा भाग वाचा', as: 'এই অংশ পঢ়ক', en: 'Read this part' },
  scanWait: {
    hi: 'इसमें एक मिनट तक लग सकता है। यह पेज खुला रखें।',
    mr: 'याला एक मिनिटापर्यंत वेळ लागू शकतो. हे पान उघडे ठेवा.',
    as: 'ইয়াত এক মিনিটলৈ সময় লাগিব পাৰে। এই পৃষ্ঠাটো খুলি ৰাখক।',
    en: 'This can take up to a minute. Keep this page open.',
  },
  reading: { hi: 'आपका पेज पढ़ रहे हैं…', mr: 'तुमचे पान वाचत आहोत…', as: 'আপোনাৰ পৃষ্ঠা পঢ়ি আছোঁ…', en: 'Reading your page…' },
  scanFailed: { hi: 'पेज नहीं पढ़ पाए। साफ़ photo लें, text पूरे frame में हो।', mr: 'पान वाचता आले नाही. स्पष्ट photo घ्या, text पूर्ण frame मध्ये असू द्या.', as: 'পৃষ্ঠা পঢ়িব পৰা নগ\'ল। স্পষ্ট photo লওক, text গোটেই frame ত থাকক।', en: 'Could not read the page. Take a clear photo with the text filling the frame.' },
  scanSlow: { hi: 'बहुत समय लग गया। Internet जाँचें और फिर कोशिश करें।', mr: 'खूप वेळ लागला. Internet तपासा आणि पुन्हा प्रयत्न करा.', as: 'বহুত সময় লাগিল। Internet চাওক আৰু আকৌ চেষ্টা কৰক।', en: 'This took too long. Check the internet and try again.' },
  scanServiceDown: { hi: 'अभी पेज पढ़ने वाली service जवाब नहीं दे रही। एक minute बाद फिर कोशिश करें।', mr: 'आत्ता पान वाचणारी service उत्तर देत नाही. एक minute नंतर पुन्हा प्रयत्न करा.', as: 'এতিয়া পৃষ্ঠা পঢ়া service এ উত্তৰ দিয়া নাই। এক minute পিছত আকৌ চেষ্টা কৰক।', en: 'The page reader is not answering right now. Try again in a minute.' },
  scanBusy: { hi: 'बहुत ज़्यादा requests। एक minute रुककर फिर कोशिश करें।', mr: 'खूप जास्त requests. एक minute थांबून पुन्हा प्रयत्न करा.', as: 'বহুত বেছি requests। এক minute ৰৈ আকৌ চেষ্টা কৰক।', en: 'Too many tries. Wait a minute and try again.' },
  scanBadPhoto: { hi: 'यह photo नहीं खुल पाई। दूसरी photo चुनें।', mr: 'हा photo उघडला नाही. दुसरा photo निवडा.', as: 'এই photo খুলিব পৰা নগ\'ল। আন photo বাছক।', en: 'This photo could not be opened. Choose another one.' },
  done: { hi: 'हो गया', mr: 'झाले', as: 'হ\'ল', en: 'Done' },
  navHome: { hi: 'होम', mr: 'होम', as: 'হোম', en: 'Home' },
  navWrite: { hi: 'लिखें', mr: 'लिहा', as: 'লিখক', en: 'Write' },
  navScan: { hi: 'स्कैन', mr: 'स्कॅन', as: 'স্কেন', en: 'Scan' },
  navProgress: { hi: 'प्रगति', mr: 'प्रगती', as: 'অগ্ৰগতি', en: 'Progress' },
  navProfile: { hi: 'प्रोफ़ाइल', mr: 'प्रोफाइल', as: 'প্ৰফাইল', en: 'Profile' },
  pitch: {
    hi: 'SETU हर वाक्य से मदद धीरे-धीरे हटाता है, जब तक आप उसे ख़ुद English में पढ़ और लिख न सकें।',
    mr: 'SETU प्रत्येक वाक्यातून मदत हळूहळू काढून घेते, जोपर्यंत तुम्ही ते स्वतः English मध्ये वाचू आणि लिहू शकत नाही.',
    as: 'SETU এটা এটা বাক্যৰ পৰা সহায় আঁতৰাই নিয়ে, যেতিয়ালৈকে আপুনি নিজে English ত পঢ়িব আৰু লিখিব নোৱাৰে।',
    en: 'SETU removes the help one sentence at a time, until you can read and write it in English yourself.',
  },
  tagline: { hi: 'भाषा की मदद, जो धीरे-धीरे हट जाती है', mr: 'भाषेची मदत, जी हळूहळू कमी होत जाते', as: 'ভাষাৰ সহায়, যি লাহে লাহে আঁতৰি যায়', en: 'The language help that fades away' },
  englishGapTitle: { hi: 'आपको physics आती है 👍', mr: 'तुम्हाला physics येते 👍', as: 'আপুনি physics জানে 👍', en: 'You know the physics 👍' },
  englishGapBody: {
    hi: 'यह English की दिक्कत थी, physics की नहीं। इन शब्दों वाले वाक्य अब थोड़े आसान दिखेंगे।',
    mr: 'ही English ची अडचण होती, physics ची नाही. या शब्दांची वाक्ये आता थोडी सोपी दिसतील.',
    as: 'এইটো English ৰ অসুবিধা, physics ৰ নহয়। এই শব্দবোৰৰ বাক্য এতিয়া অলপ সহজ হ’ব।',
    en: 'This was an English problem, not a physics one. Sentences with these words will now be a bit easier.',
  },
  physicsGapBody: {
    hi: 'English ठीक है — physics दोहराइए। वाक्य पर 💡 समझाइए दबाएँ।',
    mr: 'English ठीक आहे — physics पुन्हा पहा. वाक्यावर 💡 समजावून सांगा दाबा.',
    as: 'English ঠিক আছে — physics পুনৰ চাওক। বাক্যত 💡 বুজাই দিয়ক টিপক।',
    en: 'Your English is fine — revise the physics. Tap 💡 Explain on a sentence.',
  },
} as const

export type StringKey = keyof typeof STRINGS

export function t(key: StringKey, lang: Lang | 'en'): string {
  return STRINGS[key][lang]
}
