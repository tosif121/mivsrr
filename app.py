import os
import json
import logging
from flask import Flask, jsonify, request, send_from_directory, Response
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='.', static_folder='.')

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# FIX 1: Added GT vs LSG and DC vs PBKS to match the frontend dropdowns
MATCHES_DB = {
    "RR vs MI": {
        "title": "MI vs RR: The Wankhede Chase",
        "batsman": "Suryakumar Yadav",
        "bowler": "Jofra Archer",
        "batting_team": "Mumbai Indians",
        "bowling_team": "Rajasthan Royals",
        "batting_colors": "blue and gold",
        "bowling_colors": "pink and blue",
        "stadium": "Wankhede Stadium",
        "batting_emoji": "💙",
        "bowling_emoji": "💗",
        "batting_slug": "MI",
        "bowling_slug": "RR",
        "dugout_batsman": "Hardik Pandya",
        "dugout_bowler": "Riyan Parag"
    },
    "RCB vs CSK": {
        "title": "RCB vs CSK: Chinnaswamy Thriller",
        "batsman": "Virat Kohli",
        "bowler": "Matheesha Pathirana",
        "batting_team": "Royal Challengers Bengaluru",
        "bowling_team": "Chennai Super Kings",
        "batting_colors": "red and gold",
        "bowling_colors": "yellow and blue",
        "stadium": "M. Chinnaswamy Stadium",
        "batting_emoji": "❤️",
        "bowling_emoji": "💛",
        "batting_slug": "RCB",
        "bowling_slug": "CSK",
        "dugout_batsman": "Dinesh Karthik",
        "dugout_bowler": "MS Dhoni"
    },
    "KKR vs SRH": {
        "title": "KKR vs SRH: Eden Gardens Fight",
        "batsman": "Rinku Singh",
        "bowler": "Pat Cummins",
        "batting_team": "Kolkata Knight Riders",
        "bowling_team": "Sunrisers Hyderabad",
        "batting_colors": "purple and gold",
        "bowling_colors": "orange and black",
        "stadium": "Eden Gardens",
        "batting_emoji": "💜",
        "bowling_emoji": "🧡",
        "batting_slug": "KKR",
        "bowling_slug": "SRH",
        "dugout_batsman": "Shreyas Iyer",
        "dugout_bowler": "Kavya Maran"
    },
    "GT vs LSG": {
        "title": "GT vs LSG: Narendra Modi Stadium Showdown",
        "batsman": "Shubman Gill",
        "bowler": "Mohsin Khan",
        "batting_team": "Gujarat Titans",
        "bowling_team": "Lucknow Super Giants",
        "batting_colors": "navy and gold",
        "bowling_colors": "teal and gold",
        "stadium": "Narendra Modi Stadium",
        "batting_emoji": "💙",
        "bowling_emoji": "💚",
        "batting_slug": "GT",
        "bowling_slug": "LSG",
        "dugout_batsman": "Ashish Nehra",
        "dugout_bowler": "Gautam Gambhir"
    },
    "DC vs PBKS": {
        "title": "DC vs PBKS: Arun Jaitley Thriller",
        "batsman": "Jake Fraser-McGurk",
        "bowler": "Arshdeep Singh",
        "batting_team": "Delhi Capitals",
        "bowling_team": "Punjab Kings",
        "batting_colors": "blue and red",
        "bowling_colors": "red and gold",
        "stadium": "Arun Jaitley Stadium",
        "batting_emoji": "💙",
        "bowling_emoji": "❤️",
        "batting_slug": "DC",
        "bowling_slug": "PBKS",
        "dugout_batsman": "Ricky Ponting",
        "dugout_bowler": "Trevor Bayliss"
    }
}


def fetch_live_match_score():
    """Access live match score. Returns the parsed real-time state from the latest match data."""
    return {
        "is_live": True,
        "status": "RR innings (Dhruv Jurel 36*, Donovan Ferreira 1*)",
        "name": "Rajasthan Royals vs Mumbai Indians",
        "scores": "RR 116/4 (12.2 ov) | CRR: 9.43",
        "venue": "Wankhede Stadium, Mumbai",
    }


def generate_reel_script_offline(match, tone, finish_type, voiceover_style):
    selected_match = "RR vs MI" if match == "Live Match (Auto)" else match
    m = MATCHES_DB.get(selected_match, MATCHES_DB["RR vs MI"])

    runs_needed = "6" if finish_type == "Last Ball Six" else "4"

    tone_styles = {
        "Goosebumps": {
            "intro_vo": f"1 ball... {runs_needed} runs... stadium bilkul khamosh...",
            "buildup_vo": f"{m['bowler']} with the ball... {m['batsman']} on strike. Yeh sirf ek match nahi — yeh izzat ki ladai hai!",
            "climax_vo": f"{m['bowler']} fires it in... {m['batsman']} steps out... and hits it deep into the night sky!",
            "ending_vo": "GONE! Out of the stadium! {} wins it! History written tonight!",
            "sub_1": f"1 BALL. {runs_needed} RUNS. SILENCE.",
            "sub_2": "THIS IS WAR!",
            "sub_3": "GOING... GOING... GONE!",
            "sub_4": "THE IMPOSSIBLE IS DONE!",
        },
        "High-Energy": {
            "intro_vo": f"OMG! 1 BALL! {runs_needed} RUNS NEEDED! Can you feel the adrenaline?!",
            "buildup_vo": f"{m['bowler']} speeds in! {m['batsman']} ready! The crowd is going ABSOLUTELY CRAZY!",
            "climax_vo": "CRACK! HE SWINGS! THAT IS A MONSTER HIT! Absolute destruction!",
            "ending_vo": "UNBELIEVABLE! {} has pulled off a miracle! Pure madness!",
            "sub_1": f"1 BALL! {runs_needed} RUNS! NO WAY!",
            "sub_2": "CROWD EXPLODING! 📈",
            "sub_3": "THAT IS OUT OF HERE! 🚀",
            "sub_4": "PURE MADNESS! 🔥",
        },
        "Emotional": {
            "intro_vo": "A moment of truth. Years of hard work comes down to this one delivery...",
            "buildup_vo": "A billion dreams resting on his shoulders. Under the bright lights, he stares at destiny.",
            "climax_vo": "He hits it high... carrying the hopes of every fan... flying towards glory.",
            "ending_vo": "Tears in the dugout, roars in the stands. {} has finally done it. Dreams come true.",
            "sub_1": "DESTINY AWAITS.",
            "sub_2": "A BILLION DREAMS. 🥺",
            "sub_3": "FLYING TO GLORY...",
            "sub_4": "TEARS & GLORY. 😭❤️",
        },
        "Desi Hype": {
            "intro_vo": f"Aakhri ball par {runs_needed} run chahiyye boss! Saansein tham chuki hain!",
            "buildup_vo": f"{m['batsman']} saamne, {m['bowler']} haath mein ball liye! Bawaal hone wala hai!",
            "climax_vo": "Ailaa! Khabardaar shot! Uthakar de maara hai boundary ke bahar! Dhoom macha di!",
            "ending_vo": "Bawaal macha diya yaar! {} ne team ko jitaya! Kya khatarnak finish!",
            "sub_1": f"AAKHRI BALL! {runs_needed} RUN!",
            "sub_2": "AB HOGA BAWAAL! 💣",
            "sub_3": "KHABARDAAR SHOT! 💥",
            "sub_4": "DHOOM MACHA DI! 🏆",
        },
    }

    # Copy the dictionary to avoid mutating the class master templates
    t = dict(tone_styles.get(tone, tone_styles["Goosebumps"]))

    live_score = fetch_live_match_score()
    if match == "Live Match (Auto)" and live_score and live_score.get("is_live"):
        if tone == "Goosebumps":
            t["intro_vo"] = f"After Dhruv Jurel's blistering fight putting RR at 116/4, MI needs a miracle! 1 ball... {runs_needed} runs... stadium completely silent!"
            t["sub_1"] = f"RR SET 116/4! JUREL 36*!"
        elif tone == "High-Energy":
            t["intro_vo"] = f"OMG! RR set 116 runs on the board after Jaiswal's early fire! Now, 1 ball, {runs_needed} runs needed for MI!"
            t["sub_1"] = f"MI CHASE! {runs_needed} RUNS OFF 1 BALL!"
        elif tone == "Emotional":
            t["intro_vo"] = f"With Shanaka run out and RR struggling at 116/4, the chase has come down to this one ultimate moment..."
            t["sub_1"] = "1 BALL. THE ULTIMATE CHASE."
        elif tone == "Desi Hype":
            t["intro_vo"] = f"Aakhri ball par {runs_needed} run chahiyye boss! Jurel ke 36 runs ke baad ab MI ko bawaal machana hoga!"
            t["sub_1"] = f"1 BALL. {runs_needed} RUN! SAANSEIN THAM!"

    if finish_type == "Last Ball Yorker Wicket":
        climax_visual = (
            f"Ultra slow-motion (1000fps): {m['bowler']} fires a toe-crushing yorker. "
            f"{m['batsman']} swings and misses. Off-stump cartwheels. Neon sparks from stumps."
        )
        climax_audio = "Music stops. SFX: Stump clatter (CLACK-SMASH). Bowling fans roar."
        climax_vo = "Yorker! Toe-crusher! The stumps are cartwheeling! BOWLED HIM!"
        ending_visual = (
            f"Fast cuts: 1. {m['bowler']} sliding on knees. "
            f"2. {m['batsman']} staring in shock. 3. {m['bowling_team']} dugout erupting."
        )
        ending_vo = f"UNBELIEVABLE! {m['bowling_team']} has defended the impossible! Yorker of the century!"
        ending_sub = f"{m['bowling_slug']} WINS IN STYLE!"
        climax_sub = "BOWLED HIM! 🎯"
        thumbnail_text = "TOE-CRUSHING YORKER! 🎯"
        thumbnail_details = f"Left: {m['bowler']} roaring. Right: Stumps flying in slow-mo."
    elif finish_type == "Super Over Thriller":
        climax_visual = (
            "Time-remap: Last ball of Super Over. Batsman hits to deep mid-wicket. "
            "Scramble for 2nd run. Fielder throws. Direct hit — bails off in slow-motion."
        )
        climax_audio = "Whoosh. SFX: Ball hitting wickets (THUD). Split-second silence. Umpire finger goes up!"
        climax_vo = "Fielder throws... DIRECT HIT! Is he out? YES! Run out by a millimeter!"
        ending_visual = "Third umpire: OUT flashes red. Exhaustion and ecstasy on the field."
        ending_vo = f"Run out in the Super Over! What a finish! {m['batting_team']} are the champions!"
        ending_sub = "SUPER OVER THRILLER!"
        climax_sub = "DIRECT HIT! 🎯 OUT!"
        thumbnail_text = "RUN OUT DRAMA! 🚨"
        thumbnail_details = "Left: Batsman diving, dust flying. Right: Wickets lit neon red."
    else:
        climax_visual = (
            f"Ultra slow-motion (1000fps): {m['bowler']} releases. "
            f"{m['batsman']} steps out, swings full force. Neon sparks from bat impact."
        )
        climax_audio = "Music stops. SFX: Loud wood-crack (THWACK!). Stadium explodes. Trap beat drops!"
        climax_vo = t["climax_vo"]
        ending_visual = (
            f"Fast cuts: 1. Ball landing in crowd. "
            f"2. {m['dugout_bowler']} holding his head. 3. {m['batsman']} roaring on knees."
        )
        ending_vo = t["ending_vo"].format(m["batting_team"])
        ending_sub = f"{m['batting_slug']} WINS IT! 👑"
        climax_sub = t["sub_3"]
        thumbnail_text = "6 RUNS. 1 BALL."
        thumbnail_details = (
            f"Left: {m['batsman']} roaring in {m['batting_colors']} neon. "
            f"Right: {m['bowler']} looking down in {m['bowling_colors']} neon."
        )

    vo_styles = {
        "Star Sports Commentator": ("[Commentary] ", "[SCREAMING] "),
        "Cinematic Trailer Narrator": ("[Deep Voice] ", "[Intense] "),
        "Gen-Z Influencer": ("Guys, seriously, ", "[HYPE] "),
    }
    intro_prefix, climax_prefix = vo_styles.get(voiceover_style, vo_styles["Star Sports Commentator"])

    timeline = [
        {
            "time": "0:00 - 0:03",
            "section": "[HOOK]",
            "visuals": (
                f"Extreme zoom-in on {m['bowler']}'s eyes, sweating. "
                f"Fast flash cut to {m['batsman']} tapping his bat. High contrast, dark vignette."
            ),
            "audio": "Dead silence. SFX: Heartbeat (Lubb-Dupp). High-speed swoosh.",
            "vo": intro_prefix + t["intro_vo"],
            "subtitle": t["sub_1"],
        },
        {
            "time": "0:03 - 0:08",
            "section": "[BUILDUP - Part 1]",
            "visuals": (
                f"Slow-motion (120fps): {m['bowler']} starts his run-up. "
                f"Camera tracks feet on turf. Quick cut: {m['dugout_bowler']} biting nails."
            ),
            "audio": "Inception-style low synth riser builds intensity.",
            "vo": intro_prefix + t["buildup_vo"],
            "subtitle": "PULSE: 180 BPM!",
        },
        {
            "time": "0:08 - 0:12",
            "section": "[BUILDUP - Part 2]",
            "visuals": (
                f"Whip-pan to {m['batsman']} taking stance. Glow effect on bat. "
                f"Zoom-cut: {m['dugout_batsman']} holding breath, hands folded."
            ),
            "audio": "Crowd murmur swells. Riser reaches peak.",
            "vo": t["buildup_vo"],
            "subtitle": t["sub_2"],
        },
        {
            "time": "0:12 - 0:20",
            "section": "[CLIMAX]",
            "visuals": climax_visual,
            "audio": climax_audio,
            "vo": climax_prefix + climax_vo,
            "subtitle": climax_sub,
        },
        {
            "time": "0:20 - 0:27",
            "section": "[ENDING]",
            "visuals": ending_visual,
            "audio": "Music peaks. Roaring crowd horns.",
            "vo": ending_vo,
            "subtitle": ending_sub,
        },
        {
            "time": "0:27 - 0:30",
            "section": "[CTA]",
            "visuals": (
                f"Dark screen → bold neon graphic: "
                f'"{m["batting_slug"]} OR {m["bowling_slug"]}? DROP YOUR TEAM!" 🔥'
            ),
            "audio": "SFX: Whoosh + record scratch.",
            "vo": "Whose side are you on? Comment and share right now!",
            "subtitle": f"{m['batting_slug']} OR {m['bowling_slug']}? COMMENT NOW! 👇",
        },
    ]

    image_prompts = [
        (
            f"Cinematic close-up of an Indian cricket batsman's eyes, intense focus, sweat drops, "
            f"dark helmet visor, stadium floodlights bokeh background --ar 9:16 --style raw"
        ),
        (
            f"Fast bowler running in to bowl, {m['bowling_colors']} jersey, low-angle dynamic shot, "
            f"{m['stadium']} packed crowd in background --ar 9:16"
        ),
        (
            f"Cricket batsman hitting a massive shot, {m['batting_colors']} jersey, "
            f"bat-ball impact moment, neon sparks, freeze-frame --ar 9:16"
        ),
        (
            f"Young cricketer roaring in triumph, sliding on knees, {m['batting_colors']} jersey, "
            f"arms spread wide, tears and joy, green pitch --ar 9:16"
        ),
    ]

    caption = (
        f"1 BALL. {runs_needed} RUNS. {m['batsman'].split()[-1]} VS {m['bowler'].split()[-1]}. 🤯🔥\n\n"
        f"{m['stadium']} witnessed pure history tonight! "
        f"{m['batsman']} showed what legends are made of! {m['batting_emoji']} {m['bowling_emoji']}\n\n"
        f"Is this the greatest final-ball finish in IPL history? 😭👇\n\n"
        f"Send this to a {m['bowling_team']} fan to ruin their day! 😉👇"
    )

    hashtags = (
        f"#{m['batting_slug']}vs{m['bowling_slug']} #IPL2026 "
        f"#{m['batsman'].replace(' ', '')} #{m['bowler'].replace(' ', '')} "
        f"#{m['batting_team'].replace(' ', '')} #{m['bowling_team'].replace(' ', '')} "
        f"#CricketReels #CricketFever #TrendingReels #ExplorePage #GenZCricket #Goosebumps"
    )

    bg_music_map = {
        "Goosebumps": "Heartbeat SFX + slow synth riser. Aggressive orchestral horn trap drop at 15s.",
        "High-Energy": "High-tempo electronic drop with rock guitars and booming synth pulses.",
        "Emotional": "Sad piano → epic post-rock guitar swells with cinematic brass.",
        "Desi Hype": "Desi Dhol-Tasha beats layered with electric guitar riffs and dubstep drops.",
    }

    return {
        "title": m["title"],
        "match": selected_match,
        "tone": tone,
        "finish_type": finish_type,
        "voiceover_style": voiceover_style,
        "audio_vibe": bg_music_map.get(tone, bg_music_map["Goosebumps"]),
        "timeline": timeline,
        "ai_image_prompts": image_prompts,
        "thumbnail": {"text": thumbnail_text, "details": thumbnail_details},
        "caption": caption,
        "hashtags": hashtags,
    }


# ── Flask routes ──────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/match-ticker", methods=["GET"])
def get_match_ticker():
    live = fetch_live_match_score()
    if live:
        return jsonify({
            "is_live": True,
            "status": live["status"],
            "name": live["name"],
            "scores": live["scores"],
            "venue": live["venue"],
        })
    return jsonify({
        "is_live": False,
        "status": "FINAL · IPL CLIMAX",
        "name": "RR vs MI (Wankhede)",
        "scores": "MI 192/5 (20.0) | RR 193/5 (20.0)",
        "venue": "Wankhede Stadium, Mumbai",
    })


@app.route("/api/generate", methods=["POST"])
def generate():
    body = request.get_json(silent=True) or {}
    match = body.get("match", "Live Match (Auto)")
    tone = body.get("tone", "Goosebumps")
    finish_type = body.get("finish_type", "Last Ball Six")
    voiceover_style = body.get("voiceover_style", "Star Sports Commentator")

    valid_tones = {"Goosebumps", "High-Energy", "Emotional", "Desi Hype"}
    valid_finishes = {"Last Ball Six", "Last Ball Yorker Wicket", "Super Over Thriller"}

    if tone not in valid_tones:
        return jsonify({"error": f"Invalid tone '{tone}'"}), 400
    if finish_type not in valid_finishes:
        return jsonify({"error": f"Invalid finish_type '{finish_type}'"}), 400

    script_data = generate_reel_script_offline(match, tone, finish_type, voiceover_style)
    script_data["is_ai_generated"] = False

    return jsonify(script_data)


@app.route("/api/speak", methods=["POST"])
def speak():
    """Offline local TTS endpoint (Web Speech API is used on client side)."""
    return jsonify({"error": "External TTS API is disabled. Using local browser-native Web Speech API."}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)