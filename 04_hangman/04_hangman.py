from words import words
import random

def get_valid_word(words):
    word = random.choice(words) 
    while '-' in word or ' ' in word:
        word = random.choice(words)

    return word.upper()


def hangman():
    word=get_valid_word(words)
    print(word)
    word_letters = set(word)
    user_guess=set()
    tries = 6
    while len(word_letters) > 0 and tries >0 :
        guess =input('\n Guess a letter : ').upper()

        if guess in word  :
            if guess in user_guess:
              print('\nYou have already used that letter. Guess another letter.') 
            else :
              print('great jop !')
              user_guess.add(guess)
              word_letters.remove(guess)
        else:
          print(f'Your letter {guess} , is not in the word.')
          tries -=1
          user_guess.add(guess)

        print('You have ',tries,' tries left and You have used these letters : ',' '.join(user_guess))
        print ('Current word : ',' '.join([letter if letter in user_guess else '-' for letter in word]))
    if tries == 0:
      print('You lose ! The word was : ',word)
    else :
      print('You win ! The word was : ',word)

hangman()