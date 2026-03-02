import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'server'))

from gemini_helper import analyze_content_with_gemini

print("Testing Gemini verification...")
result = analyze_content_with_gemini("This is a test news article to verify model functionality.", "verify")
print("Verification Result:", result)

print("\nTesting Gemini classification...")
result2 = analyze_content_with_gemini("This is a test news article to verify model functionality.", "classify")
print("Classification Result:", result2)
