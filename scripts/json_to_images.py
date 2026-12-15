import requests
import urllib.request
import os.path
import shutil
import json
import sys
import random

setcode = "POP2"

setjson = f"../sets/{setcode}-files/{setcode}.json"
s = open(setjson, "r").read()
for card in s.split("},"):
	if "\"card_name\"" in card:
		is_dfc = False
		#print(card)
		if "card_name2" in card:
			is_dfc = True
		name = card.split("card_name\": \"")[1].split("\"")[0]
		number = card.split("number\": ")[1].split(",")[0]
		#print(f"{name}: {number}, {is_dfc}")
		if not is_dfc:
			pass
			#cardfilename = f"../sets/{setcode}-files/img/{number}_{name}.jpg"
			#urllib.request.urlretrieve(f"https://raw.githubusercontent.com/cajunwritescode/Revolution/refs/heads/main/img/{setcode}/{number}.jpg".replace(" ", "%20"), cardfilename)
		else:
			cardfilename = f"../sets/{setcode}-files/img/{number}_{name}_front.jpg"
			urllib.request.urlretrieve(f"https://raw.githubusercontent.com/cajunwritescode/Revolution/refs/heads/main/img/{setcode}/{number}a.jpg".replace(" ", "%20"), cardfilename)
			cardfilename = f"../sets/{setcode}-files/img/{number}_{name}_back.jpg"
			urllib.request.urlretrieve(f"https://raw.githubusercontent.com/cajunwritescode/Revolution/refs/heads/main/img/{setcode}/{number}b.jpg".replace(" ", "%20"), cardfilename)
