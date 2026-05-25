import time
import random

sentences =[
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "This is the way for us to reference the object of the class."   
]

def measures_accuracy(test_sentence, user_input):
    correct_chars = sum(1 for a, b in zip(test_sentence, user_input) if a == b)
    accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("Press Enter to start...")
    start_time = time.time() # Measures the start time
    user_input = input("\nStart Typing:\n")
    end_time = time.time() # Measures the end time
    time_taken = end_time - start_time # Calculates the time taken
    word_count = len(test_sentence.split(" ")) # Counts the number of words in the test sentence

    print("Results:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {word_count}")
    print(f"Typing Speed: {word_count / time_taken * 60:.2f} words per minute") 
    accuracy = measures_accuracy(user_input, test_sentence)
    print(f"Accuracy: {accuracy:.2f}%")

typing_test()