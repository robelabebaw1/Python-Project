import time

def check(hiddenPin):
    startTime = time.time()
    attempts = 0

    for i in range(10000):
        attempts+= 1

        checkedPin = f"{i:04d}"
        print(f"Trying pin: {checkedPin}")

        if checkedPin == hiddenPin:
            endTime = time.time()
            elapsedTime = endTime - startTime
            print("\n Lock Screen Unlocked")
            print(f"PIN found:  {checkedPin}")
            print(f"Attempts:   {attempts}")
            print(f"Time Taken: {elapsedTime:.3f} seconds")
            return

    print("The PIN is not 4-digit number")

hiddenPin = "5967"
check(hiddenPin)
