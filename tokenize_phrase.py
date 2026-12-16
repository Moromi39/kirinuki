from tentoku import tokenize, SQLiteDictionary, Token
from tentoku.deinflect import CandidateWord, deinflect
from pathlib import Path
from html_lookup import raw_lookup


def TokenizePhrase(text: str)->list[Token]:
    dictionary = SQLiteDictionary(db_path=str(Path(__file__).parent.resolve()) + "/dictionaries/jmdict/jmdict.db")
    tokens = tokenize(text, dictionary)
    dictionary.close()
    return tokens


def rank_key(c):
    chain_len = min((len(ch) for ch in c.reason_chains), default=0)
    return (
        chain_len > 0,
        chain_len,
    )

def DictionaryForm(tokens: list[Token], con)->dict[str, list[str]]:
    token_html_map: dict[str, list[str]] = {}
    for token in tokens:
        candidates: list[CandidateWord] = deinflect(token.text)
        valid_candidate_entries= []
        for candidate in candidates:
            cand_entry = raw_lookup(candidate.word, con)
            if cand_entry:
                valid_candidate_entries.append((candidate, cand_entry))
        valid_candidate_entries.sort(key=lambda h: rank_key(h[0]))
        token_html_map[token.text] = ["\n".join(cand_entry) for _, cand_entry in valid_candidate_entries]
    return token_html_map
