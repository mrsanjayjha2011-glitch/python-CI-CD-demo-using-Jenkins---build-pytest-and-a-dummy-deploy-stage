"""
Simple Python script with small testable functions.
Used for CI demo: build -> test -> (dummy) deploy
"""

def add(a, b):
    """Return sum of two numbers."""
    return a + b

def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome (ignoring case and non-alphanumerics)."""
    filtered = "".join(ch.lower() for ch in s if ch.isalnum())
    return filtered == filtered[::-1]

def greet(name: str) -> str:
    """Return a greeting string."""
    return f"Hello, {name}!"

if _name_ == "_main_":
    print(greet("Intern"))
    print("2 + 3 =", add(2, 3))
    print("Is 'A man, a plan, a canal, Panama' a palindrome? ->", is_palindrome("A man, a plan, a canal, Panama"))
