print("The year is 2067, and chatgpt finally crashed out..")
print("Your in your school when suddenly Sam Altan and his microbots break into the school cafetrai!")
print("You and your friend Jimbob are eating lunch when suddenly... the invasion begins...")
print("Mission: Find the exit and leave the school before chatgpt takes it's revenge.")
print()

health = 100;
stamina = 100;
karma = 0;
helmet = False;
scene = "cafeteria"
def chose_run():
    global stamina, karma, health, scene
    print("You decide to run away and leave your friend Jimbob behind...")
    print("Jimbob will remember that...")
    print()
    stamina = 100
    karma = karma - 50
    print("Your at the cafeteria exit, Sam Altman is rapidly approaching!")
    scene = "junction"

def left():
    global stamina, karma, health, scene
    print("Theres a crowd of students rushing to escape! And their bogging you down!")
    print("Chatgpt is rapidly approaching from behid..")
    print()
    print("You can either play dead or escape Chatgpt by running to the stairs")
    scene = "crowd"

def stairs():
    global stamina, karma, health, scene
    print("You run up the stairs, pacing for your life.")
    print("You reach the 2nd floor, but your not free yet.")
    print()
    print("The chatbot rapidly ascends the stairs, quickly cathing up.")
    print()
    print("You can either try to kick him back down, or run.")
    scene = "top of stairs"

def ranAndDidntKick():
    global scene, stamina, health, karma
    print("You continue pacing forward, you hear his footsteps behind you.")
    print("You go right into the hallway")
    stamina = stamina - 5
    scene = "hallway with chase"

def continue_the_pace():
    global scene, stamina, health, karma
    print("Your spidey senses are tingling.. ")
    print("You can feel the metal footsteps of the robot march through the corridor")
    print()
    print("You dont wait up, you continue the pace")
    print("You hit a dead end.")
    print()
    print("In front of you is a window, with bushes down below.")
    print("Theres no way back... he stands at the entrance of the hallway")
    print()
    print("You have no choice but to jump and pray that you survive the fall by landing in the bushes")
    scene = "its jump time"

def rest():
    global scene, stamina, health, karma
    print("You decide to take a breather to recover from your previous adventures")
    print("Your breath is ragged, you feel your lungs burning as the lactic acid in your legs starts to settle.")
    print()
    print("Out of seemingly nowhere, a different chabot ambushes you from your rear, launching you into the air.")
    print("You crash through the window, is this the end?")
    print("....")
    print("....")
    print("....")
    print("....")
    scene = "literally yeeted outta the window lol"

def kick():
    global stamina, karma, health, scene
    stamina = stamina -20
    print("He grabs ahold of your leg.")
    print()
    print("You cant break free.")
    print("He thrashes you back on the down with great force.")
    print("Within the flash of a second, his arm comes swinging down near your jugular.")
    print()
    print("You can either dodge to the side or parry him.")
    scene = "on back"

def parryJugularShot():
    global stamina, health, karma, scene
    print("You make a desperate attempt to block it's shot towards your jugular")
    print()
    print("You save yourself from certain death, but the metal clashes with your hands, severly injuring you")
    print()
    print("The bot is stunned, you push him off an run for it")
    print()
    print("You turn right into the hallway, with the bot still chasing after you")
    stamina = stamina - 8
    health = health - 35
    scene = "hallway with chase"

def dodge():
    global stamina, karma, health, scene
    print("You manage to get out of the way in the nick of time.")
    print("But hes still after you.")
    print()
    print("Do you hold your ground and fight or run?")
    scene = "dodged"

def hold_your_ground():
    global scene, stamina, health, karma
    print("Your in the clinch.")
    print("Your options are limited.")
    stamina = stamina - 20
    health = health - 5
    print("You feel your legs starting to give out.")
    print("You notice a loose wire near the side of his abdomen.")
    print()
    print("It flashes, it has power running through it.")
    print("You can pull the wire to perhaps cause a short-circuit, or continue holding him off.")
    scene = "potential wire pull"

def run_after_dodge():
    global scene, stamina
    print("You make the sensible choice, not taking any risks")
    print()
    print("You make a sharp right turn into the hallway")
    print("Its still close behind")
    stamina = stamina - 10
    scene = "hallway with chase"

def hold_him_off():
    global scene, stamina, health
    print("You manage to hold your ground")
    print()
    stamina = stamina - 35
    health = health - 5
    print("It isnt easy fighting off a massive lump of metal")
    print("You manage to find a narrow opening to run for it")
    print()
    print("Its still chasing you.")
    print("You turn right into a hallway")
    scene = "hallway with chase"

def wire_pulled():
    global scene, health, stamina
    print("A flash of light encompasses the scene.")
    print("You feel a hot stinging on your left hand.")
    health = health - 30
    print()
    print("The robot staggers, stunned.")
    print("Do you take advantage of your adversaries weakness, or do you use this to escape.")
    scene = "wire was pulled"

def escape():
    global scene, health, stamina
    print("You get the hell out of there")
    print("You run, adrenaline running through your veins")
    print("You turn right into the hallway")
    print()
    print("Its still chasing you.")
    scene = "hallway with chase"

def take_advantage():
    global scene, stamina, health, karma
    print("You deal a flurry of strikes in rapid succession.")
    print("He staggers onto his side.")
    print("You run like youve never ran before.")
    print("You turn right into the hallway.")
    stamina = stamina - 15
    scene = "hallway with chase"

def play_dead():
    global karma, health, stamina, scene
    print("You decide to turn into a Gerry's Mod ragdoll and act dead to hide")
    print("ChatGPT proceeds to slime the rest of the kids!!")
    print()
    print("You hear a chatbot passing by, the storm has turned into the quiet of night")
    print("You look up, and see the exit, but Sam Altman stands there..")
    print("Do you run past and escape or sneak through?")
    print("1 - Run past, 2 - Sneak through")
    scene = "looking up"

def right():
    global karma, health, stamina, scene
    print()
    print("The path is relaitvely clear, yet you hear some chatbots marching through hallways...")
    print("The exit is there... you can see it!")
    print("Suddenly, you hear a thunder of clankers marching behind you!")
    print()
    scene = "potential aura farm"



def face_them():
    global health, stamina, karma, scene
    print("Your inner chad awakens, and you turn around to face the chatbots!")
    print("You charge forth! In a glorious push for glory!")
    print()
    print()
    print("You smash face first into the clanker and get promptly SLIMED")
    health = health - 50
    stamina = stamina - 40
    print("Your on the floor, hurt, and the chatbot looms over, inspecting you...")
    scene = "on the floor"

def larp(): 
    global karma, health, stamina, scene, helmet
    print("You utilise your AP Lang skills to conjure up sum diabolical yap!")
    print()
    print("The chatbot is stunned by ur stupidity and drops dead!")
    print("His helmet falls off. You wear it as a disguise to escape and blend in!")
    print()
    print("Or you can just bolt for it through the exit still..")
    print("The path is there, u can see it!")
    helmet = True
    karma = karma + 20
    scene = "helmet time"

def sneak_through():
    global scene, health, stamina, scene, helmet
    print("You slowly tread through the hallway... keeping your head down..")
    print("A fellow chatbot gives you a casual nod")
    print()
    print("You... a master larper human, are shy, and lower your head down, avoiding eye contact")
    print("The chatbot is furious, he approaches you, his larpmeter going out of its mind!")
    print()
    print("He demands that you name the 4 digit password to see whether your a true chatbot..")
    scene = "bot password"

def bolt_for_it():
    global scene, health, stamina
    print("You had the helmet, you just decide to bolt for it still!")
    print("You rapidly approach Sam Altman")
    print()
    print("You have to choose a direction to make a body feint in to beat him")
    print("You can either go left or right, its a 1 50/50!!!")
    scene = "50/50"


def surrender():
    global karma, health, stamina, scene, helmet
    print("What did you think was gonna happen?")
    print("The chatbot steals your RAM and GPU!")
    print()
    print("Your so incredibly heartbroken that you enter a fit of rage!")
    print("Very menacingly, you march towards the exist, where Sam Altman stands...")
    print()
    print("Impressed by ones bravery to march up to him in such confidence.. he gives you an ultimatum..")
    print("Do you accept or decline?")
    health = health + 50
    karma = karma + 40
    scene = "ultimatum"

def accept():
    global health, stamina, karma, scene, helmet
    print("Even in ur fit of rage, youa accept.")
    print("He offers you a game of rock paper scissors, first to 3 wins")
    print()
    print("If you win, you leave and obtain a 5060 and 64 gigs of DDR5!")
    print("If he wins, you are turned into a chatbot and forced to listen to be your homies personal chatbot..")
    print("Get ready player 1!")
    print("........")
    print("..........")
    print(".............")
    print(".................")
    print("You really thought u could aura farm a 2nd time?")
    print("Sam Altman wins, 0-3. A devestating victory, and accordingly, your forever punished to be your homeboys AI chatbot, a fate worse than death?")
    health = health - 10000000
    karma = karma - 1000000
    scene = "defeat"
    
def decline():
    global health, stamina, karma, scene, helmet
    print("Sam Altman is seething!")
    print("He prompty picks you up and proceeds to prepare to yeet you outta the solar system!")
    health = health -20
    scene = "picked up"

def fight():
    global health, stamina, karma, scene
    print("You power up your kamehameha and incinerate Sam Altman!")
    print("The chatbots drop dead..... chatgpt has been defeated")
    print("You saved the school!")
    scene = "victory"
    

def parry():
    global health, stamina, scene, karma
    print("r you has dumb")
    print("how r u finna block parry dodge when hes ALREADY PICKED YOU UP")
    print()
    print("Sam Altman proceeds to yeet you into space, never to be seen again...")
    scene = "defeat"

def scavenge():
    global health, stamina, scene
    print("You go to the nurse's office to try and get something to heal your injuries...")
    print("Inside, to your horror, you see.... Jimbob?1?!?!/1/1")
    print()
    print("Jimbob remembers what you did. You do too.")
    print("Shouldnt have abandoned Jimbob.")
    print("Jimbob proceeds to turn into venom and solo you.")
    health = health -100
    stamina = stamina - 20
    scene = "defeat"

def run2():
    global scene, health, karma, stamina, helmet
    print("Due to your lack of aura and confidence, you cowardly run away!")
    print("The chatbot rapidly closes the distance!!")
    print()
    print("Did you seriously think you could outrun a literal robot?")
    print("As destiniy accordingly plans, your sheer COWARDICE to not aura farm and MOG the robot leads to your demise.")
    scene = "defeat"

def straight_for_exit():
    global scene, health, karma, stamina, helmet
    print("Seemingly, you blend straight through, with your newly acquired helmet, you walk past both Chatgpt AND Gemini!")
    print("Even they dont suspect you for an imposter!")
    print()
    print("Yet, right as you open the door, thinking you've done it.... Jimbob.")
    print("He has become one of them, and from the looks of it is absolutely seething.")
    print("In an instant, he snaps his fingers, and your teleported to the rice fields. banished.")
    scene = "defeat"


chose_run()

while True:
    print("Stamina: " + str(stamina) + " Health: " + str(health) + " Karma: " + str(karma))
    if health <= 0 or scene == "defeat":
        print("\n---------GAME OVER---------")
        break
    elif scene == "victory":
        print("YOU WIN!!!")
        break
    elif scene == "junction":
        choice = input("Will you go right or left?: ").strip().lower()
        if choice == "right":
            right()
        elif choice == "left":
            left()
        else:
            print("Invalid input, enter either right, or left.")
    elif scene == "potential aura farm":
        choice = input("You can either face them and aura farm and save the school or run for the exit!: ").strip().lower()
        if choice == "face them":
            face_them()
        elif choice == "run":
            run2()
        else:
            print("Invalid input, enter either face them or run.")
    elif scene == "on the floor":
        choice = input("You can either larp your way out of this or surrender...: ").strip().lower()
        if choice == "larp":
            larp()
        elif choice == "surrender":
            surrender()
        else:
            print("Invalid input, enter either larp or surrender.")
    elif scene == "helmet time":
        choice = input("1- Dash for it, 2- Sneak through: ")
        if choice == "1":
            scavenge()
        elif choice == "2":
            straight_for_exit()
        else:
            print("Invalid input, enter either 1 or 2.")
    elif scene == "ultimatum":
        choice = input("Will you accept or decline?: ").strip().lower()
        if choice == "accept":
            accept()
        elif choice == "decline":
            decline()
        else:
            print("Invalid input. Enter either accept or decline.")
    elif scene == "picked up":
        choice = input("You can either fight him, or block parry dodge!: ").strip().lower()
        if choice == "fight":
            fight()
        elif choice == "block parry dodge":
            parry()
        else:
            print("Invalid input. Enter either fight or block parry dodge.")
    elif scene == "crowd":
        choice = input("1- Play dead, 2- Stairs: ").strip().lower()
        if choice == "1":
            play_dead()
        elif choice == "2":
            stairs()
        else:
            print("Invalid input, enter either 1 or 2.")
    elif scene == "looking up":
        choice = input("1- Run past, 2- Sneak Through").strip().lower()
        if choice == "1":
            bolt_for_it()
        elif choice == "2":
            sneak_through()
        else:
            print("Invalid input, enter either 1 or 2")
    elif scene == "top of stairs":
        choice = input("1- Kick Him, 2- Run: ").strip().lower()
        if choice == "1":
            kick()
        elif choice == "2":
            ranAndDidntKick()
        else:
            print("Invalid input, enter either 1 or 2")
    elif scene == "on back":
        choice = input("1- Dodge, 2- Parry: ").strip().lower()
        if choice == "1":
            dodge()
        elif choice == "2":
            parryJugularShot()
        else:
            print("Invalid input, enter either 1 or 2.")
    elif scene == "dodged":
        choice = input("1- Hold your ground, 2- Run: ").strip().lower()
        if choice == "1":
            hold_your_ground()
        elif choice == "2":
            run_after_dodge()
        else:
            print("Invalid input, enter either 1 or 2.")
    elif scene == "potential wire pull":
        choice = input("1- Pull the wire, 2- Hold him off").strip().lower()
        if choice == "1":
            wire_pulled()
        elif choice == "2":
            hold_him_off()
        else:
            print("Invalid input, enter either 1 or 2")
    elif scene == "wire was pulled":
        choice = input("1- Take advantage. 2- Escape : ").strip().lower()
        if choice == "1":
            take_advantage()
        elif choice == "2":
            escape()
        else:
            print("Invalid input, enter either 1 or 2")
    elif scene == "hallway with chase":
        choice = input("1- Continue Mometum, 2- Rest: ")
        if choice == "1":
            continue_the_pace()
        elif choice == "2":
            rest()
        else:
            print("Invalid choice, enter either 1 or 2.")

    elif scene == "bot password":
        print("You have 5 attempts to enter a 4 digit password, no letters. Answer right, and u escape.. or else..")
        attempts = 5
        password = [6, 5, 4, 9]
        password_sum = sum(password)
        password_guess_sum = 0

        while True:
            password_guess = []
            for i in range(4):
                while True:
                    try:
                        current_guess = int(input("Enter a digit: "))
                        if current_guess >= 0 and current_guess <=9:
                            password_guess.append(current_guess) 
                            break
                        else:
                            print("Singular digit number only.")
                    except ValueError:
                        print("Please enter an integer number, thank you.")
            attempts = attempts -1
            password_guess_sum = sum(password_guess)
                
            password_guess_sum = sum(password_guess)
            if password_guess == password:
                print("You guessed properly, good work comrade")
                print("The chatbot escorts you to the exit, letting you escape!")
                scene = "victory"
                break
            else:
                if password_guess_sum > password_sum:
                     print("The sum of units in ur guess is more than the sum of units in the password")
                elif password_guess_sum < password_sum:
                    print("The sum of units in ur guess is less than the sum of units in the password")
                else:
                    print("Your close, the sum of units in ur guess is same as sum of units in the password, but differnet order..")
            if attempts == 0:
                print("You failed to guess the password, yea vro ur being slimed its wraps for u :sob:")
                scene = "defeat"
                break
        
    elif scene == "50/50":
        choice = input("1- Right, 2- Left")
        if choice == "1":
            print("Too bad bro, you chose wrong, Sam Altman correctly predicted where you would faint")
            print("Try better next time.")
            scene = "defeat"
        elif choice == "2":
            print("You break his ankles like prime Messi 2012! Sending the lad over to the shops!")
            print("You manage to escape through the exit!")
            scene = "victory"
    elif scene == "its jump time":
        choice = input("1- Hold your ground defiantly like a chad, 2- Jump and land in the bushes... hopefully")
        if choice == "1":
            print("You fear no man nor robot.")
            print("The robot lunges towards you.")
            print()
            print("Your knocked back and are in the air as the robot clings on.")
            print("You both fall through the window.")
            print("The glass breaks, shards of it cut lines across your cheek.")
            if health >= 70 and stamina >= 70:
                print("You didnt sustain major injuries before the fall, your survive, and the robot is smashed into pieces.")
                scene = "victory"
            elif health >= 70 and stamina < 70:
                print("Your previous injuries werent too bad, you survived the fall, but lie there in the heat too tied to move, nonetheless, you made it.")
                scene = "victory"
            elif health < 70:
                print("Your previous injuries were too severe, you succumb to the pain.")
                scene = "defeat"
        elif choice == "2":
            print("You decide your own fate, nobody else writes your own destiny.")
            print("You jump out, shattering the glass!")
            print()
            if health >= 70 and stamina >= 70:
                print("You didnt sustain major injuries before the fall, your survive, and the robot is smashed into pieces.")
                scene = "victory"
            elif health >= 70 and stamina < 70:
                print("Your previous injuries werent too bad, you survived the fall, but lie there in the heat too tied to move, nonetheless, you made it.")
                scene = "victory"
            elif health < 70:
                print("Your previous injuries were too severe, you succumb to the pain.")
                scene = "defeat"
    elif scene == "literally yeeted outta the window lol":
        if health >= 70:
            print("You already were pretty healthy before being yeeted out of the window, your survive the fall to make it out alive.")
            scene = "victory"
        else:
            print("Your previously sustained injuries were too great for you to also survive this one.")
            print("Rest in peace soldier, you did well.")
            scene = "defeat"