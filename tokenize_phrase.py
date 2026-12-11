from tentoku import tokenize, SQLiteDictionary, Token
from tentoku.deinflect import CandidateWord, deinflect
from pathlib import Path
from html_lookup import raw_lookup


def TokenizePhrase(text: str)->list[Token]:
    dictionary = SQLiteDictionary(db_path=str(Path(__file__).parent.resolve()) + "/dictionaries/jmdict/jmdict.db")
    tokens = tokenize(text, dictionary)
    dictionary.close()
    return tokens



def DictionaryForm(tokens: list[Token])->dict[str, list[str]]:
    token_html_map: dict[str, list[str]] = {}
    for token in tokens:
        candidates: list[CandidateWord] = deinflect(token.text)
        valid_candidate_entries: list[str] = []
        for candidate in candidates:
            cand_entry = raw_lookup(candidate.word)
            if cand_entry:
                valid_candidate_entries.append("\n".join(cand_entry))
        token_html_map[token.text] = valid_candidate_entries
    return token_html_map
