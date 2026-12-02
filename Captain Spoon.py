
import os
import json
import random
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

# --------------------------------
# CAPTAIN SPOON - FREE EDITION
# --------------------------------

# Only post at 18:00 Belgian time.
now = datetime.now(ZoneInfo("Europe/Brussels"))

if now.hour != 18 and os.getenv("FORCE_POST") != "true":
    print("Not 18:00 in Belgium. No post today.")
    raise SystemExit(0)

# 100 original jokes and silly quotes.
JOKES = [
    "I tried to be normal once. Worst two minutes of my life.",
    "My brain has too many tabs open and one of them is playing music.",
    "I am not lazy. I am on energy-saving mode.",
    "The early bird gets the worm, but the second mouse gets the cheese.",
    "I put the 'pro' in procrastination.",
    "My bed and I are perfect for each other, but my alarm clock keeps trying to break us up.",
    "If at first you don't succeed, redefine success.",
    "I have a photographic memory. Unfortunately, the lens cap is on.",
    "Common sense is like a software update. Some people keep clicking remind me later.",
    "I asked the mirror for advice. It reflected on the matter.",
    "My wallet is like an onion. Opening it makes me cry.",
    "I don't need a hairdresser. My pillow gives me a new hairstyle every morning.",
    "The secret to confidence is pretending your Wi-Fi is always connected.",
    "I started a band called 1023MB. We haven't got a gig yet.",
    "I told my computer I needed a break. It said no problem and crashed.",
    "I used to be indecisive. Now I'm not so sure.",
    "My favourite exercise is a cross between a lunge and a crunch. I call it lunch.",
    "I am reading a book about anti-gravity. It is impossible to put down.",
    "The future is bright. Someone forgot to turn off the high beams.",
    "I don't have a bucket list. I have a spreadsheet of mild disappointments.",
    "Some people bring joy wherever they go. Others whenever they go.",
    "I asked my dog what's two minus two. He said nothing.",
    "I would tell you a construction joke, but I'm still working on it.",
    "My plants are thriving. They have no idea I am responsible for them.",
    "I have a joke about paper, but it's tearable.",
    "I tried to catch fog yesterday. Mist.",
    "The calendar's days are numbered.",
    "I used to hate facial hair, but then it grew on me.",
    "I told a joke about a roof. It went over everyone's head.",
    "I am great at multitasking. I can waste time, be unproductive and procrastinate all at once.",
    "My room isn't messy. It's an interactive museum of my decisions.",
    "I don't rise and shine. I caffeinate and hope.",
    "A balanced diet means a biscuit in each hand.",
    "I tried to organise a hide-and-seek tournament, but good players are hard to find.",
    "My phone battery lasts longer than my motivation.",
    "I don't trust stairs. They're always up to something.",
    "I wanted to be a baker, but I couldn't make enough dough.",
    "The problem with time travel jokes is that people don't like them in the present.",
    "I named my Wi-Fi Titanic. It keeps sinking.",
    "I told my suitcase there would be no holiday this year. Now I'm dealing with emotional baggage.",
    "A boiled egg every morning is hard to beat.",
    "I have a joke about chemistry, but I don't think it will get a reaction.",
    "I bought a ceiling fan. Complete waste of money. He just stands there applauding the ceiling.",
    "I tried to write a joke about electricity. It was shocking.",
    "My schedule is like a haunted house. Nothing happens when expected.",
    "I asked a librarian if books about paranoia were available. She whispered, 'They're right behind you.'",
    "I don't need a map. I have a strong sense of wrong direction.",
    "My hobbies include starting hobbies.",
    "I tried to make a belt out of watches. It was a waist of time.",
    "The moon is always there for me. Very distant, but supportive.",
    "I made a pencil with two erasers. It was pointless.",
    "I have a joke about infinity. It never ends.",
    "I told my fridge a secret. It kept it cool.",
    "The internet is full of information. Most of it is people arguing about sandwiches.",
    "I asked a cloud for advice. It said to go with the flow.",
    "My favourite sport is competitive napping.",
    "I don't make mistakes. I create unexpected features.",
    "My alarm clock and I are in a toxic relationship.",
    "I tried to learn patience, but the course took too long.",
    "I have a PhD in opening the fridge and forgetting why.",
    "If life gives you lemons, check whether you ordered oranges.",
    "My brain has entered airplane mode.",
    "I am not arguing. I am just explaining why I am technically correct.",
    "The best way to remember your password is to forget it immediately.",
    "I tried to become a morning person. The morning declined.",
    "I asked a spoon what its purpose was. It said it was stirring up trouble.",
    "A spoon walks into a bar. The bartender says, 'We don't serve cutlery.'",
    "I am the CEO of doing things tomorrow.",
    "My motivation is currently buffering.",
    "I don't snore. I dream I'm a motorcycle.",
    "I tried to make a joke about time. You didn't get it in time.",
    "I told my shoes a joke. They were tongue-tied.",
    "I put my phone on silent. Now it won't tell me anything.",
    "My computer has a good sense of humour. It keeps sending me error messages.",
    "I tried to build a time machine, but I ran out of time.",
    "I have a joke about pizza, but it's too cheesy.",
    "The vacuum cleaner is the most successful member of my family. It really sucks up the work.",
    "I asked the ocean for a high five. It waved.",
    "My life is like a group project: confusing and somehow I'm doing all the work.",
    "I tried to make a joke about a broken pencil. There was no point.",
    "My brain is a browser with 47 tabs and no idea where the sound is coming from.",
    "I don't need therapy. I need a snack and a firmware update.",
    "I wanted to tell a joke about a boomerang, but it'll come back to me.",
    "My plants told me to leaf them alone.",
    "I have a joke about a staircase, but it's a step too far.",
    "I don't chase dreams. I walk slowly and hope they catch up.",
    "My favourite kind of music is anything that doesn't require me to choose.",
    "I tried to make a joke about glue, but I got stuck.",
    "I asked my calculator if it was happy. It said it could count on me.",
    "I have a joke about a broken clock. It's right twice a day.",
    "I started a diet of only clocks. It's time-consuming.",
    "I don't have an attitude problem. You have a perception problem.",
    "My future is so bright I need to update my graphics drivers.",
    "I tried to make a joke about a battery. It had no charge.",
    "I told my chair a secret. It kept me seated.",
    "I am not lost. I'm exploring the wrong coordinates.",
    "My brain is sponsored by random thoughts.",
    "A spoon a day keeps the soup away.",
    "Captain Spoon's wisdom is free. Understanding it costs extra.",
    "Never trust a spoon with a secret. It always stirs things up.",
    "I tried to become a legend, but the tutorial was too long.",
    "If you can't convince them, confuse them with a spoon.",
    "The spoon is mightier than the fork. It has a deeper understanding.",
    "I have achieved inner peace. It was in the last place I looked.",
    "Today's plan: survive, hydrate, and avoid unnecessary side quests.",
    "Remember: even a broken clock is right twice a day. You're doing great.",
    "My brain just sent me a meeting invite. I declined.",
    "I don't make the rules. I barely understand the menu.",
    "Somewhere, a potato believes in you.",
    "I asked the universe for a sign. It sent a loading icon.",
    "Be like a spoon: stay rounded, stay useful, and never get forked.",
    "I tried to be mysterious, but I accidentally explained everything.",
    "The secret ingredient is always questionable decision-making."
]

HISTORY_FILE = "recent_quotes.json"

# Load previously posted jokes
try:
    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    history = []

# Choose a joke that wasn't used recently
available = [j for j in JOKES if j not in history]

if not available:
    history = []
    available = JOKES.copy()

quote = random.choice(available)

# Remember the last 30
history.append(quote)
history = history[-30:]

with open(HISTORY_FILE, "w", encoding="utf-8") as file:
    json.dump(history, file, ensure_ascii=False, indent=2)

# Create the Discord embed
payload = {
    "username": "Captain Spoon",
    "embeds": [
        {
            "title": "🥄 DAILY SPOON WISDOM",
            "description": f"**{quote}**\n\n— Captain Spoon 🥄",
            "color": 16753920,
            "footer": {
                "text": "Wisdom level: questionably high."
            }
        }
    ]
}

webhook = os.environ.get("DISCORD_WEBHOOK_URL")

if not webhook:
    raise RuntimeError("Missing Discord webhook secret.")

request = urllib.request.Request(
    webhook,
    data=json.dumps(payload).encode("utf-8"),
    headers={
    "Content-Type": "application/json",
    "User-Agent": "CaptainSpoon/1.0"
}
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=20) as result:
        print("Captain Spoon successfully posted!")

except urllib.error.HTTPError as error:
    print("Discord error:", error.code)
    print("Discord response:", error.read().decode("utf-8"))
    raise
    print("HTTP status:", result.status)
    print("Quote:", quote)
