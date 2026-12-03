#!/usr/bin/env python3
"""Episode 8 script, written from the Episode 8 plan (research/plan.pdf): a countdown of American-owned TV makers, 31 → 0.
Each chapter opens on its number (said by the narrator as the number card lands) and ends on the plan's question.
Output: audio/lines.json (for the AI33 narrator) and script.md (readable). Every fact is in FACTS.md.
Entry: id, chapter, text (spoken, numbers as words), subs (caption lines, digits). Quote cards (Q) are silent: sourced words on screen; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley (AI33 Pro / ElevenLabs), the series narrator
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open: Bloomington, 1 April 1998 → the living room → the promise ──
L('hook', 'h01', "On the first of April, nineteen ninety-eight, in Bloomington, Indiana, the last television came down the line at the old R.C.A. plant. It wasn't a joke. The work was going to Juárez, in Mexico.",
  "On 1 April 1998, in Bloomington, Indiana,", "the last television came down the line", "at the old RCA plant. It wasn't a joke.", "The work was going to Juárez, in Mexico.")
L('hook', 'h02', "This plant had built more than sixty-five million TVs. Maybe one of them was yours.",
  "This plant had built more than 65 million TVs.", "Maybe one of them was yours.")
L('hook', 'h03', "Picture it. A walnut cabinet in the corner of the living room. You turn the knob. You hear the hum, then the sound, and then, slowly, the picture.",
  "Picture it. A walnut cabinet in the corner of the living room.", "You turn the knob. You hear the hum,", "then the sound, and then, slowly, the picture.")
L('hook', 'h04', "Fifty years before that last set, thirty-one American companies made televisions.",
  "Fifty years before that last set,", "31 American companies made televisions.")
L('hook', 'h05', "This is the story of how that number reached zero, and of the towns that built the sets. Every photograph is real, every number has a source, and you'll read the words of the people on the line.",
  "This is the story of how that number reached zero,", "and of the towns that built the sets.", "Every photograph is real, every number has a source,", "and you'll read the words of the people on the line.")
L('hook', 'h06', "If your family ever gathered round a Zenith or an R.C.A., this one is for you.",
  "If your family ever gathered round a Zenith or an RCA,", "this one is for you.")
L('hook', 'h07', "This is Mill Town.", "This is Mill Town.")   # starts ~1.2 s into the title clip, as the logo appears. AUDIO: the chosen channel tag, title-sequence/audio/this_is_mill_town_tag.wav ("This, is Mill Town." speed 0.88, user picked take 4 on 3 Dec 2026) — reuse it every episode, never re-voice

# ── 31 · Chicago, 1918–1948 ──
L('c31a', 'a01', "Thirty-one. Chicago.", "31 · Chicago · 1918–1948")
L('c31a', 'a02', "It starts with two young men and a radio. Ralph Matthews and Karl Hassel were ham radio operators. In nineteen eighteen they set up a small workshop in Chicago, the Chicago Radio Laboratory.",
  "It starts with two young men and a radio.", "Ralph Matthews and Karl Hassel were ham radio operators.", "In 1918 they set up a small workshop in Chicago,", "the Chicago Radio Laboratory.")
L('c31a', 'a03', "Their station's call sign was nine Z N. So the radios they built got a name to match. Zenith.",
  "Their station's call sign was 9ZN.", "So the radios they built got a name to match. Zenith.")
L('c31a', 'a04', "A navy reserve officer, Lieutenant Commander Eugene McDonald, joined them and put the business on its feet. By nineteen twenty-three it was the Zenith Radio Corporation.",
  "A navy reserve officer, Lieutenant Commander Eugene McDonald,", "joined them and put the business on its feet.", "By 1923 it was the Zenith Radio Corporation.")
L('c31a', 'a05', "Zenith made radios for a quarter of a century. Then, in nineteen forty-eight, it went into television the quick way. It bought Rauland, a Chicago company that made picture tubes.",
  "Zenith made radios for a quarter of a century.", "Then, in 1948, it went into television the quick way.", "It bought Rauland, a Chicago company that made picture tubes.")
L('c31a', 'a06', "It had a lot of company. That year, thirty-one American companies were selling television sets. A hundred and three models between them.",
  "It had a lot of company.", "That year, 31 American companies were selling television sets.", "103 models between them.")
L('c31a', 'a07', "Thirty-one companies. A hundred and three models. Where would they build them all?",
  "31 companies. 103 models.", "Where would they build them all?")

# ── 31 · Bloomington, 1940–1954 ──
L('c31b', 'b01', "Still thirty-one. Bloomington, Indiana.", "31 · Bloomington, Indiana · 1940–1954")
L('c31b', 'b02', "In nineteen forty, the Radio Corporation of America, R.C.A., opened a plant in a quiet college town in southern Indiana. It was built to make radios.",
  "In 1940, the Radio Corporation of America, RCA,", "opened a plant in a quiet college town in southern Indiana.", "It was built to make radios.")
L('c31b', 'b03', "R.C.A. moved the work there from its old plant in Camden, New Jersey, where the radio lines looked like this. Then America went to war, and the Bloomington plant went to war too.",
  "RCA moved the work there from its old plant", "in Camden, New Jersey, where the radio lines looked like this.", "Then America went to war,", "and the Bloomington plant went to war too.")
L('c31b', 'b04', "After the war, R.C.A. turned it over to television. On the sixth of September, nineteen forty-nine, the first TV set came off the line. The town called it TV Day.",
  "After the war, RCA turned it over to television.", "On 6 September 1949, the first TV set came off the line.", "The town called it TV Day.")
L('c31b', 'b05', "Then, on the twenty-fifth of March, nineteen fifty-four, R.C.A. began making something new here. Colour sets. The C.T. one hundred, the first colour television made in numbers.",
  "Then, on 25 March 1954, RCA began making something new here.", "Colour sets. The CT-100,", "the first colour television made in numbers.")
L('c31b', 'b06', "A fifteen-inch screen, for about a thousand dollars. Who could afford colour?",
  "A 15-inch screen, for about $1,000.", "Who could afford colour?")

# ── 27 · Living rooms, 1956–1968 ──
L('c27', 'c01', "Twenty-seven. The living room.", "27 · The living room · 1956–1968")
L('c27', 'c02', "Not many people, at first. But the sets got cheaper, and the living room changed. By nineteen sixty there were twenty-seven American TV makers, and two of them were out in front. R.C.A. and Zenith, each with more than a fifth of the market.",
  "Not many people, at first. But the sets got cheaper,", "and the living room changed. By 1960 there were", "27 American TV makers, and two of them were out in front.", "RCA and Zenith, each with more than a fifth of the market.")
L('c27', 'c03', "The television was furniture. Walnut, mahogany, blond wood. A console on legs, sometimes with the radio and the record player built in.",
  "The television was furniture. Walnut, mahogany, blond wood.", "A console on legs, sometimes with", "the radio and the record player built in.")
L('c27', 'c04', "In nineteen fifty-six, Zenith brought out a remote control with no wire. The Space Command. Zenith didn't invent the remote. But this was the first wireless one that people bought in numbers.",
  "In 1956, Zenith brought out a remote control with no wire.", "The Space Command. Zenith didn't invent the remote.", "But this was the first wireless one", "that people bought in numbers.")
L('c27', 'c05', "And it worked by sound, not light. Press a button and a tiny hammer struck a metal rod, which rang a note too high for people to hear. The set heard it, and changed the channel.",
  "And it worked by sound, not light.", "Press a button and a tiny hammer struck a metal rod,", "which rang a note too high for people to hear.", "The set heard it, and changed the channel.")
L('c27', 'c06', "Zenith's slogan said it all. The quality goes in before the name goes on.",
  "Zenith's slogan said it all.", "\"The quality goes in before the name goes on.\"")
L('c27', 'c07', "When a set went dark, the repairman came to the house. Or you pulled the tubes out yourself, took them down to the drugstore, and tried them in the tube tester by the counter.",
  "When a set went dark, the repairman came to the house.", "Or you pulled the tubes out yourself,", "took them down to the drugstore,", "and tried them in the tube tester by the counter.")
L('c27', 'c08', "Back in Bloomington, the town called itself the Color Television Capital of the World. At its peak, the R.C.A. plant employed more than eight thousand people.",
  "Back in Bloomington, the town called itself", "the Color Television Capital of the World.", "At its peak, the RCA plant employed", "more than 8,000 people.")
Q('c27', 'q01', 6.6, kind='card', q=['I started at RCA', 'on November 15, 1965.'],
  who='Kenneth Wagner', role='RCA Bloomington assembly worker', src='Wired, July 1997')
L('c27', 'c09', "It wasn't always a happy place. In nineteen sixty-four, five thousand workers walked out. There were more strikes in sixty-six and sixty-seven. And in nineteen sixty-eight, more than two thousand people were laid off.",
  "It wasn't always a happy place.", "In 1964, 5,000 workers walked out.", "There were more strikes in '66 and '67.", "And in 1968, more than 2,000 people were laid off.")
L('c27', 'c10', "The golden age. How long could it last?", "The golden age. How long could it last?")

# ── 18 · Memphis and Springfield, 1966–1971 ──
L('c18', 'd01', "Eighteen. Memphis, and Springfield.", "18 · Memphis and Springfield · 1966–1971")
L('c18', 'd02', "By nineteen sixty-eight, the twenty-seven had become eighteen. Westinghouse, DuMont, Capehart and six more had given up on television.",
  "By 1968, the 27 had become 18.", "Westinghouse, DuMont, Capehart and six more", "had given up on television.")
L('c18', 'd03', "And there were two warnings, if anyone was listening.", "And there were two warnings, if anyone was listening.")
L('c18', 'd04', "The first came from Memphis. In nineteen sixty-six, R.C.A. moved colour production out of Indiana, to a brand-new plant in Tennessee.",
  "The first came from Memphis. In 1966, RCA moved colour production", "out of Indiana, to a brand-new plant in Tennessee.")
L('c18', 'd05', "In January nineteen seventy-one, the Memphis plant stopped making televisions. Five years. By then, R.C.A. was already bringing in sets from its own new factory in Taiwan.",
  "In January 1971, the Memphis plant stopped making televisions.", "Five years. By then, RCA was already bringing in sets", "from its own new factory in Taiwan.")
L('c18', 'd06', "The second warning looked like good news. In nineteen sixty-seven, Zenith bought a hundred and twenty-three acres on the edge of Springfield, Missouri.",
  "The second warning looked like good news.", "In 1967, Zenith bought 123 acres", "on the edge of Springfield, Missouri.")
L('c18', 'd07', "Here's that ground in March nineteen fifty-nine. Fields, beside the new highway. And here it is in September nineteen seventy.",
  "Here's that ground in March 1959.", "Fields, beside the new highway.", "And here it is in September 1970.")
L('c18', 'd08', "The Springfield plant made the cabinets for portable sets, and put together colour TVs. For Springfield, it looked like the future.",
  "The Springfield plant made the cabinets for portable sets,", "and put together colour TVs.", "For Springfield, it looked like the future.")
L('c18', 'd09', "Eighteen companies. Within six years, half of them would be gone. Where did they go?",
  "18 companies. Within six years, half of them would be gone.", "Where did they go?")

# ── 12 → 6 · the 1970s ──
L('c12', 'e01', "Twelve. The nineteen seventies.", "12 · The 1970s")
L('c12', 'e02', "By the early seventies, there were twelve. Emerson had quit in nineteen seventy, after heavy losses.",
  "By the early '70s, there were 12.", "Emerson had quit in 1970, after heavy losses.")
L('c12', 'e03', "And now the sets were coming across the Pacific. Japanese televisions, well made, at prices the American makers said nobody could honestly match.",
  "And now the sets were coming across the Pacific.", "Japanese televisions, well made, at prices", "the American makers said nobody could honestly match.")
L('c12', 'e04', "In nineteen seventy-four, Zenith went to court. It claimed Japan's TV makers had been working together for years, keeping prices high at home and selling cheap in America, to drive American companies out.",
  "In 1974, Zenith went to court.", "It claimed Japan's TV makers had been working together for years,", "keeping prices high at home and selling cheap in America,", "to drive American companies out.")
L('c12', 'e05', "That same year, the count fell to nine. Matsushita of Japan bought Motorola's television business, and its Quasar brand. Philips of the Netherlands bought Magnavox.",
  "That same year, the count fell to 9.", "Matsushita of Japan bought Motorola's television business,", "and its Quasar brand.", "Philips of the Netherlands bought Magnavox.")
L('c12', 'e06', "But it wasn't only the competition moving. In nineteen seventy-one, Zenith opened its first factories outside the United States, in Matamoros, Mexico, and in Taiwan. In nineteen seventy-eight it added another, in Reynosa, Mexico.",
  "But it wasn't only the competition moving.", "In 1971, Zenith opened its first factories outside the US,", "in Matamoros, Mexico, and in Taiwan.", "In 1978 it added another, in Reynosa, Mexico.")
L('c12', 'e07', "That same year, Admiral gave up on television. Six left.",
  "That same year, Admiral gave up on television. 6 left.")
L('c12', 'e08', "Six American TV makers, and Zenith's case still working its way through the courts. Could a court stop it?",
  "6 American TV makers,", "and Zenith's case still working its way through the courts.", "Could a court stop it?")

# ── 5 → 1 · Washington, 1981–1987 ──
L('c5', 'f01', "Five. Washington.", "5 · Washington · 1981–1987")
L('c5', 'f02', "In nineteen eighty-one, Philips bought G.T.E. Sylvania's TV business. Five left.",
  "In 1981, Philips bought GTE Sylvania's TV business. 5 left.")
L('c5', 'f03', "Zenith's lawsuit had now gone on for twelve years. In the end, it reached the Supreme Court of the United States.",
  "Zenith's lawsuit had now gone on for twelve years.", "In the end, it reached the Supreme Court of the United States.")
L('c5', 'f04', "On the twenty-sixth of March, nineteen eighty-six, the Court decided, five votes to four. Against Zenith.",
  "On 26 March 1986, the Court decided, five votes to four.", "Against Zenith.")
L('c5', 'f05', "Twenty-one Japanese companies, and companies they controlled, had been accused. The Court said there wasn't enough evidence of a plot to send the case to a jury. And it gave a reason that must have stung in Chicago.",
  "21 Japanese companies, and companies they controlled,", "had been accused. The Court said there wasn't enough", "evidence of a plot to send the case to a jury.", "And it gave a reason that must have stung in Chicago.")
Q('c5', 'q02', 8.4, kind='paper', paper='U.S. REPORTS, 475 U.S. 574', date='26 March 1986', doc='opinion',
  q=['The alleged conspiracy\'s failure to achieve its ends', 'in the two decades of its asserted operation', 'is strong evidence that the conspiracy', 'does not in fact exist.'],
  who='Justice Lewis F. Powell Jr.', role='for the Court, Matsushita v. Zenith', src='U.S. Reports, 475 U.S. 574, page 592')
L('c5', 'f06', "In other words: if they had really been trying to drive Zenith out for twenty years, Zenith would be gone. Zenith was still here. So, the Court reasoned, there was no plot. Four justices disagreed. It didn't matter.",
  "In other words: if they had really been trying", "to drive Zenith out for twenty years, Zenith would be gone.", "Zenith was still here. So, the Court reasoned, there was no plot.", "Four justices disagreed. It didn't matter.")
L('c5', 'f07', "That same year, General Electric bought R.C.A. A year later, G.E. sold the TV business, Bloomington and all, to Thomson, of France.",
  "That same year, General Electric bought RCA.", "A year later, GE sold the TV business,", "Bloomington and all, to Thomson, of France.")
L('c5', 'f08', "By the end of nineteen eighty-seven, there was one American TV maker left. Zenith. How long could one company hold on?",
  "By the end of 1987, there was one American TV maker left.", "Zenith. How long could one company hold on?")

# ── 1 · Springfield, 1988–1995 (the plan's hardest chapter: the "one line", worded as what workers said, with Zenith's side) ──
L('c1', 'g01', "One. Springfield, Missouri.", "1 · Springfield, Missouri · 1988–1995")
L('c1', 'g02', "Zenith's last profitable year was nineteen eighty-eight. After that, it cut, and cut again.",
  "Zenith's last profitable year was 1988.", "After that, it cut, and cut again.")
L('c1', 'g03', "In nineteen ninety-two, it moved fifteen hundred jobs from Springfield to Mexico. The Springfield Business Journal later called it the largest layoff in the city's history.",
  "In 1992, it moved 1,500 jobs from Springfield to Mexico.", "The Springfield Business Journal later called it", "the largest layoff in the city's history.")
L('c1', 'g04', "But one assembly line kept running. And why it kept running is the strangest part of this story.",
  "But one assembly line kept running.", "And why it kept running is the strangest part of this story.")
L('c1', 'g05', "Zenith's Taiwanese competitors were fighting Zenith's complaints about cheap imports. To complain, under the law, you had to be an American producer. So they collected sworn statements from Springfield workers, and sent them to the Commerce Department.",
  "Zenith's Taiwanese competitors were fighting its complaints", "about cheap imports. To complain, under the law,", "you had to be an American producer.", "So they collected sworn statements from Springfield workers,", "and sent them to the Commerce Department.")
L('c1', 'g06', "The workers said the line was putting together sets that came up from Mexico almost finished. Screw in the picture tube, connect a few wires, put on the back.",
  "The workers said the line was putting together sets", "that came up from Mexico almost finished.", "Screw in the picture tube, connect a few wires, put on the back.")
Q('c1', 'q03', 8.8, kind='card', q=['Zenith will always maintain one assembly line', 'at the plant so Zenith can claim to be', 'an "American manufacturer of color TVs."'],
  who='What managers told workers', role='according to a laid-off Springfield worker', src='Reason, August 1993')
Q('c1', 'q04', 8.0, kind='card', q=['Zenith was an American-owned company', 'and that was the only thing American about it.'],
  who='A Springfield worker, 1973–1992', role='sworn statement to the Commerce Department', src='Reason, August 1993')
L('c1', 'g07', "Zenith denied it. It said the Springfield line made thousands of sets a month and kept about five hundred people at work. The Commerce Department sided with Zenith. But in May nineteen ninety-three, what was left of the line went to Texas, ten miles from the Mexican border.",
  "Zenith denied it. It said the Springfield line made thousands", "of sets a month and kept about 500 people at work.", "The Commerce Department sided with Zenith.", "But in May 1993, what was left of the line went to Texas,", "ten miles from the Mexican border.")
L('c1', 'g08', "In nineteen ninety-four, Zenith sold the Springfield plant. The buyer was Bass Pro Shops.",
  "In 1994, Zenith sold the Springfield plant.", "The buyer was Bass Pro Shops.")
L('c1', 'g09', "And in nineteen ninety-five, the Korean company L.G. took control of Zenith itself.",
  "And in 1995, the Korean company LG took control of Zenith itself.")
L('c1', 'g10', "There were still TV plants in America, run by companies from Japan, from Korea, from Europe. In Bloomington, the old R.C.A. plant was still running, for its French owner. But not one American company made televisions any more.",
  "There were still TV plants in America, run by companies", "from Japan, from Korea, from Europe. In Bloomington,", "the old RCA plant was still running, for its French owner.", "But not one American company made televisions any more.")

# ── 0 · Bloomington and Melrose Park, 1998 ──
L('c0', 'k01', "Zero. Bloomington, nineteen ninety-eight.", "0 · Bloomington and Melrose Park · 1998")
L('c0', 'k02', "In February nineteen ninety-seven, Thomson announced that the Bloomington plant would move to Juárez, Mexico. It even set the date. The first of April, nineteen ninety-eight.",
  "In February 1997, Thomson announced that the Bloomington plant", "would move to Juárez, Mexico. It even set the date.", "1 April 1998.")
L('c0', 'k03', "The reason was a number. Between Bloomington and Juárez, the gap in wages was seventeen dollars an hour.",
  "The reason was a number. Between Bloomington and Juárez,", "the gap in wages was $17 an hour.")
Q('c0', 'q05', 6.4, kind='card', q=['The largest single factor', 'is labor costs.'],
  who='David Hakala', role='Thomson vice president, American manufacturing', src='Wired, July 1997')
L('c0', 'k04', "Eleven hundred people still worked there. Some had been on the line for more than thirty years. Kenneth Wagner had started in November nineteen sixty-five.",
  "1,100 people still worked there.", "Some had been on the line for more than thirty years.", "Kenneth Wagner had started in November 1965.")
Q('c0', 'q06', 8.0, kind='card', q=['It\'s going to be hard to find a job at 52,', 'but things\'ll work out.', 'They always do.'],
  who='Kenneth Wagner', role='RCA Bloomington, 1965–1998', src='Wired, July 1997')
L('c0', 'k05', "On April Fools' Day, nineteen ninety-eight, the last set came down the line. Here's the plant from the air four days later.",
  "On April Fools' Day, 1998, the last set came down the line.", "Here's the plant from the air four days later.")
L('c0', 'k06', "And outside Chicago, where Zenith began, there was one more door to close. Zenith's picture-tube plant in Melrose Park, where about two thousand people had worked, shut down in December.",
  "And outside Chicago, where Zenith began,", "there was one more door to close.", "Zenith's picture-tube plant in Melrose Park,", "where about 2,000 people had worked, shut down in December.")
Q('c0', 'q07', 7.2, kind='card', q=['When you went to work,', 'it was like a city all on its own.'],
  who='John Cummins', role='Zenith Melrose Park, 1979–1998', src='WBEZ Chicago, 2008')
L('c0', 'k07', "The people who worked there remembered three shifts, round the clock, seven days a week, and at full speed, up to three and a half million picture tubes a year. Then it went quiet.",
  "The people who worked there remembered three shifts,", "round the clock, seven days a week, and at full speed,", "up to 3.5 million picture tubes a year.", "Then it went quiet.")
L('c0', 'k08', "So what's left?", "So what's left?")

# ── today ──
L('end', 'm01', "Here's what's left.", "Today")
L('end', 'm02', "In Bloomington, the old R.C.A. ground on South Rogers Street belongs to a drug manufacturer, Catalent. Where the colour sets came off the line, they make medicines now.",
  "In Bloomington, the old RCA ground on South Rogers Street", "belongs to a drug manufacturer, Catalent.", "Where the colour sets came off the line, they make medicines now.")
L('end', 'm03', "In Springfield, the Zenith plant on Kearney Street is a Bass Pro Shops distribution centre. The same roofs, a different cargo.",
  "In Springfield, the Zenith plant on Kearney Street", "is a Bass Pro Shops distribution centre.", "The same roofs, a different cargo.")
L('end', 'm04', "Both towns are still here. They found other work. The industry is what left, all of it.",
  "Both towns are still here. They found other work.", "The industry is what left, all of it.")
L('end', 'm05', "But Zenith left one more thing behind. In the early nineteen nineties, its engineers worked out a way to send television through the air as digital data. In nineteen ninety-four, the industry chose it. And in December nineteen ninety-six, the government made it part of America's standard for digital TV.",
  "But Zenith left one more thing behind.", "In the early 1990s, its engineers worked out a way", "to send television through the air as digital data.", "In 1994, the industry chose it. And in December 1996,", "the government made it part of America's standard for digital TV.")
L('end', 'm06', "Put up an antenna today and tune in your local stations. Most of them still send their pictures that way, in the system Zenith designed.",
  "Put up an antenna today and tune in your local stations.", "Most of them still send their pictures that way,", "in the system Zenith designed.")
L('end', 'm07', "No American company makes television sets any more. But your set still listens for Zenith.",
  "No American company makes television sets any more.", "But your set still listens for Zenith.")
L('end', 'm08', "What was your family's TV, and where was it made? Tell us below.",
  "What was your family's TV, and where was it made?", "Tell us below.")
L('end', 'm09', "Next time on Mill Town: Schenectady. The city General Electric built.",
  "Next time on Mill Town: Schenectady.", "The city General Electric built.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · Bloomington, 1 April 1998', 'c31a': '31 · Chicago, 1918–1948', 'c31b': '31 · Bloomington, 1940–1954', 'c27': '27 · The living room, 1956–1968',
         'c18': '18 · Memphis and Springfield, 1966–1971', 'c12': '12 → 6 · The 1970s', 'c5': '5 → 1 · Washington, 1981–1987', 'c1': '1 · Springfield, 1988–1995',
         'c0': '0 · Bloomington and Melrose Park, 1998', 'end': 'Today'}
out, last = ['# What Happened to Zenith and RCA? The Last TVs Made in America — script', '',
             'Follows the Episode 8 plan: a countdown of American-owned TV makers, 31 → 0. Each chapter opens on its number and ends on the plan\'s question. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* “{" ".join(c["q"])}” — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _ in C))
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
