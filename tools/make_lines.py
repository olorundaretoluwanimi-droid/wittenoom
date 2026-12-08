#!/usr/bin/env python3
"""Works Town Episode 2 — Wittenoom (CSR). Script from the Episode 2 plan (three advertisements and a warning sign), checked against FACTS.md.
Each chapter opens on a year (painted on a board nailed to the iron wall; the narrator says it) and ends on a question.
Output: audio/lines.json and script.md. Entry: id, chapter, spoken text (numbers as words, C S R spelt out), caption lines.
Quote cards (Q) are silent: exact words of a sourced document; 'hold' = seconds. kind='ad' shows them as advertisement copy."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open: the playground caption → the warning sign ──
L('hook', 'h01', "In nineteen sixty-six, a government photographer stood in a playground in the far north of Western Australia, and wrote a caption.",
  "In 1966, a government photographer stood in a playground", "in the far north of Western Australia,", "and wrote a caption.")
Q('hook', 'h02', 7.0, q=['At Wittenoom Gorge, playground equipment', 'was paid for by the sale of blue asbestos', 'from the mine in the hills behind the town.'],
  who='Australian News and Information Bureau', role='PHOTO CAPTION, 1966', src='NAA: A1200, L58071')
L('hook', 'h03', "He meant it as good news. His pictures showed sunny streets, company homes with lawns and bougainvillea, and a pub kept busy by asbestos. They went out to sell the town.",
  "He meant it as good news.", "His pictures showed sunny streets,", "company homes with lawns and bougainvillea,", "and a pub kept busy by asbestos.", "They went out to sell the town.")
L('hook', 'h04', "This is what the town says now.", "This is what the town says now.")
L('hook', 'h05', "In between, about twelve thousand people lived there. Migrants on two-year contracts. Families. Children. Many of them were sent. And all along, the land belonged to the Banjima people.",
  "In between, about 12,000 people lived there.", "Migrants on two-year contracts. Families. Children.", "Many of them were sent.", "And all along, the land belonged to the Banjima people.")
L('hook', 'h06', "This is the story of how one town was advertised three times, and who paid for it. Every photograph is real, and every one is labelled with its place and its year.",
  "This is the story of how one town was advertised three times,", "and who paid for it.", "Every photograph is real,", "and every one is labelled with its place and its year.")
L('hook', 'h06b', "This is Wittenoom.", "This is Wittenoom.")
L('hook', 'h07', "This is Works Town.", "This is Works Town.")

# ── Before · Banjima Country ──
L('ban', 'b01', "Before. Banjima Country.", "Before · Banjima Country")
L('ban', 'b02', "This is the Hamersley Range, in the Pilbara, about fourteen hundred kilometres north of Perth. It is Banjima Country. The Banjima have their own name for this part of it.",
  "This is the Hamersley Range, in the Pilbara,", "about 1,400 kilometres north of Perth.", "It is Banjima Country.", "The Banjima have their own name for this part of it: Ngambigunha.")
L('ban', 'b03', "Deep gorges cut into the range. Red rock, spinifex, still pools of water. And in the walls of the gorges, seams of a blue mineral.",
  "Deep gorges cut into the range.", "Red rock, spinifex, still pools of water.", "And in the walls of the gorges, seams of a blue mineral.")
L('ban', 'b04', "Then the pastoral stations came, with sheep and cattle, on leases over Banjima land. One of them was called Mulga Downs.",
  "Then the pastoral stations came, with sheep and cattle,", "on leases over Banjima land.", "One of them was called Mulga Downs.")
L('ban', 'b05', "In nineteen seventeen, the state's Mines Department recorded blue asbestos in the range. For twenty years, almost nothing happened. So why would anyone build a town out here?",
  "In 1917, the state's Mines Department", "recorded blue asbestos in the range.", "For twenty years, almost nothing happened.", "So why would anyone build a town out here?")

# ── 1937 · The blue rock ──
L('c37', 'r01', "Nineteen thirty-seven. The blue rock.", "1937 · The blue rock")
L('c37', 'r02', "Lang Hancock ran Mulga Downs. By the late nineteen-thirties he saw that the blue rock in the gorges could be mined and milled on an industrial scale.",
  "Lang Hancock ran Mulga Downs.", "By the late 1930s he saw that the blue rock in the gorges", "could be mined and milled on an industrial scale.")
L('c37', 'r03', "The rock is crocidolite. Blue asbestos. Its fibres are long and fine, and they don't burn. After the war, the world wanted it, for insulation, for fireproofing, and for building.",
  "The rock is crocidolite. Blue asbestos.", "Its fibres are long and fine, and they don't burn.", "After the war, the world wanted it,", "for insulation, for fireproofing, and for building.")
L('c37', 'r04', "In nineteen forty-three, Hancock and his partners sold the operation to Australian Blue Asbestos, a subsidiary of the Colonial Sugar Refining Company. C S R. Hancock stayed on to run the mine.",
  "In 1943, Hancock and his partners sold the operation", "to Australian Blue Asbestos,", "a subsidiary of the Colonial Sugar Refining Company. CSR.", "Hancock stayed on to run the mine.")
Q('c37', 'r05', 7.0, q=['The amount of asbestos on the Wittenoom field alone', 'is worth … more than all the gold', 'ever taken out of Australia.'],
  who='The Australian Women\'s Weekly', role='1952', src='As quoted by the National Archives of Australia')
L('c37', 'r06', "A sugar company, digging asbestos in the desert. It needed men to dig it. Who would come?",
  "A sugar company, digging asbestos in the desert.", "It needed men to dig it. Who would come?")

# ── 1950 · The first advertisement ──
L('c50', 'a01', "Nineteen fifty. The first advertisement.", "1950 · The first advertisement")
L('c50', 'a02', "A mine needs workers, and workers need somewhere to live. The company built a town in the valley below the gorge. The townsite was gazetted on the second of May, nineteen fifty. The next year, at the company's request, it became Wittenoom Gorge.",
  "A mine needs workers, and workers need somewhere to live.", "The company built a town in the valley below the gorge.", "The townsite was gazetted on 2 May 1950.", "The next year, at the company's request,", "it became Wittenoom Gorge.")
L('c50', 'a03', "Then the government photographers came. Through the fifties and sixties, the Commonwealth sent them back again and again. And they made Wittenoom look like the easiest life in Australia.",
  "Then the government photographers came.", "Through the fifties and sixties,", "the Commonwealth sent them back again and again.", "And they made Wittenoom look like the easiest life in Australia.")
L('c50', 'a04', "Their own captions did the selling.", "Their own captions did the selling.")
Q('c50', 'a05', 9.5, kind='ad', q=['“the broad sundrenched main street of Wittenoom”', '“Company homes like these, tropical style, with well kept lawns, shady trees and flaming bougainvillea”',
  '“Blue asbestos keeps the town and pub prosperous”'], who='Australian News and Information Bureau', role='PHOTO CAPTIONS, 1966', src='NAA: A1200, L58067–L58069')
L('c50', 'a06', "In the nineteen-fifties, Wittenoom was the biggest town in Western Australia north of the Tropic of Capricorn. It was held up as a model mining town.",
  "In the 1950s, Wittenoom was the biggest town", "in Western Australia north of the Tropic of Capricorn.", "It was held up as a model mining town.")
L('c50', 'a07', "The pictures went out to newspapers, and they helped sell Wittenoom to workers and their families. So who answered?",
  "The pictures went out to newspapers,", "and they helped sell Wittenoom to workers and their families.", "So who answered?")

# ── 1951 · Sent on a contract ──
L('c51', 'k01', "Nineteen fifty-one. Sent on a contract.", "1951 · Sent on a contract")
L('c51', 'k02', "The men came on contracts. Six months, if they were hired in Perth. Two years, if they came from Europe.",
  "The men came on contracts.", "Six months, if they were hired in Perth.", "Two years, if they came from Europe.")
L('c51', 'k03', "Many were Italians. Many were Displaced Persons, people the war had left without a home, brought to Australia and sent where the work was.",
  "Many were Italians. Many were Displaced Persons,", "people the war had left without a home,", "brought to Australia and sent where the work was.")
L('c51', 'k04', "In nineteen fifty-one, a young man named Spero Delpero signed a two-year contract. He thought it was for a hydro-electric plant. It was only when he got to Darwin that he learned where he was really going.",
  "In 1951, a young man named Spero Delpero", "signed a two-year contract.", "He thought it was for a hydro-electric plant.", "It was only when he got to Darwin", "that he learned where he was really going.")
L('c51', 'k05', "The asbestos mine at Wittenoom.", "The asbestos mine at Wittenoom.")
L('c51', 'k06', "The mill was full of dust. Asbestos dust was everywhere, and there was no getting away from it.",
  "The mill was full of dust.", "Asbestos dust was everywhere,", "and there was no getting away from it.")
L('c51', 'k07', "More than forty per cent of the men stayed less than three months. Some lasted only weeks.",
  "More than 40% of the men stayed less than three months.", "Some lasted only weeks.")
L('c51', 'k08', "Over the years, about seven thousand people worked for the company at Wittenoom. Most came and went. And the ones who stayed?",
  "Over the years, about 7,000 people worked", "for the company at Wittenoom.", "Most came and went. And the ones who stayed?")

# ── 1961 · The families ──
L('c61', 'f01', "Nineteen sixty-one. The families.", "1961 · The families")
L('c61', 'f02', "At the census on the thirtieth of June, nineteen sixty-one, Wittenoom had eight hundred and eighty-one people. Six hundred and one men, and two hundred and eighty women and girls.",
  "At the census on 30 June 1961, Wittenoom had 881 people.", "601 males, and 280 females.")
L('c61', 'f03', "Up to two hundred families lived there at a time. Over the life of the town, about twelve thousand people called it home.",
  "Up to 200 families lived there at a time.", "Over the life of the town,", "about 12,000 people called it home.")
L('c61', 'f04', "There was a hotel, a convent, a school and shops. There was a rock pool in the gorge that the locals used for swimming.",
  "There was a hotel, a convent, a school and shops.", "There was a rock pool in the gorge", "that the locals used for swimming.")
L('c61', 'f05', "The photographers came back in nineteen sixty-six. They photographed the schoolteacher, Mrs Bernice Modic, with her class. And two women with a cattle dog called Rebel, outside their company home.",
  "The photographers came back in 1966.", "They photographed the schoolteacher, Mrs Bernice Modic,", "with her class.", "And two women with a cattle dog called Rebel,", "outside their company home.")
L('c61', 'f06', "Most of the women never worked at the mine. Neither did the children. But the waste from the mill, the tailings, lay on the roads, in the playgrounds and in the yards of the town.",
  "Most of the women never worked at the mine.", "Neither did the children.", "But the waste from the mill, the tailings,", "lay on the roads, in the playgrounds", "and in the yards of the town.")
L('c61', 'f07', "And the children played in it. Did anyone know?", "And the children played in it.", "Did anyone know?")

# ── 1966 · The warnings ──
L('warn', 'w01', "Nineteen sixty-six. The warnings.", "1966 · The warnings")
L('warn', 'w02', "The dangers of asbestos were recognised as early as nineteen hundred. The lung disease asbestosis was named in nineteen twenty-seven. Australia recorded its first case in nineteen thirty-three.",
  "The dangers of asbestos were recognised as early as 1900.", "The lung disease asbestosis was named in 1927.", "Australia recorded its first case in 1933.")
L('warn', 'w03', "All of that, ten years before the company took over the mine.", "All of that, ten years before the company took over the mine.")
L('warn', 'w04', "In nineteen fifty-nine, the Western Australian Health Department found six cases of lung damage among Wittenoom workers.",
  "In 1959, the Western Australian Health Department", "found six cases of lung damage among Wittenoom workers.")
L('warn', 'w05', "In nineteen sixty-two, Doctor McNulty diagnosed Australia's first case of mesothelioma, in a Wittenoom worker. Mesothelioma is a cancer of the lining of the lungs, caused by asbestos.",
  "In 1962, Dr McNulty diagnosed Australia's first case", "of mesothelioma, in a Wittenoom worker.", "Mesothelioma is a cancer of the lining of the lungs,", "caused by asbestos.")
L('warn', 'w06', "The mine kept running.", "The mine kept running.")
L('warn', 'w07', "In nineteen sixty-six, a Commonwealth health officer criticised the dust at Wittenoom. Two weeks later, C S R closed the mine.",
  "In 1966, a Commonwealth health officer", "criticised the dust at Wittenoom.", "Two weeks later, CSR closed the mine.")
L('warn', 'w08', "But not because of the dust. It closed Wittenoom because its profits were falling.",
  "But not because of the dust.", "It closed Wittenoom because its profits were falling.")
L('warn', 'w09', "The mine was shut. The town was not. Why didn't the town close too?",
  "The mine was shut. The town was not.", "Why didn't the town close too?")

# ── 1969 · The second advertisement ──
L('c69', 't01', "Nineteen sixty-nine. The second advertisement.", "1969 · The second advertisement")
L('c69', 't02', "The state had found another use for Wittenoom. Its own Western Australian Government Tourist Bureau was selling winter there.",
  "The state had found another use for Wittenoom.", "Its own Western Australian Government Tourist Bureau", "was selling winter there.")
Q('c69', 't03', 8.5, kind='ad2', q=['Why not shower with sunshine', 'this winter at Wittenoom.', '11 days coach and air travel', 'through Australia\'s most colourful gorge country', '— and for only £77/10/0'],
  who='Western Australian Government Tourist Bureau', role='ADVERTISEMENT, 1960s', src='Photo of the advertisement: Wikimedia Commons (CC BY-SA 4.0)')
L('c69', 't04', "The fare is in pounds. Australia changed to dollars in February nineteen sixty-six. So this ran while the mine was still working.",
  "The fare is in pounds.", "Australia changed to dollars in February 1966.", "So this ran while the mine was still working.")
L('c69', 't05', "And after the mine closed, the tourists kept coming. A coach party from Centralian Tours took these photographs in Wittenoom Gorge in nineteen sixty-nine.",
  "And after the mine closed, the tourists kept coming.", "A coach party from Centralian Tours", "took these photographs in Wittenoom Gorge in 1969.")
L('c69', 't06', "There was an airport. Later, gem shops and a café. By nineteen seventy-nine, about a hundred people still lived there.",
  "There was an airport. Later, gem shops and a café.", "By 1979, about a hundred people still lived there.")
L('c69', 't07', "But the men who had worked the mine were falling ill. When did someone say stop?",
  "But the men who had worked the mine were falling ill.", "When did someone say stop?")

# ── 1988 · The court ──
L('c88', 'c01', "Nineteen eighty-eight. The court.", "1988 · The court")
L('c88', 'c02', "For years, former workers had tried to sue. In nineteen eighty-eight, they began to win.",
  "For years, former workers had tried to sue.", "In 1988, they began to win.")
L('c88', 'c03', "In Victoria, a jury heard the case of a former Wittenoom worker named Rabenalt, who had mesothelioma. For the first time in an Australian negligence case, a jury found the company's conduct reckless, and awarded punitive damages. The decision stood on appeal.",
  "In Victoria, a jury heard the case of a former Wittenoom worker", "named Rabenalt, who had mesothelioma.", "For the first time in an Australian negligence case,", "a jury found the company's conduct reckless,", "and awarded punitive damages.", "The decision stood on appeal.")
L('c88', 'c04', "In Perth that August, the Supreme Court of Western Australia found for two more Wittenoom men. One of them, Peter Heys, never heard the judgment. He had died on Good Friday.",
  "In Perth that August, the Supreme Court of Western Australia", "found for two more Wittenoom men.", "One of them, Peter Heys, never heard the judgment.", "He had died on Good Friday.")
L('c88', 'c05', "Many more claims followed. So who pays today?", "Many more claims followed.", "So who pays today?")
L('c88', 'c06', "Some people are angry that the C S R name is still on sugar in the supermarket. But C S R sold its sugar business in twenty ten, to Wilmar International. The asbestos claims stayed with C S R Limited, the building products company.",
  "Some people are angry that the CSR name", "is still on sugar in the supermarket.", "But CSR sold its sugar business in 2010, to Wilmar International.", "The asbestos claims stayed with CSR Limited,", "the building products company.")
L('c88', 'c07', "In July twenty twenty-four, the French company Saint-Gobain took over C S R Limited, and with it, C S R's asbestos liabilities.",
  "In July 2024, the French company Saint-Gobain", "took over CSR Limited,", "and with it, CSR's asbestos liabilities.")
L('c88', 'c08', "The courts dealt with the people. And the town?", "The courts dealt with the people.", "And the town?")

# ── 2022 · The last residents ──
L('c22', 'l01', "Twenty twenty-two. The last residents.", "2022 · The last residents")
L('c22', 'l02', "Wittenoom wasn't closed in one go. The state wound it down. Services went, the name came off the road signs, and in two thousand and seven it stopped being an official town.",
  "Wittenoom wasn't closed in one go.", "The state wound it down.", "Services went, the name came off the road signs,", "and in 2007 it stopped being an official town.")
L('c22', 'l03', "People stayed anyway. Six in twenty fifteen. Four in twenty seventeen. Then three. Then two.",
  "People stayed anyway.", "Six in 2015. Four in 2017.", "Then three. Then two.")
L('c22', 'l04', "On the twenty-fourth of March, twenty twenty-two, the Western Australian Parliament passed the Wittenoom Closure Bill, so the state could take the last private land.",
  "On 24 March 2022, the Western Australian Parliament", "passed the Wittenoom Closure Bill,", "so the state could take the last private land.")
L('c22', 'l05', "The last resident left on the eighth of September, twenty twenty-two.", "The last resident left on 8 September 2022.")
L('c22', 'l06', "Demolition began in May twenty twenty-three. The houses went. The tailings didn't. And the land?",
  "Demolition began in May 2023.", "The houses went. The tailings didn't.", "And the land?")

# ── Now · The third sign ──
L('now', 'n01', "Now. The third sign.", "Now · The third sign")
L('now', 'n02', "This is the last advertisement for Wittenoom. It was put up by the state, and it says: keep away.",
  "This is the last advertisement for Wittenoom.", "It was put up by the state, and it says: keep away.")
L('now', 'n03', "The contaminated area covers more than forty-six thousand hectares of Banjima native title land. It's been called the largest contaminated site in the southern hemisphere.",
  "The contaminated area covers more than 46,000 hectares", "of Banjima native title land.", "It's been called the largest contaminated site", "in the southern hemisphere.")
L('now', 'n04', "In twenty sixteen, a report by the state's senior scientific officer found that Banjima people had the highest rate of mesothelioma per head in the world.",
  "In 2016, a report by the state's senior scientific officer", "found that Banjima people had the highest rate", "of mesothelioma per head in the world.")
L('now', 'n05', "Banjima Elder Maitland Parker died of mesothelioma in twenty twenty-four, after eight years of illness.",
  "Banjima Elder Maitland Parker died of mesothelioma in 2024,", "after eight years of illness.")
L('now', 'n06', "On the twenty-fourth of February, twenty twenty-six, the Banjima Native Title Aboriginal Corporation took the State of Western Australia to the Federal Court. The claim has been reported at one and a half billion dollars.",
  "On 24 February 2026, the Banjima Native Title", "Aboriginal Corporation took the State of Western Australia", "to the Federal Court.", "The claim has been reported at $1.5 billion.")
L('now', 'n07', "It asks for the old mines to be sealed, the tailings taken away, and the gorges, rivers and creeks put right. Then, compensation.",
  "It asks for the old mines to be sealed, the tailings taken away,", "and the gorges, rivers and creeks put right.", "Then, compensation.")
Q('now', 'n08', 5.5, q=['Our connection to Banjima Country runs deep.'], who='Johnnell Parker', role='DEPUTY CHAIR, BANJIMA NATIVE TITLE ABORIGINAL CORPORATION', src='National Indigenous Times, 25 Feb 2026')
L('now', 'n09', "The National Archives says at least twelve hundred former residents and workers of Wittenoom have died of illnesses linked to asbestos. Many more live with the fear of it.",
  "The National Archives says at least 1,200 former residents", "and workers of Wittenoom have died of illnesses", "linked to asbestos.", "Many more live with the fear of it.")
L('now', 'n10', "In nineteen ninety, Midnight Oil sang about the Wittenoom miners, in Blue Sky Mine. The case is still before the court.",
  "In 1990, Midnight Oil sang about the Wittenoom miners,", "in Blue Sky Mine.", "The case is still before the court.")
L('now', 'n11', "Three advertisements. One for workers. One for tourists. And one that says keep out.",
  "Three advertisements. One for workers.", "One for tourists. And one that says keep out.")
L('now', 'n12', "The Banjima never needed one. It was their Country before the first sign went up, and it's their Country after the last.",
  "The Banjima never needed one.", "It was their Country before the first sign went up,", "and it's their Country after the last.")
L('now', 'n13', "Did someone in your family live or work at Wittenoom? Tell us when, and what they did, in the comments.",
  "Did someone in your family live or work at Wittenoom?", "Tell us when, and what they did, in the comments.")
L('now', 'n14', "Next time on Works Town: Ford Geelong.", "Next time on Works Town: Ford Geelong.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V if sp else '', text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · Two pictures', 'ban': 'Before · Banjima Country', 'c37': '1937 · The blue rock', 'c50': '1950 · The first advertisement',
         'c51': '1951 · Sent on a contract', 'c61': '1961 · The families', 'warn': '1966 · The warnings', 'c69': '1969 · The second advertisement',
         'c88': '1988 · The court', 'c22': '2022 · The last residents', 'now': 'Now · The third sign'}
out, last = ['# Wittenoom: The Asbestos Town Australia Advertised — script', '',
             'Works Town, Episode 2. Follows the Episode 2 plan: three advertisements and a warning sign. Each chapter opens on a year and ends on a question. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* “{" ".join(c["q"])}” — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _ in C))
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
