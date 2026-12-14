import Rooms
import Hero
import Enemies
# Start of the story code goes here.
print("""Welcome to the game! The city of Digner needs your help! 
A dragon is terrorizing the city and your the only one who can help defeat it! 
Are you ready to start the adventure? Type your name here:""")
mainCharacter = Hero.Hero(input())
mainCharacter.print_name()

# Room choices goes here
R1A = Rooms.Room("""Your on the very first floor of the big castle. 
The first monster is lurking in your path.
What shall you do?""", "leave it alone", "fight", None, None, None, None) # Floor 1, Room A
R1B = Rooms.Room("""Your on the very first floor of the big castle. 
You've seen two directions. One direction lead you to the monsters, 
and another one that leads you to the next room. 
Which path do you choose?""", "left", "right", None, None, None, None) # Floor 1, Room B
R1C = Rooms.Room("""Your on the very first floor of the big castle. 
A big Dinagar is blocking the entrance to the second floor. 
What would you do?""", "fight", "find another entrance", None, None, None, None) # Floor 1, Room C
R1CFAE = Rooms.Room("""You find another path and there are is a Bumpy in your way.
Want to fight it?""", "fight", "leave it alone", None, None, None, None) # Floor 1, Room C Another Entrance
R2A = Rooms.Room("""Your on the second floor. There is a stairway and a path. One that lead you up to
to the next floor (skipping the next room in this floor),
and a path that leads you to monsters. Which one would you choose?""","stairways","path",None,R1A,None,None) # Floor 2, Room A
R2B = Rooms.Room("""Your on the second floor. There is three paths. But there is one that will lead 
you to the next room and the others will lead you to monsters. which path do you choose?""","A","B","C",R1A,None,None) # Floor 2, Room B
R3A = Rooms.Room("""Your on the third floor. Three monsters are blocking your way. 
What would you do?""","fight it","find another path",None,R2A,None,None) # Floor 3, Room A
R3AFAPath = Rooms.Room("""You find another path and there is more monsters to fight!
What would you do if there were monsters right in front of you? (If you get the reference.) (Near the end of the ninth floor if you choose a path, it will send you back to this floor so be careful.) (Also if you fight them, you might have to fight them again.)""","fight them","run like a coward",None,R2A,None,None) # Floor 3, Room A Another Path
R3B = Rooms.Room("""Your on the third floor. You've found a treasure chest in a dead end of the 
third floor. Will you open it? (open/leave)""","open","leave",None,R2A,None,None) # Floor 3, Room B
R3C = Rooms.Room("""Your on the third floor. You see two paths. One that has snakes that will be easily passed,
and one that has piranhas in the water, but there's a bridge that you can cross the gap that filled with piranhas 
and you have to attacked them. Which path would you take?""","snakes","piranhas",None,R2A,None,None) # Floor 3, Room C
R4A = Rooms.Room("""Your on the fourth floor. It looks like there nothing to see here. 
or is it, as you found 2 Hound Dogs barking up path to be blocked, What should you do?""","attack","surrender",None,R3A,None,None) # Floor 4, Room A
R4B = Rooms.Room("""Your on the fourth floor. A big monster is sleeping next to the door that leads to the next room in this floor.
You can fight it, or walk quiety and go to the next room. 
What would it be? ""","walk quietly","fight",None,R3A,None,None) # Floor 4, Room B
R5 = Rooms.Room("""Your on the fifth floor. There's a ogre in the way. Well there's no choice now but to 
fight it. But also there a shield option now. If you don't want to fight it, you can always go to the next floor.""","fight","go to the next floor",None,R4A,None,None) # Floor 5
R6A = Rooms.Room("""Your on the sixth floor. There are bats in the way of this path. What would you do?""","fight those bats","find another way",None,R5,None,None)  # Floor 6, Room A
R6AFAW1 = Rooms.Room("""You've decided to find another way when there is a door to the next room that has letter
paths D, E,and F. What letter path will you take?""","D","E","F",R5,None,None) # Floor 6, Room A Another Way 1
R6AFAW2 = Rooms.Room("""You've decided to find another way when there is a door to the next room that has letter
paths G, H,and I. What letter path will you take?""","G","H","I",R5,None,None) # Floor 6, Room A Another Way 2
R6B = Rooms.Room("""Your on the sixth floor. There are four paths that has the color of red, blue, green, and yellow. 
All of them are random because you don't know where it will lead you 
unless you take the path. Spoiler Alert: One of them is a path with no monster Which path do you choose? ""","red","blue","green",R5,None,None) # Floor 6, Room B
R6B.exit4 = "yellow" # Fourth Choice for Floor 6, Room B
R6C = Rooms.Room("""Your on the sixth floor. There is one path that lead you to a door and another that leads you to a chest. 
Which path do you choose?""","door","chest",None,R5,None,None) # Floor 6, Room C
R7A = Rooms.Room("""Your on the seventh floor. You got a tap in the back by some person. Will you turn around or 
keep on walking?""","turn around","keep walking",None,R6A,None,None) # Floor 7, Room A
R7B = Rooms.Room("""Your on the seventh floor. There a riddle on the wall. If you can get it right then you'll get a butt load of 
items. But if you get it wrong, then you have to fight some monsters. The riddle goes "What runs but never walks, has a mouth but never talks?" 
What is it?""","river","idk",None,R6A,None,None) # Floor 7, Room B
R8A = Rooms.Room("""Your on the eighth floor. There are two enemies to fight. The Sword Man or The Speed Man""","Sword Man","Speed Man",None,R7A,None,None) # Floor 8, Room A
R8B = Rooms.Room("""Your on the eighth floor. There's a witch that you can talk too (but she might poison you). Want to talk 
to her?""","talk to her","don't talk to her",None,R7A,None,None) # Floor 8, Room B
R8C = Rooms.Room("""Your on the eighth floor. Random question. Which is better? Fighting the first enemy again or Fight the Big Frog Again?""","first enemy","big frog",None,R7A,None,None) # Floor 8, Room C
R9 = Rooms.Room("""Your on the ninth floor. There's a room you can go to fight some enemies! Would you go there?""","go there","don't go there",None,R8A,None,None) # Floor 9
R10 = Rooms.Room("""Your on the final floor. The end is so near and yet so far! All you got to do is to defeat the dragon and 
the city of Digner will be saved. Go forwards there's no time to waste! (Also type in the war cry to start the final boss)""",None,None,None,R9,None,None) #Final Boss Floor
Dead = Rooms.Room(description="Uh Oh! you are dead.",exit1=None,exit2=None,exit3= None, dest1=None,dest2=None,dest3=None)
EndStory = Rooms.Room(description= "You've did it! The city of Digner has been saved and in honor for defeating the dragon, you have been crowned as the new king of Digner!",exit1=None,exit2=None,exit3=None ,dest1=None,dest2=None,dest3=None)

# Enemy Variables goes here
Enemy1 = Enemies.Enemy("Your first enemy has appeared and it's a no good Goblin! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Goblin
Enemy1A = Enemies.Enemy("Your first enemy has appeared and it's a no good Goblin! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Goblins for the 8th Floor, Room C
Enemy2 = Enemies.Enemy("There's 2 Goblins in the way! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # 2 Goblins
Enemy2A = Enemies.Enemy("There's 2 Goblins in the way! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # 2 Goblins for the 6th Floor, Room B
Enemy2B = Enemies.Enemy("There's 2 Goblins in the way! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # 2 Goblins for the 7th Floor, Room B
Enemy3 = Enemies.Enemy("There's an evil Dinagar in the way! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Evil Dinagar
Enemy3A = Enemies.Enemy("There's an evil Dinagar in the way! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Evil Dinager for the 6th Floor, Room B
Enemy4 = Enemies.Enemy("There's a Bumpy in the way who's half dolphin and half a bouncy ball! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy
Enemy4Fail1 = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 3 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 1
Enemy4Fail2 = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 2
Enemy4Fail3 = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 1 try left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 3
Enemy4A = Enemies.Enemy("There's a Bumpy in the way who's half dolphin and half a bouncy ball! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy for the 6th Floor, Room A Another Way 1
Enemy4Fail1A = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 3 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 1 for the 6th Floor, Room A Another Way 1
Enemy4Fail2A = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 2for the 6th Floor, Room A Another Way 1
Enemy4Fail3A = Enemies.Enemy("Attacking didn't worked as the enemy just reflected it and give you damage. You have 1 try left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Bumpy Fail 3 for the 6th Floor, Room A Another Way 1
Enemy5 = Enemies.Enemy("There's a Sammy Wammy in the way! He has a temper tantrum if you just use magic on him. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy
Enemy5Fail1 = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 1
Enemy5Fail2 = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 1 try left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 2
Enemy5A = Enemies.Enemy("There's a Sammy Wammy in the way! He has a temper tantrum if you just use magic on him. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy for the 6th Floor, Room A Another Way 2
Enemy5Fail1A = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 1 for the 6th Floor, Room A Another Way 2
Enemy5Fail2A = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 1 try left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 2 for the 6th Floor, Room A Another Way 2
Enemy5B = Enemies.Enemy("There's a Sammy Wammy in the way! He has a temper tantrum if you just use magic on him. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy for the 6th Floor, Room B
Enemy5Fail1B = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 1 for the 6th Floor, Room B
Enemy5Fail2B = Enemies.Enemy("The Sammy Wammy got into a temper tantrum and hurt you. You have 1 try left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Sammy Wammy Fail 2 for the 6th Floor, Room B
Enemy6 = Enemies.Enemy("A Batty is a bat that's in the way with a base ball bat. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Batty two times for the 2nd Floor, Room B
Enemy7 = Enemies.Enemy("Two Goblins and a Batty has appeared. You can either attack the goblins or the batty. What should you do? (You can't flee this fight)",exit1= "goblins",exit2= "use magic on all of the enemies",exit3= "batty",dest1=None,dest2=None,dest3=None) # Batty and 2 Goblins
Enemy7Batty = Enemies.Enemy("You've defeated the two goblins and all there's left is the Batty. What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # 2 Goblins if Batty is defeated
Enemy7Goblins = Enemies.Enemy("""You've defeated the Batty. But the Two Goblins are still there. 
Good thing is that the Batty dropped a bat that you can hit two enemies at the same time with it.
It will break when used once. What should you do? (You can't flee this fight)""",exit1= "attack",exit2= "magic to defeat all enemies",exit3=None,dest1=None,dest2=None,dest3=None) # Batty if 2 Goblins is defeated
Enemy7A = Enemies.Enemy("Two Goblins and a Batty has appeared. You can either attack the goblins or the batty. What should you do? (You can't flee this fight)",exit1= "goblins",exit2= "use magic on all of the enemies",exit3= "batty",dest1=None,dest2=None,dest3=None) # Batty and 2 Goblins for the 9th Floor
Enemy7BattyA = Enemies.Enemy("You've defeated the two goblins and all there's left is the Batty. What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # 2 Goblins if Batty is defeated for the 9th Floor
Enemy7GoblinsA = Enemies.Enemy("""You've defeated the Batty. But the Two Goblins are still there. 
Good thing is that the Batty dropped a bat that you can hit two enemies at the same time with it.
It will break when used once. What should you do? (You can't flee this fight)""",exit1= "attack",exit2= "magic to defeat all enemies",exit3=None,dest1=None,dest2=None,dest3=None) # Batty if 2 Goblins is defeated for the 9th Floor
Enemy7B = Enemies.Enemy("Two Goblins and a Batty has appeared. You can either attack the goblins or the batty. What should you do? (You can't flee this fight)",exit1= "goblins",exit2= "use magic on all of the enemies",exit3= "batty",dest1=None,dest2=None,dest3=None) # Batty and 2 Goblins for the 3rd Floor, Room A Find Another Path
Enemy7BattyB = Enemies.Enemy("You've defeated the two goblins and all there's left is the Batty. What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # 2 Goblins if Batty defeated for the 3rd Floor, Room A Find Another Path
Enemy7GoblinsB = Enemies.Enemy("""You've defeated the Batty. But the Two Goblins are still there. 
Good thing is that the Batty dropped a bat that you can hit two enemies at the same time with it.
It will break when used once. What should you do? (You can't flee this fight)""",exit1= "attack",exit2= "magic to defeat all enemies",exit3=None,dest1=None,dest2=None,dest3=None) # Batty if 2 Goblins is defeated for the 3rd Floor, Room A Find Another Path
Enemy8 = Enemies.Enemy("A Big Frog has jumped out of the chest! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Big Frog
Enemy8Fail1 = Enemies.Enemy("The Big Frog Jumped your attack and hurt you to you last chance. You have 1 try left! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Big Frog Fail 1
Enemy8A = Enemies.Enemy("A Big Frog has jumped out of the chest! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Big Frog for the 6th Floor, Room C
Enemy8Fail1A = Enemies.Enemy("The Big Frog Jumped your attack and hurt you to you last chance. You have 1 try left! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Big Frog Fail 1 for the 6th Floor, Room C
Enemy8B = Enemies.Enemy("A Big Frog has jumped out of the chest! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Big Frog for the 8th Floor, Room C
Enemy8Fail1B = Enemies.Enemy("The Big Frog Jumped your attack and hurt you to you last chance. You have 1 try left! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Big Frog Fail 1 for the 8th Floor, Room C
Enemy9 = Enemies.Enemy("Those piranhas are going to chomp you up if you don't use magic! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Piranhas
Enemy10 = Enemies.Enemy("2 Hound dogs are going to chomp you up if you ever did surrender What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # 2 Hound Dogs
Enemy10Success1 = Enemies.Enemy("1 Hound dogs remains for the final attack or magic! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # 1 Hound Dog when other Hound Dog is defeated
Enemy11 = Enemies.Enemy("The monster appears to be a whinny Porchy Dig! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig
Enemy11Fail1A = Enemies.Enemy("The Porchy Dig didn't like it when you use magic on it! You have 5 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 1 with Magic
Enemy11Fail1B = Enemies.Enemy("The Porchy Dig didn't like it when you attack it! You have 5 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 1 with Attack
Enemy11Fail2A = Enemies.Enemy("The Porchy Dig didn't like it when you use magic on it! You have 4 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 2 with Magic
Enemy11Fail2B = Enemies.Enemy("The Porchy Dig didn't like it when you attack it! You have 4 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 2 with Attack
Enemy11Fail3A = Enemies.Enemy("The Porchy Dig didn't like it when you use magic on it! You have 3 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 3 with Magic
Enemy11Fail3B = Enemies.Enemy("The Porchy Dig didn't like it when you attack it! You have 3 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 3 with Attack
Enemy11Fail4A = Enemies.Enemy("The Porchy Dig didn't like it when you use magic on it! You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 4 with Magic
Enemy11Fail4B = Enemies.Enemy("The Porchy Dig didn't like it when you attack it! You have 2 tries left! What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 4 with Attack
Enemy11Fail5A = Enemies.Enemy("The Porchy Dig didn't like it when you use magic on it! You have 1 tries left! It's best that you run away from it so it can have a good sleep. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 5 with Magic
Enemy11Fail5B = Enemies.Enemy("The Porchy Dig didn't like it when you attack it! You have 1 tries left! It's best that you run away from it so it can have a good sleep. What should you do?",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Porchy Dig Fail 5 with Attack
Enemy12 = Enemies.Enemy("The Orge is starting to attack first! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge
Enemy12Fail1A = Enemies.Enemy("The Orge attacked you and you got hit for trying to use attack! You have 3 tries left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 1 with Attack
Enemy12Fail1B = Enemies.Enemy("The Orge attacked you and you got hit for trying to use magic! You have 3 tries left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 1 with Magic
Enemy12Fail2A = Enemies.Enemy("The Orge attacked you and you got hit for trying to use attack! You have 2 tries left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 2 with Attack
Enemy12Fail2B = Enemies.Enemy("The Orge attacked you and you got hit for trying to use magic! You have 2 tries left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 2 with Magic
Enemy12Fail3A = Enemies.Enemy("The Orge attacked you and you got hit for trying to use attack! You have 1 try left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 3 with Attack
Enemy12Fail3B = Enemies.Enemy("The Orge attacked you and you got hit for trying to use magic! You have 1 try left! The Orge is starting to attack you again first! (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3= "shield",dest1=None,dest2=None,dest3=None) # Orge Fail 3 with Magic
Enemy12Success1 = Enemies.Enemy("The Orge got stunned from the shield and you found his weak spot to defeat him in one hit! Now it's your chance to finish him off! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Orge Success 1
Enemy13 = Enemies.Enemy("There are bats in the way of the path! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Bats
Enemy13Fail1 = Enemies.Enemy("The bats got attacked! But in the process they drained your energy until your down to your last chance! You can get your energy back by defeating them! You have 1 try left! What should you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Bats Fail 1
Enemy14 = Enemies.Enemy("You turned around and it's just a little slime that you can defeat with one attack. What should you do? ",exit1= "attack",exit2= "magic",exit3= "flee",dest1=None,dest2=None,dest3=None) # Little Slime
Enemy15 = Enemies.Enemy("You decided to fight the Sword Man! What shall you do? (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Sword Man
Enemy15Fail1 = Enemies.Enemy("The Sword Man got angry when you attack and hurt you to your last life! You have 1 try left! What shall you do? (Hint: use your magic) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Sword Man Fail 1
Enemy16 = Enemies.Enemy("You decided to fight the Speed Man! He can instantly kill you if you don't use your defense! What shall you do? (You can use your shield in this battle) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3="shield" ,dest1=None,dest2=None,dest3=None) # Speed Man
Enemy16Success1 = Enemies.Enemy("The Speed Man got knocked out by your shield! Now it's your chance to attack him! What shall you do? (You can't use your shield now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None,dest1=None,dest2=None,dest3=None) # Speed Man Success 1
FinalBoss = Enemies.Enemy("The dragon is right here and you need to attack him 10 times! The only problem is that if he attacks you even once! Your adventure is over! What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss
FinalBossSuccess1 = Enemies.Enemy("The dragon got hit and you have 9 strikes left! He's about to attack now! What shall you do? (You can use your shield in this battle now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3="shield" ,dest1=None,dest2=None,dest3=None) # Final Boss Attack Success 1
FinalBossSuccess2 = Enemies.Enemy("The dragon got stunned for two turns! What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 1
FinalBossSuccess3 = Enemies.Enemy("The dragon got hit and you have 8 strikes left! He'll be unstunned in one turn What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 2
FinalBossSuccess4 = Enemies.Enemy("The dragon got hit and you have 7 strikes left! He's about to attack now! What shall you do? (You can use your shield in this battle now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3="shield" ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 3
FinalBossSuccess5 = Enemies.Enemy("The dragon got stunned for two turns again! What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 4
FinalBossSuccess6 = Enemies.Enemy("The dragon got hit and you have 6 strikes left! He'll be unstunned in one turn What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 5
FinalBossSuccess7 = Enemies.Enemy("The dragon got hit and you have 5 strikes left! He's about to attack now! What shall you do? (You can use your shield in this battle now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3="shield" ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 6
FinalBossSuccess8 = Enemies.Enemy("The dragon got stunned for two turns yet again! What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 7
FinalBossSuccess9 = Enemies.Enemy("The dragon got hit and you have 4 strikes left! He'll be unstunned in one turn What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 8
FinalBossSuccess10 = Enemies.Enemy("The dragon got hit and you have 3 strikes left! He's about to attack now! What shall you do? (You can use your shield in this battle now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3="shield" ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 9
FinalBossSuccess11 = Enemies.Enemy("The dragon got stunned for two turns yet another time again! What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 10
FinalBossSuccess12 = Enemies.Enemy("The dragon got hit and you have 2 strikes left! He'll be unstunned in one turn What shall you do? (You can't use your shield in this battle yet) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None) # Final Boss Stunned Success 11
FinalBossSuccess13 = Enemies.Enemy("The dragon got hit and you have 1 strikes left! He's can't attack now and the dragon is down to it's last life! All there's left to do is finish of the dragon and the town of Digner is saved! What shall you do? (You can't use your shield in this battle now) (You can't flee this fight)",exit1= "attack",exit2= "magic",exit3=None ,dest1=None,dest2=None,dest3=None)  # Final Boss Final Attack

# Variables for Enemies paths that leads to the next room goes here
Enemy1.dest1 = R1B
Enemy1.dest2 = R1B
Enemy1.dest3 = R1B
Enemy1A.dest1 = R9
Enemy1A.dest2 = R9
Enemy1A.dest3 = R9
Enemy2.dest1 = R1C
Enemy2.dest2 = R1C
Enemy2.dest3 = R1C
Enemy2A.dest1 = R6C
Enemy2A.dest2 = R6C
Enemy2A.dest3 = R6C
Enemy2B.dest1 = R8A
Enemy2B.dest2 = R8A
Enemy2B.dest3 = R8A
Enemy3.dest1 = R1CFAE
Enemy3.dest2 = R1CFAE
Enemy3.dest3 = R1CFAE
Enemy3A.dest1 = R6C
Enemy3A.dest2 = R6C
Enemy3A.dest3 = R6C
Enemy4.dest1 = Enemy4Fail1
Enemy4.dest2 = R2A
Enemy4.dest3 = R2A
Enemy4Fail1.dest1 = Enemy4Fail2
Enemy4Fail1.dest2 = R2A
Enemy4Fail1.dest3 = R2A
Enemy4Fail2.dest1 = Enemy4Fail3
Enemy4Fail2.dest2 = R2A
Enemy4Fail2.dest3 = R2A
Enemy4Fail3.dest1 = Dead
Enemy4Fail3.dest2 = R2A
Enemy4Fail3.dest3 = R2A
Enemy4A.dest1 = Enemy4Fail1
Enemy4A.dest2 = R6AFAW2
Enemy4A.dest3 = R6AFAW2
Enemy4Fail1A.dest1 = Enemy4Fail2
Enemy4Fail1A.dest2 = R6AFAW2
Enemy4Fail1A.dest3 = R6AFAW2
Enemy4Fail2A.dest1 = Enemy4Fail3
Enemy4Fail2A.dest2 = R6AFAW2
Enemy4Fail2A.dest3 = R6AFAW2
Enemy4Fail3A.dest1 = Dead
Enemy4Fail3A.dest2 = R6AFAW2
Enemy4Fail3A.dest3 = R6AFAW2
Enemy5.dest1 = R2B
Enemy5.dest2 = Enemy5Fail1
Enemy5.dest3 = R2B
Enemy5Fail1.dest1 = R2B
Enemy5Fail1.dest2 = Enemy5Fail2
Enemy5Fail1.dest3 = R2B
Enemy5Fail2.dest1 = R2B
Enemy5Fail2.dest2 = Dead
Enemy5Fail2.dest3 = R2B
Enemy5A.dest1 = R6B
Enemy5A.dest2 = Enemy5Fail1
Enemy5A.dest3 = R6B
Enemy5Fail1A.dest1 = R6B
Enemy5Fail1A.dest2 = Enemy5Fail2
Enemy5Fail1A.dest3 = R6B
Enemy5Fail2A.dest1 = R6B
Enemy5Fail2A.dest2 = Dead
Enemy5Fail2A.dest3 = R6B
Enemy5B.dest1 = R6C
Enemy5B.dest2 = Enemy5Fail1
Enemy5B.dest3 = R6C
Enemy5Fail1B.dest1 = R6C
Enemy5Fail1B.dest2 = Enemy5Fail2
Enemy5Fail1B.dest3 = R6C
Enemy5Fail2B.dest1 = R6C
Enemy5Fail2B.dest2 = Dead
Enemy5Fail2B.dest3 = R6C
Enemy6.dest1 = R3A
Enemy6.dest2 = R3A
Enemy6.dest3 = R3A
Enemy7.dest1 = Enemy7Batty
Enemy7.dest2 = R3AFAPath
Enemy7.dest3 = Enemy7Goblins
Enemy7Batty.dest1 = R3AFAPath
Enemy7Batty.dest2 = R3AFAPath
Enemy7Goblins.dest1 = R3AFAPath
Enemy7Goblins.dest2 = R3AFAPath
Enemy7A.dest1 = Enemy7Batty
Enemy7A.dest2 = R10
Enemy7A.dest3 = Enemy7Goblins
Enemy7BattyA.dest1 = R10
Enemy7BattyA.dest2 = R10
Enemy7GoblinsA.dest1 = R10
Enemy7GoblinsA.dest2 = R10
Enemy7B.dest1 = Enemy7Batty
Enemy7B.dest2 = R3B
Enemy7B.dest3 = Enemy7Goblins
Enemy7BattyB.dest1 = R3B
Enemy7BattyB.dest2 = R3B
Enemy7GoblinsB.dest1 = R3B
Enemy7GoblinsB.dest2 = R3B
Enemy8.dest1 = Enemy8Fail1
Enemy8.dest2 = R3C
Enemy8Fail1.dest1 = Dead
Enemy8Fail1.dest2 = R3C
Enemy8A.dest1 = Enemy8Fail1
Enemy8A.dest2 = R7A
Enemy8Fail1A.dest1 = Dead
Enemy8Fail1A.dest2 = R7A
Enemy8B.dest1 = Enemy8Fail1
Enemy8B.dest2 = R9
Enemy8Fail1B.dest1 = Dead
Enemy8Fail1B.dest2 = R9
Enemy9.dest1 = Dead
Enemy9.dest2 = R4A
Enemy10.dest1 = Enemy10Success1
Enemy10.dest2 = Enemy10Success1
Enemy10Success1.dest1 = R4B
Enemy10Success1.dest2 = R4B
Enemy11.dest1 = Enemy11Fail1B
Enemy11.dest2 = Enemy11Fail1A
Enemy11.dest3 = R5
Enemy11Fail1A.dest1 = Enemy11Fail2B
Enemy11Fail1A.dest2 = Enemy11Fail2A
Enemy11Fail1A.dest3 = R5
Enemy11Fail1B.dest1 = Enemy11Fail2B
Enemy11Fail1B.dest2 = Enemy11Fail2A
Enemy11Fail1B.dest3 = R5
Enemy11Fail2A.dest1 = Enemy11Fail3B
Enemy11Fail2A.dest2 = Enemy11Fail3A
Enemy11Fail2A.dest3 = R5
Enemy11Fail2B.dest1 = Enemy11Fail3B
Enemy11Fail2B.dest2 = Enemy11Fail3A
Enemy11Fail2B.dest3 = R5
Enemy11Fail3A.dest1 = Enemy11Fail4B
Enemy11Fail3A.dest2 = Enemy11Fail4A
Enemy11Fail3A.dest3 = R5
Enemy11Fail3B.dest1 = Enemy11Fail4B
Enemy11Fail3B.dest2 = Enemy11Fail4A
Enemy11Fail3B.dest3 = R5
Enemy11Fail4A.dest1 = Enemy11Fail5B
Enemy11Fail4A.dest2 = Enemy11Fail5A
Enemy11Fail4A.dest3 = R5
Enemy11Fail4B.dest1 = Enemy11Fail5B
Enemy11Fail4B.dest2 = Enemy11Fail5A
Enemy11Fail4B.dest3 = R5
Enemy11Fail5A.dest1 = Dead
Enemy11Fail5A.dest2 = Dead
Enemy11Fail5A.dest3 = R5
Enemy11Fail5B.dest1 = Dead
Enemy11Fail5B.dest2 = Dead
Enemy11Fail5B.dest3 = R5
Enemy12.dest1 = Enemy12Fail1A
Enemy12.dest2 = Enemy12Fail1B
Enemy12.dest3 = Enemy12Success1
Enemy12Fail1A.dest1 = Enemy12Fail2A
Enemy12Fail1A.dest2 = Enemy12Fail2B
Enemy12Fail1A.dest3 = Enemy12Success1
Enemy12Fail1B.dest1 = Enemy12Fail2A
Enemy12Fail1B.dest2 = Enemy12Fail2B
Enemy12Fail1B.dest3 = Enemy12Success1
Enemy12Fail2A.dest1 = Enemy12Fail3A
Enemy12Fail2A.dest2 = Enemy12Fail3B
Enemy12Fail2A.dest3 = Enemy12Success1
Enemy12Fail2B.dest1 = Enemy12Fail3A
Enemy12Fail2B.dest2 = Enemy12Fail3B
Enemy12Fail2B.dest3 = Enemy12Success1
Enemy12Fail3A.dest1 = Dead
Enemy12Fail3A.dest2 = Dead
Enemy12Fail3A.dest3 = Enemy12Success1
Enemy12Fail3B.dest1 = Dead
Enemy12Fail3B.dest2 = Dead
Enemy12Fail3B.dest3 = Enemy12Success1
Enemy12Success1.dest1 = R6A
Enemy12Success1.dest2 = R6A
Enemy13.dest1 = Enemy13Fail1
Enemy13.dest2 = R6AFAW1
Enemy13Fail1.dest1 = Dead
Enemy13Fail1.dest2 = R6AFAW1
Enemy14.dest1 = R7B
Enemy14.dest2 = R7B
Enemy14.dest3 = R7B
Enemy15.dest1 = Enemy15Fail1
Enemy15.dest2 = R8B
Enemy15Fail1.dest1 = Dead
Enemy15Fail1.dest2 = R8B
Enemy16.dest1 = Dead
Enemy16.dest2 = Dead
Enemy16.dest3 = Enemy16Success1
Enemy16Success1.dest1 = R8B
Enemy16Success1.dest2 = R8B
FinalBoss.dest1 = FinalBossSuccess1
FinalBoss.dest2 = FinalBossSuccess1
FinalBossSuccess1.dest1 = Dead
FinalBossSuccess1.dest2 = Dead
FinalBossSuccess1.dest3 = FinalBossSuccess2
FinalBossSuccess2.dest1 = FinalBossSuccess3
FinalBossSuccess2.dest2 = FinalBossSuccess3
FinalBossSuccess3.dest1 = FinalBossSuccess4
FinalBossSuccess3.dest2 = FinalBossSuccess4
FinalBossSuccess4.dest1 = Dead
FinalBossSuccess4.dest2 = Dead
FinalBossSuccess4.dest3 = FinalBossSuccess5
FinalBossSuccess5.dest1 = FinalBossSuccess6
FinalBossSuccess5.dest2 = FinalBossSuccess6
FinalBossSuccess6.dest1 = FinalBossSuccess7
FinalBossSuccess6.dest2 = FinalBossSuccess7
FinalBossSuccess7.dest1 = Dead
FinalBossSuccess7.dest2 = Dead
FinalBossSuccess7.dest3 = FinalBossSuccess8
FinalBossSuccess8.dest1 = FinalBossSuccess9
FinalBossSuccess8.dest2 = FinalBossSuccess9
FinalBossSuccess9.dest1 = FinalBossSuccess10
FinalBossSuccess9.dest2 = FinalBossSuccess10
FinalBossSuccess10.dest1 = Dead
FinalBossSuccess10.dest2 = Dead
FinalBossSuccess10.dest3 = FinalBossSuccess11
FinalBossSuccess11.dest1 = FinalBossSuccess12
FinalBossSuccess11.dest2 = FinalBossSuccess12
FinalBossSuccess12.dest1 = FinalBossSuccess13
FinalBossSuccess12.dest2 = FinalBossSuccess13
FinalBossSuccess13.dest1 = EndStory
FinalBossSuccess13.dest2 = EndStory


# Path that leads to the next room or floor goes here.
R1A.dest1 = R1B
R1A.dest2 = Enemy1
R1B.dest1 = Enemy2
R1B.dest2 = R1C
R1C.dest1 = Enemy3
R1C.dest2 = R1CFAE
R1CFAE.dest1 = Enemy4
R1CFAE.dest2 = R2A
R2A.dest1 = R3A # Path that skips to the next floor and not continuing to R2B
R2A.dest2 = Enemy5
R2B.dest1 = R3A
R2B.dest2 = Enemy6
R2B.dest3 = Enemy6
R3A.dest1 = Enemy7
R3A.dest2 = R3AFAPath
R3AFAPath.dest1 = Enemy7B
R3AFAPath.dest2 = R3B
R3B.dest1 = Enemy8
R3B.dest2 = R3C
R3C.dest1 = R4A
R3C.dest2 = Enemy9
R4A.dest1 = Enemy10
R4A.dest2 = Dead
R4B.dest1 = R5
R4B.dest2 = Enemy11
R5.dest1 = Enemy12
R5.dest2 = R6A
R6A.dest1 = Enemy13
R6A.dest2 = R6AFAW1
R6AFAW1.dest1 = R6AFAW2
R6AFAW1.dest2 = Enemy4A
R6AFAW1.dest3 = R6AFAW2
R6AFAW2.dest1 = R6B
R6AFAW2.dest2 = R6B
R6AFAW2.dest3 = Enemy5A
R6B.dest1 = Enemy2A
R6B.dest2 = Enemy3A
R6B.dest3 = R6C
R6B.dest4 = Enemy5B
R6C.dest1 = R7A
R6C.dest2 = Enemy8A
R7A.dest1 = Enemy14
R7A.dest2 = R7B
R7B.dest1 = R8A
R7B.dest2 = Enemy2B
R8A.dest1 = Enemy15
R8A.dest2 = Enemy16
R8B.dest1 = Dead
R8B.dest2 = R8C
R8C.dest1 = Enemy1A
R8C.dest2 = Enemy8B
R9.dest1 = Enemy7A
R9.dest2 = R10
currentRoom= R1A
currentRoom.enter()
while currentRoom != R10:
    if currentRoom == Dead:
        print("Do you want to start over?")
        ChoiceDead = input()
        if ChoiceDead == "yes":
            currentRoom = R1A
            continue
        else:
            print("Thanks for playing")
            exit()

    choice1=input()
    currentRoom = currentRoom.check(choice1)
    currentRoom.enter()

if currentRoom == R10:
    choice2=input()
    currentRoom = FinalBoss.check(choice2)
    currentRoom.enter()

while currentRoom != EndStory:
    choice3=input()
    currentRoom = currentRoom.check(choice3)
    currentRoom.enter()

    if currentRoom != Dead:
        break