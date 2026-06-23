"""while True:
    number = input('Enter number: ')
    if number == 'done!':
        print('Done!')
        break
    for number in number:
        anr = 0
        anwar = anr + int(number)
        print(anwar)

index = 0 
while index < len('Anwar'):
    letter = 'Anwar'[index]
    print(letter)
    index = index + 1"""
# 1. Initialize our trackers OUTSIDE the loop so they don't reset
total = 0
count = 0

print("Enter integers one by one. Type 'done' when you are finished.")

# 2. Start an infinite loop to keep asking until the user says stop
while True:
    user_input = input("Enter a number: ")
    
    # 3. Check for the exit command first (and make it case-insensitive)
    if user_input.strip().lower() == "done":
        break
        
    # 4. The Critical Thinking Zone: Handle unsafe inputs safely
    try:
        number = int(user_input)
    except ValueError:
        print("Invalid input. Please enter a valid integer or 'done'.")
        continue  # Skips the rest of this loop and goes right back to the input prompt
        
    # 5. If it successfully converts to an integer, update our trackers
    total = total + number
    count = count + 1

# 6. Calculate and print the results after the loop finishes
print("\n--- Results ---")
if count > 0:
    average = total / count
    print(f"Total:   {total}")
    print(f"Count:   {count}")
    print(f"Average: {average}")
else:
    print("No valid numbers were entered, so an average cannot be calculated.")