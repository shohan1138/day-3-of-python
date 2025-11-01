import webbrowser

# Text-based treasure hunt intro
print("welcome to the treasure finding application")
print("your mission is to find the treasure")

def show_scene(title, message, bg_color, extra_css=""):
    html = f"""
    <!doctype html>
    <html lang=\"en\">
    <head>
    <meta charset=\"utf-8\" />
    <title>{title}</title>
    <style>
      body{{margin:0;display:grid;place-items:center;height:100vh;
           background:{bg_color};color:white;font-family:sans-serif;text-align:center;}}
      h1{{font-size:2.2em;margin-bottom:0.4em;}}
      p{{font-size:1.2em;}}
      {extra_css}
    </style>
    </head>
    <body>
      <h1>{title}</h1>
      <p>{message}</p>
    </body>
    </html>
    """
    path = "treasure_scene.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    webbrowser.open(path)

door=input("Which door you want to follow? left or right:").lower()

if door=='right':
    print('You fall into a hole. GAME OVER!!')
    show_scene("GAME OVER!!", "You fell into a deep hole...", "#2b2b2b")
elif door=='left':
    wait=input("Do you want to swim or wait?:").lower()
    if wait=='swim':
        print("You were attacked by trout and died. GAME OVER!!")
        show_scene("GAME OVER!!", "The hungry trout dragged you under...", "#004466")
    elif wait=='wait':
        print("The water decreased and revealed three doors: Red, Yellow, Blue")
        door_2=input("Which door do you want to follow again?:").lower()
        if door_2=='red':
            print("You were burned by fire. GAME OVER!!")
            show_scene("GAME OVER!!", "The flames consumed everything...", "#8B0000")
        elif door_2=='yellow':
            print("You have found the treasure. CONGRATULATIONS!")

            # --- Treasure Island scene ---
            html = """
            <!doctype html>
            <html lang=\"en\">
            <head>
            <meta charset=\"utf-8\" />
            <title>Treasure Island</title>
            <style>
              body{margin:0;background:linear-gradient(#9ad0ff,#87ceeb 40%,#fff);overflow:hidden;display:grid;place-items:center;height:100vh;font-family:sans-serif;}
              .sun{position:absolute;right:10%;top:6%;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 30% 30%, #fff4b8,#ffb23a);box-shadow:0 0 50px rgba(255,200,80,0.5);}
              .sea{position:absolute;left:0;right:0;bottom:0;height:40%;background:linear-gradient(#4fb0ff,#1e90ff);}
              .island{position:absolute;bottom:15%;left:50%;transform:translateX(-50%);width:300px;height:120px;background:radial-gradient(circle at 50% 30%,#fff9ea,#f4d7a7);border-radius:50%/40%;box-shadow:0 10px 40px rgba(0,0,0,0.3)}
              .palm{position:absolute;bottom:35%;left:40%;width:20px;height:100px;background:#8b5a2b;border-radius:10px;}
              .leaf{position:absolute;width:120px;height:30px;border-radius:60px 10px;background:linear-gradient(#2e8b57,#16663e);}
              .leaf1{transform:rotate(-20deg) translate(-90px,10px);}
              .leaf2{transform:rotate(10deg) translate(-60px,-20px);}
              .chest{position:absolute;bottom:20%;right:25%;width:100px;height:70px;background:#6b3f1a;border-radius:8px;box-shadow:0 8px 20px rgba(0,0,0,0.4)}
              .chest::before{content:'';position:absolute;top:-30px;left:5px;width:90px;height:40px;background:#a7692b;border-radius:8px;transform:rotate(-10deg);}
              h1{position:absolute;top:10%;left:50%;transform:translateX(-50%);color:#2b3a4a;background:rgba(255,255,255,0.6);padding:10px 20px;border-radius:20px;}
            </style>
            </head>
            <body>
            <div class='sun'></div>
            <div class='sea'></div>
            <div class='island'></div>
            <div class='palm'>
              <div class='leaf leaf1'></div>
              <div class='leaf leaf2'></div>
            </div>
            <div class='chest'></div>
            <h1>🏝️ You Found the Treasure!</h1>
            </body>
            </html>
            """

            path = "treasure_island.html"
            with open(path,"w",encoding="utf-8") as f:
                f.write(html)
            webbrowser.open(path)

        elif door_2=='blue':
            print("You were eaten by beasts. GAME OVER!!")
            show_scene("GAME OVER!!", "The beasts were faster than you...", "#001a00")
        else:
            print("GAME OVER!!")
            show_scene("GAME OVER!!", "You hesitated too long...", "#333333")
    else:
        print("GAME OVER!!")
        show_scene("GAME OVER!!", "Wrong choice sealed your fate...", "#444444")
else:
    print("GAME OVER!!")
    show_scene("GAME OVER!!", "The darkness swallowed you...", "#111111")