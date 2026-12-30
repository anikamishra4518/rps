import random

#welcome user to the game
print("Welcome to rock, paper, scissors ")

#make a list of options
options = ["rock","paper","scissors"]
botscore = 0
yourscore = 0
#Get a choice for the bot

for i in range(5):
 bot = random.choice(options)
 
  
#Get choices from user
 user = input ("What do you what to choose")

#Check if data is valid
 while user not in options:
   print("Only pick rock, paper, or scissors")
   user = input ("What's your new answer?") 
 print("The bot chose "+ bot)
#Check for tie
 if bot == user:
   print ("It's a tie in this round")
 elif user == "rock":
   if bot == "paper":
     botscore = botscore + 1
     print("bot won in this round")
   else: 
     yourscore = yourscore + 1
     print("you win in this round")    
 elif user == "paper":
   if bot == "scissors":
     botscore = botscore + 1
     print("bot won in this round")
   else: 
     yourscore = yourscore + 1
     print("you win in this round")    
 elif user == "scissors":
   if bot == "rock":
     botscore = botscore + 1
     print("bot won in this round")
   else: 
     yourscore = yourscore + 1
     print("you win in this round")    
  
 print("bot score = "+ str(botscore))
 print("your score = "+ str(yourscore))
#See who won; print the winner
#Optional: loop through the game

if yourscore > botscore:
  print("Game Over , You win this tournament!!!!")
elif yourscore < botscore:
   print("Game Over , Bot won this tournament!!!!")
else:
  print("Game Over , It's a tie!!")