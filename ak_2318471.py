import sys

# ------------------------------------------------------------------------------

### Note: Allow the program to be run from the command line:

##  You can simply use the default message and key given in the program

#       python caesar_cipher.py


##  You can also use message and key given in command line in Terminal (not required),

##  where, atestmessage is the message (no  space!), 4 is the key (an integer for Caesar cipher!)

#       python caesar_cipher.py atestmessage 4


# the alphabet with all symbols in the set can be encrypted
LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
NUMBERS = '123456789'

def caesar_cipher(message, mode, key):
    # stores the encrypted/decrypted form of the message
    output_text = ''  # could be ciphertext or plaintext, depending on the mode.

    # run the encryption/decryption code on each symbol in the message string
    for symbol in message:
        if symbol in LETTERS:
            # get the encrypted (or decrypted) index of this symbol in the LETTERS
            num = LETTERS.find(symbol)  # index of the uncoded symbol in LETTERS
            if mode == 'encrypt':
                num = num + key
            elif mode == 'decrypt':
                num = num - key
            else:
                print('Correct operation mode is needed')
                exit()

            # handle the wrap-around if num is larger than the length of LETTERS or less than 0
            num = num % len(LETTERS)

            # add encrypted/decrypted number's symbol at the end of translated
            output_text = output_text + LETTERS[num]

        else:
            # just add the symbol without encrypting/decrypting if it is not in the set LETTERS
            output_text = output_text + symbol

    # print the encrypted/decrypted string to the screen
    return output_text


def row_cipher(message, mode, key):
    # You need to comment out the following statement and complete the function body for your own python program
    output_text = ''
    if mode == 'encrypt':
        cols = len(key)
        rows = 0
        if len(message)%cols==0:
            rows=len(message)//cols
        else:
            rows = len(message)//cols+1
        message_in_matrix=[[None for _ in range(cols)] for _ in range(rows)]
        #Create an appropriate matrix
        counter = 0
        #Initialize the counter to determine whether the 'message' has been fully filled in.
        for i in range(rows):
            for j in range(cols):
                if counter == len(message):
                    break
                message_in_matrix[i][j] = message[counter]
                counter += 1
        #Fill in row by row
        for i in range(cols):
            for j in range(rows):
                index=key.find(NUMBERS[i])
                if message_in_matrix[j][index]==None:
                    continue
                else:
                    output_text+=message_in_matrix[j][index]
        #Encrypted and then filled into the ciphertext
    elif mode == 'decrypt':
        cols = len(key)
        rows = 0
        if len(message)%cols==0:
            rows=len(message)//cols
        else:
            rows = len(message)//cols+1
        message_in_matrix = [[None for _ in range(cols)] for _ in range(rows)]
        filled = 0
        To_be_filled = 0
        ##Used to determine whether this column is filled up
        counter = 0
        ##Counter, records the current position of the ciphertext read.
        if cols*rows>len(message):
            To_be_filled=cols*rows-len(message)
            filled=cols-To_be_filled
        for i in range(len(key)):
            if counter == len(message):
                break
                ##Determine whether the ciphertext has been successfully read in
            for j in range(rows):
                if counter == len(message):
                    break
                    ##Determine whether the ciphertext has been successfully read in
                index=key.find(NUMBERS[i])
                if index+1>filled and j==rows-1 and filled != 0:
                    message_in_matrix[j][index]=None
                    #Check if there are any unfilled cells in this column
                else :
                    message_in_matrix[j][index]=message[counter]
                    counter += 1
        for i in range(rows):
            for j in range(cols):
                if message_in_matrix[i][j]==None:
                    continue
                else:
                    output_text+=message_in_matrix[i][j]
    else :
        print('Correct operation mode is needed')
        exit()

    return output_text




def autokey_cipher(message, mode, key):
    # You need to comment out the following statement and complete the function body for your own python program
    output_text = ''
    counter=0
    for letter in message:
        if letter in LETTERS:
            num = LETTERS.find(letter)
            if mode == 'encrypt':
                if len(key) < len(message):
                    key += letter
                    ##Fill in the key
                num += LETTERS.find(key[counter])
                counter += 1
            elif mode == 'decrypt':
                num -= LETTERS.find(key[counter])
                counter += 1
                if len(key) < len(message):
                    key += LETTERS[num]
                    ##Fill in the key
            else:
                print('Correct operation mode is needed')
                exit()
            num = num % len(LETTERS)
            output_text+= LETTERS[num]
        else:  output_text +=letter

    return output_text


if __name__ == '__main__':

    # Determine the number of arguements in the command line
    numArgv = len(sys.argv)

    # the default string to be encrypted/decrypted
    message = 'Hellow World'

    # the default key used by the caesar cipher
    key_caesar = 3

    # the default key used by the autokey cipher
    key_autokey = 'abcde'

    # the default key used by the row transpose cipher
    key_row = '3214'  # note: you can change the key_row with other orders of the columns being read out.

    if numArgv == 2:
        # get the message from the input given in the command line
        message = sys.argv[1]

    elif numArgv == 3:

        # get the message and key for autokey cipher specified the input given in the command line
        message = sys.argv[1]
        key_autokey = sys.argv[2]

    elif numArgv == 4:
        # get the message and key specified the input given in the command line
        message = sys.argv[1]
        key_autokey = sys.argv[2]
        key_row = sys.argv[3]

    elif numArgv > 4:
        # Instruction on providing message and key from command line
        print('+++Please input optional message and keys for autokey and row transpose cipyers with correct format')
        print('+++python caesar_cipher.py')

        print('+++For example: ')
        print('+++python caesar_cipher.py testmessage abcd')  # here the string "testmessage" is the plaintext,

        exit()

        # change the mode to encrypt or decrypt
    mode = 'encrypt'  # set to 'encrypt' or 'decrypt'
    ciphertext_caesar = caesar_cipher(message, mode, key_caesar)
    mode = 'decrypt'
    plaintext_caesar = caesar_cipher(ciphertext_caesar, mode, key_caesar)

    # Note: you can use two separate functions for encryption and decryption instead of using one function
    # for both encryption and decryption with different inputs.

    mode = 'encrypt'  # set to 'encrypt' or 'decrypt'
    ciphertext_autokey = autokey_cipher(message, mode, key_autokey)
    mode = 'decrypt'
    plaintext_autokey = autokey_cipher(ciphertext_autokey, mode, key_autokey)

    mode = 'encrypt'  # set to 'encrypt' or 'decrypt'
    ciphertext_row = row_cipher(message, mode, key_row)
    mode = 'decrypt'
    plaintext_row = row_cipher(ciphertext_row, mode, key_row)

    ### Note: don't change the following code in your own program for displaying program outputs
    print('##############################################')
    print('Caesar Cipher with key: ', key_caesar)
    print('##############################################')
    print('Plain message: ', message)
    print('Ciphertext: ', ciphertext_caesar)
    print('Decrypted text: ', plaintext_caesar)

    print('     ')
    print('##############################################')
    print('Autokey Cipher with key: ', key_autokey)
    print('##############################################')
    print('Plain message: ', message)
    print('Ciphertext: ', ciphertext_autokey)
    print('Decrypted text: ', plaintext_autokey)

    print('     ')
    print('##############################################')
    print('Row transpose Cipher with key: ', key_row)
    print('##############################################')
    print('Plain message: ', message)
    print('Ciphertext: ', ciphertext_row)
    print('Decrypted text: ', plaintext_row)
