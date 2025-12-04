import random
import time

def number_guessing_game():
    """An interactive number guessing game with difficulty levels"""
    
    print("🎮 Welcome to the Number Guessing Game!")
    print("\nSelect difficulty:")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-1000)")
    
    difficulty = input("\nEnter choice (1-3): ").strip()
    
    ranges = {"1": 50, "2": 100, "3": 1000}
    max_num = ranges.get(difficulty, 100)
    
    secret = random.randint(1, max_num)
    attempts = 0
    start_time = time.time()
    
    print(f"\n🤔 I'm thinking of a number between 1 and {max_num}...")
    
    while True:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            
            if guess < secret:
                print("📈 Too low! Try higher.")
            elif guess > secret:
                print("📉 Too high! Try lower.")
            else:
                elapsed = time.time() - start_time
                print(f"\n🎉 Correct! The number was {secret}")
                print(f"⏱️  You took {attempts} attempts and {elapsed:.1f} seconds")
                break
        except ValueError:
            print("❌ Please enter a valid number")

if __name__ == "__main__":
    number_guessing_game()