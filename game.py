from itertools import count
from operator import index

from lessens_exersice_in_the_army.week2.day2.hangman.words import choose_secret_word

def init_game(secret:str,max_tries:int)-> dict:
    under_scor = []
    under_scor.append("_ " * len(secret))
    guessed_letters = set()
    counter = 0
    state ={"secret": secret,
    "display": under_scor,
    "guessed": guessed_letters,
    "wrong_guesses": counter,
    "max_tries": max_tries
    }
    return state

def validate_guess(ch:str,guessed:set[str]) -> bool :
    if len(ch) != 1 or not ch.isalpha() or ch in guessed :
        print("please enter another letter!")
        return False
    else:
        print("good guess,keep going!")
        return True

def apply_guess(state: dict, ch: str) -> bool:
    state["guessed"].add(ch)
    if ch in state["secret"]:
        return True
    else:
        state["wrong_guesses"] += 1
        return False

def is_won(state:dict) -> bool:
    for i in state["secret"]:
        if i not  in state["guessed"]:
            return False
    return True

def is_lost(state:dict) -> bool:
    if state["wrong_guesses"] >= state["max_tries"]:
        return True
    else:
        return False

def render_display(state:dict) ->str:
    display_string = " "
    for ch in state["secret"]:
        if ch in state["guessed"]:
            display_string += ch
        else:
            display_string += "_"
    return display_string

def render_summary(state:dict) -> str:
    return f' the letter was {state["secret"]}and you guessed the letters {state["guessed"]}'
