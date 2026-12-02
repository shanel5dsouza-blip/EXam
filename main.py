Secret   = 25
attempts = 5
print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 50.")
print("You have 5 lives")
for i in range(1,6):
 guess = int(input("\nEnter your guess: "))
 difference = abs(secret - guess)
 if guess == secret:
  print("Congratulations! You guessed the correct number!")
  break
 elif (difference <= 2):
  print("HOT!")
 elif (difference <= 5):
  print("WARM!")
 elif (difference <= 10):
  print("COLD!")
 else:
  print("ICE COLD!")
attempts = attempts - 1
if attempts > 0:
 print("Remaining lives: ", end="")
for i in range(attempts):
 print("❤️", end="")
print()
if attempts == 0 and guess != secret:
 print("\nGame Over!")
print("You lose")
print("The secret number was:", secret)
