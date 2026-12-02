
import os
import json
import random
import urllib.request
import urllib.error
from datetime import datetime
from zoneinfo import ZoneInfo

# =====================================
# CAPTAIN SPOON - DAILY JOKE BOT
# =====================================

WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")
HISTORY_FILE = "recent_quotes.json"

if not WEBHOOK_URL:
    raise SystemExit("ERROR: Discord webhook secret is missing!")

# Only post at 18:00 Belgian time.
now = datetime.now(ZoneInfo("Europe/Brussels"))

if now.hour != 18 and os.getenv("FORCE_POST") != "true":
    print("Not 18:00 in Belgium. Skipping today's post.")
    raise SystemExit(0)

# =====================================
# JOKE COLLECTION
# =====================================

JOKES = [
    "Why don't skeletons fight? They don't have the guts.",
    "I told my computer I needed a break. It froze.",
    "Why did the bicycle fall over? It was two-tired.",
    "I used to hate facial hair, but then it grew on me.",
    "What do you call fake spaghetti? An impasta.",
    "Why was the maths book sad? Too many problems.",
    "I only know 25 letters of the alphabet. I don't know Y.",
    "What do you call a sleeping dinosaur? A dino-snore.",
    "Why did the scarecrow win an award? He was outstanding in his field.",
    "What is a computer's favourite snack? Microchips.",
    "I asked my dog what's two minus two. He said nothing.",
    "Why can't you trust stairs? They're always up to something.",
    "What do you call cheese that isn't yours? Nacho cheese.",
    "I used to be a baker, but I couldn't make enough dough.",
    "Why did the tomato blush? It saw the salad dressing.",
    "What do you call a fish with no eyes? Fsh.",
    "Why did the golfer bring two pairs of trousers? In case he got a hole in one.",
    "What do clouds wear? Thunderwear.",
    "I tried to catch fog yesterday. Mist.",
    "Why was the computer cold? It left its Windows open.",
    "What do you call a bear with no teeth? A gummy bear.",
    "Why did the coffee call the police? It got mugged.",
    "What did one wall say to the other? I'll meet you at the corner.",
    "Why don't eggs tell jokes? They might crack up.",
    "What is orange and sounds like a parrot? A carrot.",
    "I wondered why the ball was getting bigger. Then it hit me.",
    "Why are ghosts bad liars? You can see right through them.",
    "What do you call a pile of cats? A meowtain.",
    "Why did the phone wear glasses? It lost its contacts.",
    "What did the ocean say to the beach? Nothing, it just waved.",
    "Why was six afraid of seven? Because seven eight nine.",
    "What do you call a factory that makes okay products? A satisfactory.",
    "I made a pencil with two erasers. It was pointless.",
    "Why did the banana go to the doctor? It wasn't peeling well.",
    "What do you call a boomerang that doesn't come back? A stick.",
    "Why did the music teacher need a ladder? To reach the high notes.",
    "What is a skeleton's favourite instrument? The trom-bone.",
    "Why did the cookie go to the hospital? It felt crumby.",
    "What do you call a lazy kangaroo? A pouch potato.",
    "Why was the broom late? It swept in.",
    "I bought a boat because it was on sail.",
    "Why don't oysters donate to charity? They're shellfish.",
    "What did the zero say to the eight? Nice belt!",
    "Why did the student eat their homework? The teacher said it was a piece of cake.",
    "What do you call a cow with no legs? Ground beef.",
    "Why did the computer go to the doctor? It had a virus.",
    "What kind of tree fits in your hand? A palm tree.",
    "Why was the stadium so cool? It was full of fans.",
    "What do you call a nervous javelin thrower? Shakespeare.",
    "Why did the duck get a job? To pay for its bills."
]

# =====================================
# LOAD RECENT JOKES
# =====================================

try:
    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    history = []

available_jokes = [joke for joke in JOKES if joke not in history]

if not available_jokes:
    history = []
    available_jokes = JOKES.copy()

joke = random.choice(available_jokes)

# =====================================
# CREATE DISCORD MESSAGE
# =====================================

payload = {
    "username": "Captain Spoon",
    "embeds": [
        {
            "title": "🥄 DAILY SPOON WISDOM",
            "description": f"**{joke}**\n\n— Captain Spoon",
            "color": 15844367,
            "footer": {
                "text": "Wisdom level: questionably high."
            }
        }
    ]
}

data = json.dumps(payload).encode("utf-8")

request = urllib.request.Request(
    WEBHOOK_URL,
    data=data,
    headers={
        "Content-Type": "application/json",
        "User-Agent": "CaptainSpoon/1.0"
    },
    method="POST"
)

# =====================================
# SEND MESSAGE
# =====================================

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        print("Captain Spoon successfully posted!")
        print("HTTP status:", response.status)
        print("Joke:", joke)

except urllib.error.HTTPError as error:
    print("Discord rejected the request.")
    print("HTTP status:", error.code)
    print("Response:", error.read().decode("utf-8"))
    raise

except urllib.error.URLError as error:
    print("Could not connect to Discord:", error)
    raise

# =====================================
# SAVE JOKE HISTORY
# =====================================

history.append(joke)
history = history[-30:]

with open(HISTORY_FILE, "w", encoding="utf-8") as file:
    json.dump(history, file, indent=4, ensure_ascii=False)

print("Joke history saved.")
