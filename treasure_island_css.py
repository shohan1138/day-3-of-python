# treasure_island_css_fixed.py
import webbrowser
from pathlib import Path
import tempfile
import textwrap

def open_scene(filename: str, html: str):
    p = Path(tempfile.gettempdir()) / filename
    p.write_text(html, encoding="utf-8")
    webbrowser.open(p.as_uri())

# ---------------------- HTML scenes ----------------------

def hole_scene_html():
    html = textwrap.dedent("""
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Falling... GAME OVER</title>
      <meta name="viewport" content="width=device-width,initial-scale=1">
      <style>
        html,body{height:100%;margin:0;background:#071028;display:grid;place-items:center;color:#fff;font-family:system-ui;}
        .player{width:72px;height:120px;background:#f2d6c4;border-radius:8px;animation:fall 2s forwards;}
        @keyframes fall {0% { transform:translateY(0);}100% {transform:translateY(300px) scale(0.1); opacity:0;}}
      </style>
    </head>
    <body>
      <div class="player"></div>
      <script>
        // WebAudio synth for hole
        function playHoleSound(){
          const ctx = new (window.AudioContext || window.webkitAudioContext)();
          const o = ctx.createOscillator();
          const g = ctx.createGain();
          o.type='sine';
          o.frequency.setValueAtTime(420, ctx.currentTime);
          o.frequency.exponentialRampToValueAtTime(28, ctx.currentTime+1);
          g.gain.setValueAtTime(0.6, ctx.currentTime);
          g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime+1);
          o.connect(g);
          g.connect(ctx.destination);
          o.start();
          o.stop(ctx.currentTime+1);
        }
        window.addEventListener('load', playHoleSound);
      </script>
    </body>
    </html>
    """)
    return html

def trout_scene_html():
    splash_url = "https://upload.wikimedia.org/wikipedia/commons/8/83/Bathtub_water_splashes.ogg"
    html = textwrap.dedent("""
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Attacked by Trout</title></head>
    <body style="background:#093f53;color:#fff;font-family:system-ui;text-align:center;">
      <h1>GAME OVER — Attacked by trout!</h1>
      <audio id="sfx" src=""" + splash_url + """ autoplay></audio>
    </body>
    </html>
    """)
    return html

def flames_scene_html():
    fire_url = "https://upload.wikimedia.org/wikipedia/commons/8/80/Bones_breaking_wood_fire_ice_crackling.ogg"
    html = textwrap.dedent("""
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Burned by Fire</title></head>
    <body style="background:#1b0400;color:#fff;font-family:system-ui;text-align:center;">
      <h1>GAME OVER — Burned by fire!</h1>
      <audio id="sfx" src=""" + fire_url + """ autoplay></audio>
    </body>
    </html>
    """)
    return html

def beasts_scene_html():
    beast_url = "https://upload.wikimedia.org/wikipedia/commons/3/36/Monster_growls_2.ogg"
    html = textwrap.dedent("""
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Eaten by Beasts</title></head>
    <body style="background:#00110b;color:#fff;font-family:system-ui;text-align:center;">
      <h1>GAME OVER — Eaten by beasts!</h1>
      <audio id="sfx" src=""" + beast_url + """ autoplay></audio>
    </body>
    </html>
    """)
    return html

def treasure_scene_html():
    html = textwrap.dedent("""
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Treasure!</title></head>
    <body style="background:#87ceeb;color:#333;font-family:system-ui;text-align:center;">
      <h1>🎉 You found the treasure! Congratulations! 🎉</h1>
      <script>
        // short WebAudio jingle for treasure
        function playTreasureJingle(){
          const ctx = new (window.AudioContext || window.webkitAudioContext)();
          const now = ctx.currentTime;
          [880,1108,1320,1760].forEach((freq,i)=>{
            const o = ctx.createOscillator();
            const g = ctx.createGain();
            o.type='triangle';
            o.frequency.setValueAtTime(freq,now+i*0.18);
            g.gain.setValueAtTime(0.0001, now+i*0.18);
            g.gain.linearRampToValueAtTime(0.6, now+i*0.18+0.03);
            g.gain.exponentialRampToValueAtTime(0.001, now+i*0.18+0.18);
            o.connect(g);
            g.connect(ctx.destination);
            o.start(now+i*0.18);
            o.stop(now+i*0.18+0.2);
          });
        }
        window.addEventListener('load', playTreasureJingle);
      </script>
    </body>
    </html>
    """)
    return html

# ---------------------- Game logic ----------------------

def main():
    print("Welcome to the treasure finding application")
    print("Your mission is to find the treasure")
    door = input("Which door you want to follow? left or right: ").strip().lower()

    if door == 'right':
        print('You fall into a hole. GAME OVER!!')
        open_scene("ending_hole.html", hole_scene_html())
    elif door == 'left':
        wait = input("Do you want to swim or wait?: ").strip().lower()
        if wait == 'swim':
            print("You were attacked by trout and died. GAME OVER!!")
            open_scene("ending_trout.html", trout_scene_html())
        elif wait == 'wait':
            print("The water decreased and revealed three doors: Red, Yellow, Blue")
            door2 = input("Which door do you want to follow again?: ").strip().lower()
            if door2 == 'red':
                print("You were burned by fire. GAME OVER!!")
                open_scene("ending_flames.html", flames_scene_html())
            elif door2 == 'yellow':
                print("You have found the treasure. CONGRATULATIONS!")
                open_scene("ending_treasure.html", treasure_scene_html())
            elif door2 == 'blue':
                print("You were eaten by beasts. GAME OVER!!")
                open_scene("ending_beasts.html", beasts_scene_html())
            else:
                print("GAME OVER (invalid door)")
        else:
            print("GAME OVER (invalid action)")
    else:
        print("GAME OVER (invalid door)")

if __name__ == "__main__":
    main()
