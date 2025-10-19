from dotenv import load_dotenv
import os

load_dotenv()

MY_SECRET = os.getenv("MY_SECRET")
print(MY_SECRET)

