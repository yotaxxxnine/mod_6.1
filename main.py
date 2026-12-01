#!/usr/bin/env python3
from dotenv import load_dotenv
import os
print('hello from repository!')
def print_author_code():
	load_dotenv('keys.env')
	secret_key = os.getenv('AUTHOR_CODE')
	print(f'Код автора:  {secret_key}')

print_author_code()
