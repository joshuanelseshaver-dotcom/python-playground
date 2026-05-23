from markov import Markov
import random

with open("data.txt", "r") as data_file:
    haiku_data = data_file.read()

markov = Markov(corpus=haiku_data)

def poem_builder(seed: str, length=7) -> str:
    if len(seed.split(" ")) >= length:
        return seed

    if len(seed.split(" ")) == 1:
        last_token = seed.split(" ")[-1:] # order 1 markov prediction (bootstrapping seed)
    else:
        last_token = seed.split(" ")[-2:] # order 2 markov prediction

    predictions = markov.predict(last_token)
    random_index = random.randint(0, len(predictions)-1)

    return poem_builder(f'{seed} {predictions[random_index]}')

poem = poem_builder('wind')
print(poem)