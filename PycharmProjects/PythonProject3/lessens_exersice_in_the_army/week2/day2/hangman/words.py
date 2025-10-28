from lessens_exersice_in_the_army.week2.day2.data.words import words
import random

def choose_secret_word(words: list[str]) -> str:
    choose_index = random.randint(1,len(words))
    return words[choose_index]