def prompt_guess() -> str:
    answer = input("enter a letter:")
    return answer

def print_status(state:dict) ->None:
    print(f'{state["display"]} and your guessed is {state["guessed"]}\n'
          f' and you left {state["max_tries"] - state["wrong_guesses"]}')

def print_result(state:dict,re) ->None:
    if state["display"] == state["secret"]:
        print("you won")
        print(f' the letter was {state["secret"]} and you guessed the letters {state["guessed"]}')
    else:
        print("you lose")
        print(f' the letter was {state["secret"]} and you guessed the letters {state["guessed"]}')
