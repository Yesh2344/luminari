import argparse

def main:
 parser = argparse.ArgumentParser(description='Extra CLI functionality')
 parser.add_argument('--foo', help='Foo option')
 args = parser.parse_args
 # Extra CLI logic here
 pass