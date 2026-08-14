import os
import sys

def test_homepage():
    print("Starting CI unit tests...")
    
    # Check if index.html exists
    if not os.path.exists("index.html"):
        print("FAIL: index.html does not exist!")
        sys.exit(1)
    print("PASS: index.html exists.")
    
    # Check if index.html contains target string
    with open("index.html", "r", encoding="utf-8") as f:
        content = f.read()
        if "Continuous Integration" not in content:
            print("FAIL: 'Continuous Integration' text not found in index.html!")
            sys.exit(1)
    print("PASS: 'Continuous Integration' text found in index.html.")
    
    # Check if style.css exists
    if not os.path.exists("style.css"):
        print("FAIL: style.css does not exist!")
        sys.exit(1)
    print("PASS: style.css exists.")
    
    print("All unit tests passed successfully!")
    sys.exit(0)

if __name__ == "__main__":
    test_homepage()
