import random
logo = """
#   #    #    #   #   ####  #   #    #    #   #
#   #   # #   ##  #  #      ## ##   # #   ##  #
#####  #####  # # #  # ###  # # #  #####  # # #
#   #  #   #  #  ##  #   #  #   #  #   #  #  ##
#   #  #   #  #   #   ####  #   #  #   #  #   #
"""
stages = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]
animal_list = ["tiger", "horse", "rabbit", "parrot", "monkey"]

place_list = ["paris", "london", "delhi", "dubai", "milan"]

country_list = ["india", "china", "japan", "egypt", "spain"]

body_list = ["elbow", "ankle", "thumb", "cheek", "liver"]

word_list = animal_list + place_list + country_list + body_list
print ("Welcome to Python Hangman\n" + logo)
a = random.choice(word_list)
if a in animal_list:
    print("Guess the ANIMAL\n")
elif a in place_list:
    print("Guess the PLACE\n")
elif a in country_list:
    print("Guess the COUNTRY\n")
else:
    print("Guess the BODY PART\n")
blank=""
for ltr in a:
    blank += "_"  
print (blank)
correct_letters=[]
lives = 6
game_over= False
while game_over == False and lives != 0:
    disp=""
    x = input("guess a letter \n").lower()
    for lr in a:
        if x == lr: 
            disp += x 
            correct_letters.append(x)
         
        elif lr in correct_letters:
            disp += lr      
        else:
            disp += "_"
    if x in correct_letters:
        print(f"Correct ! The Word does have a {x} in it\n")
    else:
        lives -= 1
        print(f"Incorrect !. You now have {lives}/6 lives left\n")
        if lives <= 3:
            hint = input("Do you want a hint character? It will cost you a life.\n Type Y for yes and N for no\n").upper()
            if hint == "Y":
                lives-=1
                y=random.choice(a)
                if y not in correct_letters:
                    print(f"Your hint is : {y} You now have {lives}/6 lives left\n Type {y} next")
                    
                else:
                    while y in correct_letters:
                        y= random.choice(a)
                    print(f"Your hint is : {y} You now have {lives}/6 lives left\n Type {y} next")    
           
    print (stages[6 - lives])
            
    print (disp)
    if "_" not in disp:
       game_over= True
       print("you win")
    elif lives == 0:
        print (f"you lose. Correct word was {a}")
        