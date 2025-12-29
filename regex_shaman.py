#!/usr/bin/env python3
"""Regex Shaman - When regex debugging feels like summoning dark spirits."""

import re
import sys

def regex_shaman(pattern, test_string):
    """
    Channel the regex spirits to reveal their mysterious ways.
    Returns: A diagnosis of why your regex is probably mad at you.
    """
    print(f"\n🔮 The Shaman gazes into the regex abyss...")
    print(f"Pattern: '{pattern}'")
    print(f"Test string: '{test_string}'")
    print("-" * 50)
    
    try:
        # Attempt to compile the pattern (first test of sanity)
        compiled = re.compile(pattern)
        print("✓ Pattern compiles! (At least it's syntactically valid)")
        
        # Try to find matches
        match = compiled.search(test_string)
        
        if match:
            print(f"🎉 MATCH FOUND! The spirits are pleased.")
            print(f"   Full match: '{match.group()}'")
            print(f"   Position: {match.start()} to {match.end()}")
            
            # Show capture groups if they exist
            if match.groups():
                print(f"   Capture groups: {match.groups()}")
                for i, group in enumerate(match.groups(), 1):
                    if group is not None:
                        print(f"     Group {i}: '{group}'")
        else:
            print(f"💀 NO MATCH! The regex gods are displeased.")
            
            # Offer some basic debugging wisdom
            if "*" in pattern and "?" not in pattern:
                print("   💡 Greedy quantifier (*) might be eating your matches")
            if "^" in pattern and not test_string.startswith(pattern.replace("^", "")):
                print("   💡 ^ means 'start of string' - check your anchors")
            if "$" in pattern and not test_string.endswith(pattern.replace("$", "")):
                print("   💡 $ means 'end of string' - check your anchors")
            if "\\s" in pattern and not any(c.isspace() for c in test_string):
                print("   💡 \\s looks for whitespace - is there any?")
            
    except re.error as e:
        print(f"💥 COMPILATION ERROR! The regex is broken:")
        print(f"   {e}")
        
        # Common mistakes oracle
        if "unbalanced parenthesis" in str(e).lower():
            print("   💡 Count your parentheses - they should come in pairs")
        if "unterminated character set" in str(e).lower():
            print("   💡 Did you forget to close a character class [ ]?")
        if "bad escape" in str(e).lower():
            print("   💡 Backslashes need escaping in Python strings! Use r'' prefix")
    
    print("-" * 50)
    print("The spirits have spoken. Use their wisdom wisely.\n")


def main():
    """Main ritual - invoke with pattern and test string."""
    if len(sys.argv) != 3:
        print("Usage: python regex_shaman.py '<pattern>' '<test_string>'")
        print("Example: python regex_shaman.py '\\d{3}-\\d{3}' '123-456'")
        print("Tip: Use raw strings: r'\\d+' or double escape: '\\\\d+'")
        sys.exit(1)
    
    pattern = sys.argv[1]
    test_string = sys.argv[2]
    
    regex_shaman(pattern, test_string)

if __name__ == "__main__":
    main()
