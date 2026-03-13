import traceback
import sys
try:
    import spacy
    spacy.load('en_core_web_sm')
    print("Success")
except Exception as e:
    traceback.print_exc()
