import random
#list of words
words=[ 'valorant','minecraft','resident evil',
        'phasmophobia','gta6','squid game','rise of tomb raider']
#choose a random word
word=random.choice(words)
#store guessed letters
guessed_letters=[]
#number of lives
lives=6
print('='*40)
print('    WELCOME TO HANGMAN GAME    ')
print('='*40)

while lives>0:
    display_word=''
#display guessed words
    for letter in word:
        if letter in guessed_letters:
            display_word += letter  +""
        else:
            display_word+="_ "
    print('\nWord:',display_word)
#check if player has guessed the word
    if "_" not in display_word:
        print('\n Congrstulations! You guessed the word:',word)
        break
    guess=input('Enter a letter:').lower()
#input validation
    if len(guess)!=1 or not guess.isalpha():
        print('X Please enter only one alphabet letter.')
        continue
    if guess in guessed_letters:
        print('You already guessed that letter.')
        continue
    guessed_letters.append(guess)
    if guess in word:
        print('Correct!')
    else:
        lives-=1
        print('X Wrog guess!')
        print('Lives Remaining',lives)
    if lives==0:
        print('\n Game Over!')
        print('The word was:',word)
    
