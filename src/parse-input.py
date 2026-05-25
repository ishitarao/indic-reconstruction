import re
import pandas as pd

def compile_pattern_for_tag(tag):
    return re.compile(fr'<{tag}>(.*?)</{tag}>', re.DOTALL)

ENTRY_PATTERN = compile_pattern_for_tag('entry')
HEADWORD_PATTERN = compile_pattern_for_tag('hw0')
NUMBER_PATTERN = compile_pattern_for_tag('number')
ITALICS_PATTERN = compile_pattern_for_tag('i')

LANG_CODES = pd.read_csv('../input/lang-codes.csv')


def clean_entry(entry):
    entry = re.sub(HEADWORD_PATTERN, '', entry)
    entry = re.sub(NUMBER_PATTERN, '', entry)
    entry = re.sub(r'\n<pb(.*?)/>\n', ' ', entry)
    entry = re.sub(r'\n', ' ', entry)

    return entry.strip()


def extract_lang_codes(entry):
    possible_lang_codes = re.findall(ITALICS_PATTERN, entry)
    return [code for code in possible_lang_codes if code.strip() in LANG_CODES['Code'].tolist()]


with open('../input/burrow-20260410.txt') as file:
    data = file.read()

entries = re.findall(ENTRY_PATTERN, data)
entries = [clean_entry(entry) for entry in entries]
lang_codes = [extract_lang_codes(entry) for entry in entries]

headwords = re.findall(HEADWORD_PATTERN, data)
numbers = re.findall(NUMBER_PATTERN, data)

# number, headword, then its definition (and version) in each language

with open('output.txt', 'w') as out_file:
    for match in entries:
        match = re.sub(r'\n<pb(.*?)/>\n', ' ', match)
        out_file.write('\n\t'.join(match.split(';')))
        break

df = pd.DataFrame({
    "number": numbers,
    "headword": headwords,
    "languages": lang_codes,
    "entry": entries,
})

print(df.head())
