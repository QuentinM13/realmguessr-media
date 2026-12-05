"""Builds manifest.json: the publication queue read by the scheduled task (one entry per video)."""
import json, os

RAW = "https://raw.githubusercontent.com/QuentinM13/realmguessr-media/main/v/"
GAME = "1 city + 1 date = guess who ruled it → realmguessr.com"
ART = "realmguessr.com/articles/"

items = [
 ("01_clermont_1095_story.mp4", "now", "article",
  "One speech in France. Four years later, crusaders ruled Jerusalem.\n\nOn 27 November 1095, Pope Urban II called for a crusade at Clermont. In July 1099, the crusaders took Jerusalem, and four crusader states appeared: Edessa, Antioch, Jerusalem and Tripoli.\n\nHow to spot a crusader answer in the game: " + ART + "crusader-states-1098-1291\n\n#history #geography #maps #crusades #medievalhistory", None),
 ("02_hardest_tahert_850.mp4", "2026-12-06T13:00:00+01:00", "follow",
  "Tahert, 850. Who ruled it? One of the hardest questions in RealmGuessr.\n\nNot the Aghlabids, not the Idrisids: the Rustamids, an Ibadi imamate that ruled from Tahert (today's Tiaret, in Algeria) from 777 to 909.\n\nDid you get it? Yes or no. Follow for more of the hardest questions.\n\n#history #geography #maps #algeria #northafrica", None),
 ("03_sunday_run_easy_to_impossible.mp4", "2026-12-06T20:00:00+01:00", "game",
  "From easy to impossible: 5 cities, 5 dates. At which level did you stop? 🔥\n\n" + GAME + "\n\n#history #geography #maps #quiz #historyquiz",
  "Answers: Venice 1400 → Republic of Venice · Cairo 1450 → Mamluk Sultanate · Siena 1300 → Republic of Siena · Fez 1500 → Wattasid Sultanate · Mardin 1250 → Artuqids"),
 ("04_napoleon_made_kings.mp4", "2026-12-07T20:00:00+01:00", "follow",
  "Napoleon handed out crowns to his family.\n\nLouis became King of Holland, Jérôme King of Westphalia, Joseph King of Naples and then of Spain, and his brother-in-law Murat took Naples. Napoleon kept Italy for himself.\n\nTomorrow: Napoleon's Europe in 4 cities. Follow so you don't miss it.\n\n#history #geography #maps #napoleon #europe", None),
 ("05_napoleon_europe_quiz_express.mp4", "2026-12-08T13:00:00+01:00", "game",
  "Europe, 1810: 4 cities, 4 dates. Who ruled them? Napoleon is everywhere… but not always under his own name.\n\nHow many did you get? /4\n\n" + GAME + "\n\n#history #geography #maps #napoleon #quiz",
  "Answers: Naples 1810 → Kingdom of Naples (Murat) · Frankfurt 1810 → Confederation of the Rhine (Grand Duchy of Frankfurt) · Ljubljana 1810 → Illyrian Provinces (French Empire) · Kassel 1810 → Kingdom of Westphalia (Jérôme)"),
 ("06_llivia_weird_borders.mp4", "2026-12-08T20:00:00+01:00", "follow",
  "This Spanish town is completely surrounded by France.\n\nIn 1659, the Treaty of the Pyrenees gave France the villages of northern Cerdanya. Llívia was a town, not a village, so it stayed Spanish. It still is: a piece of Spain inside France.\n\nFollow for more weird borders.\n\n#history #geography #maps #spain #france", None),
 ("07_nice_true_or_false.mp4", "2026-12-09T13:00:00+01:00", "game",
  "Nice has always been French. True or false?\n\nFalse! For centuries, Nice belonged to the House of Savoy. It became French for good only in 1860.\n\n" + GAME + "\n\n#history #geography #maps #nice #france", None),
 ("08_amsterdam_one_city.mp4", "2026-12-09T20:00:00+01:00", "article",
  "1806: a king. 1810: a French city.\n\nAmsterdam has 5 rulers in RealmGuessr: the Dutch Republic, Louis Bonaparte's Kingdom of Holland, Napoleon's French Empire, the Kingdom of the Netherlands and, in 1942, Nazi Germany.\n\nHow to spot a Napoleonic answer: " + ART + "napoleons-europe\n\n#history #geography #maps #amsterdam #napoleon", None),
 ("09_tbilisi813_hardest.mp4", "2026-12-10T13:00:00+01:00", "follow",
  "Tbilisi, 813. Who ruled it? One of the hardest questions in RealmGuessr.\n\nNot Byzantium, not Georgia: an Arab emirate. The Emirate of Tbilisi was founded under the caliphate in the 8th century and lasted until 1122, when King David IV of Georgia took the city.\n\nDid you get it? Yes or no. Follow for more of the hardest questions.\n\n#history #geography #maps #georgia #caucasus", None),
 ("10_where_is_it_sunday_run.mp4", "2026-12-10T20:00:00+01:00", "game",
  "Where is it today? 5 cities that changed country. How many do you know? 🗺️\n\n" + GAME + "\n\n#history #geography #maps #borders #quiz",
  "Answers: Trieste → Italy · Vyborg → Russia · Ani → Turkey · Wrocław (Breslau) → Poland · Klaipėda (Memel) → Lithuania"),
 ("11_mon_seven_kingdoms.mp4", "2026-12-11T20:00:00+01:00", "follow",
  "Before England, there were seven kingdoms.\n\nKent, Mercia, Northumbria, East Anglia, Wessex, Essex and Sussex. Then the Vikings took York, and Wessex ended up uniting England in 927.\n\nTomorrow: 4 cities, 4 kingdoms. Can you place them? Follow so you don't miss it.\n\n#history #geography #maps #anglosaxon #england", None),
 ("12_tue_quiz_express_5.mp4", "2026-12-12T13:00:00+01:00", "game",
  "Britain before Britain: 4 cities, 4 dates. Who ruled them?\n\nHow many did you get? /4\n\n" + GAME + "\n\n#history #geography #maps #anglosaxon #quiz",
  "Answers: Canterbury 620 → Kingdom of Kent · Tamworth 780 → Mercia · Bamburgh 700 → Northumbria · York 900 → Viking Kingdom of York (Jórvík)"),
 ("13_wed_luther_story.mp4", "2026-12-12T20:00:00+01:00", "follow",
  "A monk set fire to a letter from the pope.\n\nOn 10 December 1520, in Wittenberg, Martin Luther burned the papal bull that threatened him with excommunication. The pope excommunicated him on 3 January 1521. The Reformation was on its way.\n\nFollow for more.\n\n#history #geography #maps #luther #reformation", None),
 ("14_thu_true_or_false_4.mp4", "2026-12-13T13:00:00+01:00", "game",
  "When Luther burned the pope's letter, he was already excommunicated. True or false?\n\nFalse! The bull he burned on 10 December 1520 only threatened him. The excommunication came on 3 January 1521.\n\n" + GAME + "\n\n#history #maps #luther #reformation #truefalse", None),
 ("15_fri_dublin_one_city.mp4", "2026-12-13T20:00:00+01:00", "article",
  "A Viking kingdom, an English lordship… then a free state.\n\nDublin began as a Viking town, became the heart of the English Lordship of Ireland in 1171, then of the Kingdom of Ireland, joined the United Kingdom in 1801 and became the capital of the Irish Free State in 1922.\n\nHow to guess a British or Irish city: " + ART + "before-the-united-kingdom\n\n#history #geography #maps #dublin #ireland", None),
 ("16_sat_hardest_question_4.mp4", "2026-12-14T13:00:00+01:00", "follow",
  "Shiraz, 1760. Who ruled it? One of the hardest questions in RealmGuessr.\n\nNot the Afsharids, not the Qajars: the Zand dynasty. Karim Khan Zand ruled most of Iran from Shiraz, as regent rather than shah.\n\nDid you get it? Yes or no. Follow for more of the hardest questions.\n\n#history #geography #maps #iran #persia", None),
 ("17_sun_sunday_run_5_hardcore.mp4", "2026-12-14T20:00:00+01:00", "game",
  "Hardcore mode: one mistake and it's over. ☠️ 5 cities. How far do you get?\n\n" + GAME + "\n\n#history #geography #maps #quiz #historygame",
  "Answers: Budapest 1550 → Ottoman Empire · Granada 1450 → Emirate of Granada · Smolensk 1400 → Grand Duchy of Lithuania · Brussels 1820 → United Kingdom of the Netherlands · Oran 1768 → Spain"),
 ("18_venice_everywhere.mp4", "2026-12-15T20:00:00+01:00", "follow",
  "Venice built an empire made of ports.\n\nFrom 1204 to 1797, the Republic of Venice held harbours across the Adriatic and the eastern Mediterranean: Split, Corfu, Nafplio, Crete, even Cyprus. Napoleon ended it in 1797.\n\nTomorrow: Italy before Italy, in 4 cities. Follow so you don't miss it.\n\n#history #geography #maps #venice #mediterranean", None),
 ("19_italy_quiz_express.mp4", "2026-12-16T13:00:00+01:00", "game",
  "Italy before Italy: 4 cities, 4 dates. Who ruled them? Hint: never 'Italy'.\n\nHow many did you get? /4\n\n" + GAME + "\n\n#history #geography #maps #italy #quiz",
  "Answers: Venice 1700 → Republic of Venice · Rome 1600 → Papal States · Turin 1700 → Duchy of Savoy · Florence 1550 → Duchy of Florence"),
 ("20_courland_forgotten.mp4", "2026-12-16T20:00:00+01:00", "follow",
  "This Baltic duchy sailed to Africa and the Caribbean.\n\nIn the 17th century, the Duchy of Courland, a small vassal of Poland-Lithuania ruled from Mitau (today's Jelgava, in Latvia), set up colonies in the Gambia and on Tobago.\n\nFollow for more forgotten countries.\n\n#history #geography #maps #latvia #forgottencountries", None),
 ("21_tf5_courland_short.mp4", "2026-12-17T20:00:00+01:00", "game",
  "A small Baltic duchy once had a colony in the Caribbean. True or false?\n\nTrue! The Duchy of Courland, in today's Latvia, settled Tobago in the 1650s.\n\n" + GAME + "\n\n#history #geography #maps #latvia #truefalse", None),
 ("22_milan_one_city.mp4", "2026-12-18T20:00:00+01:00", "article",
  "Goths, Spaniards, Napoleon, Austrians… Milan saw them all.\n\nBefore Italy existed, Milan was a Gothic city, then the capital of its own duchy, a Spanish possession, the capital of Napoleon's Kingdom of Italy, and an Austrian city until 1859.\n\nHow to guess who ruled an Italian city: " + ART + "italy-before-italy\n\n#history #geography #maps #milan #italy", None),
 ("23_hardest5_lund1100.mp4", "2026-12-19T20:00:00+01:00", "follow",
  "Lund, 1100. Who ruled it? One of the hardest questions in RealmGuessr.\n\nNot Sweden: Denmark. Lund was one of the great Danish cities of the Middle Ages, and Scania stayed Danish until 1658.\n\nDid you get it? Yes or no. Follow for more of the hardest questions.\n\n#history #geography #maps #denmark #sweden", None),
 ("24_sundayrun6_accepted.mp4", "2026-12-20T20:00:00+01:00", "game",
  "Does RealmGuessr accept this answer? Byzantium, the Pope, Cromwell, Ireland… Accepted or rejected? 🤔 Guess before the reveal.\n\n" + GAME + "\n\n#history #geography #maps #quiz #historygame", None),
]

out = []
for f, due, end, cap, fc in items:
    assert os.path.exists(os.path.join(os.path.dirname(__file__), "v", f)), f
    out.append({"file": f, "url": RAW + f, "due": due, "end": end, "caption": cap,
                "instagram_first_comment": fc, "tiktok": None, "instagram": None})
json.dump({"about": "File de publication RealmGuessr. tiktok / instagram = id du post Buffer une fois programmé.",
           "items": out}, open(os.path.join(os.path.dirname(__file__), "manifest.json"), "w"), ensure_ascii=False, indent=1)
print(len(out), "items")
