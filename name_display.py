#!/usr/bin/env python3
"""
A simple Python program to store and display a name
"""

# Store the name in a variable
name = input("Enter your name: ")

# Display the stored name
print("\n" + "="*40)
print(f"Hello, {name}!")
print(f"Your name is: {name}")
print("="*40)

# Additional information
print(f"\nName length: {len(name)} characters")
print(f"Name in uppercase: {name.upper()}")
print(f"Name in lowercase: {name.lower()}")
