# Secret Message Encryptor

A small Python project that scrambles a message using a shuffled key, and another script that turns it back.

I built it to practise strings, lists and file handling.

## How it works

The program keeps a list of characters (space, letters, digits and punctuation) and a shuffled copy of it, which is the key. Each character in your message is swapped with the one at the same position in the key. Decryption does the reverse.

Characters outside the list, such as emojis, are left as they are.

## Files

- `encryption.py` creates the key and encrypts your message
- `decryption.py` takes the key and an encrypted message, and gives back the original

## Running it

You only need Python 3. There is nothing to install.

```bash
python encryption.py
```

The first run creates `key.txt` next to the script. Later runs reuse it, so older messages can still be decrypted.

```bash
python decryption.py
```

When it asks for the secret code, open `key.txt`, copy the whole line and paste it in. Then paste the encrypted message.

**Watch out for spaces.** A space is part of the key and can appear in the encrypted message, even at the start or end. If you miss one, the output will be wrong.

## A problem I ran into

At first, a new key was generated on every run, so I couldn't decrypt anything from an earlier one. Saving the key to a file fixed that.

## Note

This is a simple substitution cipher made for learning. It is easy to break, so please don't use it for passwords or anything private.

## Ideas for later

- Read the key from `key.txt` automatically while decrypting
- Encrypt whole text files
