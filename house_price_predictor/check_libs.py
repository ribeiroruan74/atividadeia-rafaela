import sys

try:
    import pandas
    print("pandas: OK")
except ImportError:
    print("pandas: FAIL")

try:
    import numpy
    print("numpy: OK")
except ImportError:
    print("numpy: FAIL")

try:
    import sklearn
    print("scikit-learn: OK")
except ImportError:
    print("scikit-learn: FAIL")

try:
    import matplotlib
    print("matplotlib: OK")
except ImportError:
    print("matplotlib: FAIL")

try:
    import seaborn
    print("seaborn: OK")
except ImportError:
    print("seaborn: FAIL")

try:
    import joblib
    print("joblib: OK")
except ImportError:
    print("joblib: FAIL")

try:
    import flask
    print("Flask: OK")
except ImportError:
    print("Flask: FAIL")

print(f"Python version: {sys.version}")
