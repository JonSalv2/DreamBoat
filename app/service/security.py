from pwdlib import PasswordHash
from pwdlib.hashers.bcrypt import BcryptHasher


# The single place the hashing algorithm is chosen. bcrypt is a
# deliberate stopgap (see roadmap v5.2): to move to Argon2id, put
# Argon2Hasher() first in this tuple and keep BcryptHasher() second,
# so existing bcrypt hashes still verify and can be upgraded on login.
password_hash = PasswordHash((BcryptHasher(),))


def hash_password(password:str) -> str:
    """
    Hash a plaintext password for storage.

    Each call generates a fresh random salt, so hashing the same
    password twice produces two different strings. Both will verify
    correctly. Never compare hashes with == ; use verify_password.

    Args:
        password (str): The plaintext password, already validated by
        UserCreate.

    Returns:
        str: The hash to store in User.password_hash.
    """
    hashed = password_hash.hash(password)

    return hashed 
    

def verify_password(password:str, stored_hash:str) -> bool:
    """
    Check a plaintext password against a previously stored hash.

    The salt and cost factor are read back out of the stored hash, so
    the same computation is re-run on the candidate password. This
    module never touches the database: the caller looks up the user
    and passes the stored hash in.

    Args:
        password (str): The plaintext password the user just typed.
        stored_hash (str): The hash previously saved for that user.

    Returns:
        bool: True if the password matches, False otherwise.
    """
    is_valid = password_hash.verify(password, stored_hash)

    return is_valid