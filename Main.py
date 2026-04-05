import datetime

print("--- Workout Log ---")
exercise = input("Exercise: ")
reps = input("Sets/Reps: ")

today = datetime.date.today()

with open("my_workouts.txt", "a") as file:
    file.write(f"{today}: {exercise} - {reps}\n")

print("Progress saved!")
