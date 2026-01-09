import time, random

sentences = ["Python is amazing", "Typing speed test is fun"]
text = random.choice(sentences)
print("Type the following sentences as fast as u can:\n")
print(f"{text}")
start = time.time()
typed = input("Enter the input: ")
end = time.time()
time_taken = end-start
accuracy = sum(a==b for a,b in zip(text, typed)) / len(text)*100
wpm = len(typed.split()) / (time_taken/60)
print(f"\n Time: {time_taken:.2f} sec")
print(f"Accuracy : {accuracy:.2f}%")
print(f"Words per minute: {wpm:.2f} WPM")