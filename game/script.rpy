# The script of the game goes in this file.

label splashscreen:
    scene black
    with Pause(1)

    show text "a game by kirikoodaa and KinKeys for Pride Game Jam 2025" with dissolve
    with Pause(2)

    hide text with dissolve
    with Pause(1)

    return

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define A = Character("Avery", color="#6c6c6c")
define w = Character("Wren", color="#ff80d4")
define c = Character("???")



# The game starts here.

label start:
    
    play music "waves.ogg" fadein 1 volume 0.1
    scene bg underwater with dissolve
    
    "I LOVE the ocean, always have."
    "That's why I went and studied marine biology."
    "Uni life was amazing. I got to throw myself into my favourite subject"
    "and I was surrounded by others who loved it too."
    "Also the social life, absolute awesomeness."
    "I made so many friends, with their support I was able to figure out a lot about myself."
    "Beyond my obsession with sea life I mean."
    "It was a great time, but as it came towards the end I began to worry a little."
    "The work, the life I have been dreaming of"
    "So much time spent at sea, small teams, remote places."
    "It was cool and all but, would I fit in?"
    "If I didn't connect with people at work then options could be pretty limited."
    "Am I ready for a life at sea?"

    scene bg ocean with dissolve

    ""

    show avery happy with dissolve

    A "Hey welcome to the Fish Bowl!"
    A "You're the new intern I take it? Nice to meet you. I'm Avery"
    A "I'll be taking care of you while you get settled in here"
    A "I was looking through your paperwork earlier but we're all going to be working together a while so what do you prefer to be called?"
    
    $ player_name = renpy.input("What is your name?")

    $ player_name = player_name.strip()

    if player_name == "":
        $ player_name="Gay Fish"
  
    A "Pleased to meet you, %(player_name)s!"

    A "Alright, let me show you around"

    scene bg main room
    show avery happy
    with dissolve

    A "Ok here we have the main lounge and kitchen."
    A "It's not much but you'll likely be spending most of your free time here, outside of the water"
    A "Out back here we have the greenhouse and storage."
    A "Living off ready noodles and deliveries year round would suck."
    A "Lucky for us we have plenty of fresh fruit and veggies. Wren is even working on some algae snacks if you're brave." 

    menu:

        "Great! I'm a veggie anyway":
            jump choice1_veggie

        "I'm a cup noodle fiend":
            jump choice1_cupnoodle
            
        "Can't we just go fish?":
            jump choice1_fish

    label choice1_veggie:

        $ menu_flag = True

        A "Awesome! Then I'll be adding you to the kitchen roster. Wren treats cooking like a science experiment."
        A "Some of the results are dubious."

        jump choice1_done

    label choice1_cupnoodle:

        $ menu_flag = True

        A "Haha, well you won't run out of those here!"

        jump choice1_done

        
    label choice1_fish:

        $ menu_flag = True

        A "Sorry bud, no can do. Unless it's seaweed or similar then the sea life is strictly off the menu."

        jump choice1_done

    label choice1_done:

    A "You should know from your briefing the aquatic life in this region is unique and unusual."
    A "I mean that's why we're here after all."
    A "We observe, we study, and everything we collect goes back in the water when we're done with it."
    A "The general policy is do no harm and leave things as close to how you found them."
    A "Now lets continue. Next up we have the garage and the moon-pool"
    A "Here's where we launch our submersible or where we go diving from."

    "Loud metallic banging"

    A "IT'S ALSO WHERE MOST OF THE NOISE HAPPENS! THIS IS..."

    "Loud banging continues"

    A "WREN CAN YOU TAKE A BREAK FOR A MOMENT!"    
    A "Thanks. This is our new intern %(player_name)s"

    show avery happy at left
    show wren happy at right with dissolve

    w "Awww baby scientist. Welcome to the middle of nowhere."
    w "I'll make sure you keep breathing while you're down in the dark depths."
    w "Well I mean it shouldn't be dark if I am doing my job right with the equipment."
    w "Maybe I should add a bigger light to the torches."

    A "Wren has a habit of tinkering but don't worry, she keeps everything working,"
    A "...most of the time."

    w "Hey if it's important in the moment it never fails."
    w "Don't go scaring the baby scientist they're new."

    menu:

        "I heard you were making some new snacks?":
            jump choice2_snacks

        "I fail at assembling IKEA furniture. I place my life in your hands":
            jump choice2_ikea
            
        "I'm something of a techie myself":
            jump choice2_tech

    label choice2_snacks:

        $ menu_flag = True

        w "Yeeeeesssssss."
        w "I knew i was getting some good vibes from you."
        w "I can make you some later, you're gonna love em"
        "Avery looks afraid"

        jump choice2_done

    label choice2_ikea:

        $ menu_flag = True

        w "I could take apart and rebuild this whole place. Better than before even."
        "Angry electric buzzing sounds"
        w "No worries while I'm around."

        jump choice2_done
    
    
    label choice2_tech:

        $ menu_flag = True

        w "Oh? Brilliant, maybe I'll have to poach you from Aggie and Robert and get you working on the sub with me."
        w "I've always wanted an apprentice"

        jump choice2_done

    label choice2_done:

    A "Oh before I forget"
    A "Wren have you prepped the new suit and equipment for our newbie here?"
    A "After the tour and introductions Robert wants them down in the water for a test run."
    A "If they don't meet his expectations they go back on the boat."
    A "Don't worry about it %(player_name)s"
    A "Robert can be a bit of grumble and bluster"
    A "But you wouldn't be here already if you weren't qualified"

    w "Yeah baby scientist you're all good."
    w "Everything's ready to go."

    "Angry electrical buzzing"

    A "Wren.... what is that?"

    w "Huh?"
    w "Oh that's just the spare sub battery."

    "Angry electrical buzzing"

    A "And why is it out here making unhappy noises?"

    w "It's charging."
    w "I wanted to see how well the new ores Aggie picked up work as conductors."

    A "Wait you mean materials from a dive?"
    
    "VERY ANGRY ELECTRICAL BUZZING"

    A "Did you get clearance for this from Agatha?"
    A "Maybe we should try testing a smalller battery... and turn this off."

    w "Oh don't worry so much it's fi.."

    scene black with dissolve

    "BOOM!"

    stop music fadeout 1
    play sound "dive.mp3"

    #screen fades into dark and then lights up into underwater scenery
    scene bg end1 with dissolve
    play music "underwater.mp3" fadein 1 volume 1

    "Am I...In the water?"
    "What...?"
    "Oh, right."
    "The battery exploded."
    "Did I die?"
    "First day on the job... great."
    "And I was worried life at sea would be too quiet."
    "At least i won't be alone with the fish."
    "Huh."
    "What is that?"

    #a blurry character comes into view

    scene bg end2 with dissolve

    c "Hello!"
    c "Are you ok?"
    c "You're new!"
    c "...and CUTE!"

    scene black with dissolve

    "I guess life at sea isn't going to be so quiet after all."

    scene bg end3 with dissolve
    
    ""
    # This ends the game.

    return
