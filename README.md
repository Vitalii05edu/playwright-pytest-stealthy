# Instructions
## Important!

Make sure that Google Chrome is installed on your system!

This test works only with:
1. Python 3.10+
2. Chromium
3. .jks keys
4. .txt passwords

---------------------------------

## 1. Create virtual environment:
```
python -m venv .venv
```

## 2. Activate virtual enironment:
```
.venv\Scripts\activate.bat
```

## 3. Install dependencies:
```
pip install playwright
pip install python-dotenv
python -m pip install seleniumbase
```

## 4. Test data setup:
1. Place your .jks files (keys) into files/keys/ directory (e.g., user1.jks, user2.jks).
2. Place your .txt files (passwords) into files/passwords/ directory with identical names (e.g., user1.txt, user2.txt).

## 5. `.env` configuration:
1. Copy `.env.example` and rename it to `.env`
2. Update variable `BASE_URL`

## 6. Run tests:
```
pytest
```
