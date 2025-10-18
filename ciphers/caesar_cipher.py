from __future__ import annotations
from string import ascii_letters
from typing import Optional, Dict


def encrypt(input_string: str, key: int, alphabet: Optional[str] = None) -> str:
    """
    Encodes a string using the Caesar cipher.

    Parameters
    ----------
    input_string : str
        The plain-text that needs to be encoded.
    key : int
        The number of letters to shift the message by.
    alphabet : str, optional
        The alphabet used to encode the cipher. Defaults to ASCII letters (a-zA-Z).

    Returns
    -------
    str
        The encoded cipher-text.

    Example
    -------
    >>> encrypt('Hello, captain', 2)
    'Jgnnq, ecrvckp'
    >>> encrypt('a lowercase alphabet', 5, 'abcdefghijklmnopqrstuvwxyz')
    'f qtbjwhfxj fqumfgjy'
    """
    if not isinstance(input_string, str):
        raise TypeError("input_string must be a string")

    alpha = alphabet or ascii_letters
    result = []

    alpha_index = {char: i for i, char in enumerate(alpha)}  # O(1) lookup

    for char in input_string:
        if char in alpha_index:
            new_pos = (alpha_index[char] + key) % len(alpha)
            result.append(alpha[new_pos])
        else:
            result.append(char)

    return ''.join(result)


def decrypt(input_string: str, key: int, alphabet: Optional[str] = None) -> str:
    """
    Decodes a Caesar cipher encoded string.

    Parameters
    ----------
    input_string : str
        The cipher-text to decode.
    key : int
        The number of letters the message was shifted by.
    alphabet : str, optional
        The alphabet used to decode. Defaults to ASCII letters (a-zA-Z).

    Returns
    -------
    str
        The decoded plain-text.

    Example
    -------
    >>> decrypt('Jgnnq, ecrvckp', 2)
    'Hello, captain'
    """
    return encrypt(input_string, -key, alphabet)


def brute_force(input_string: str, alphabet: Optional[str] = None) -> Dict[int, str]:
    """
    Attempts to decrypt a Caesar cipher by trying all possible keys.

    Parameters
    ----------
    input_string : str
        The cipher-text to brute-force.
    alphabet : str, optional
        The alphabet used. Defaults to ASCII letters (a-zA-Z).

    Returns
    -------
    Dict[int, str]
        Dictionary mapping each key to the decrypted message.

    Example
    -------
    >>> bf = brute_force("Jgnnq, ecrvckp")
    >>> bf[2]
    'Hello, captain'
    """
    if not isinstance(input_string, str):
        raise TypeError("input_string must be a string")

    alpha = alphabet or ascii_letters
    return {key: decrypt(input_string, key, alpha) for key in range(1, len(alpha))}


if __name__ == "__main__":
    while True:
        print("\n" + "-" * 10 + "\nMenu\n" + "-" * 10)
        print(*["1. Encrypt", "2. Decrypt", "3. Brute Force", "4. Quit"], sep="\n")

        choice = input("\nWhat would you like to do?: ").strip() or "4"

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice, please enter a valid option.")
            continue

        if choice == "1":
            input_string = input("Enter string to encrypt: ")
            try:
                key = int(input("Enter offset: ").strip())
                print(encrypt(input_string, key))
            except ValueError:
                print("Invalid key. Must be an integer.")

        elif choice == "2":
            input_string = input("Enter string to decrypt: ")
            try:
                key = int(input("Enter offset: ").strip())
                print(decrypt(input_string, key))
            except ValueError:
                print("Invalid key. Must be an integer.")

        elif choice == "3":
            input_string = input("Enter string to brute-force: ")
            try:
                results = brute_force(input_string)
                for k, v in results.items():
                    print(f"Key: {k} | Message: {v}")
            except TypeError as e:
                print(e)

        elif choice == "4":
            print("Goodbye.")
            break

