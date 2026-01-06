from step2_claim_extractor import extract_claim
from step3_chunk_novel import load_novel, chunk_text, filter_chunks_by_character
from step4_retrieve_evidence import keywords_from_claim, retrieve_evidence
from step5_reasoner import reason_over_evidence

backstory = (
    "During an Algerian geological survey he was struck on the head "
    "and afterwards often mixed up dates and directions."
)

claim = extract_claim(backstory)

novel = load_novel("In Search of the Castaways")
chunks = chunk_text(novel)
char_chunks = filter_chunks_by_character(chunks, "Paganel")

keywords = keywords_from_claim(claim)
evidence = retrieve_evidence(char_chunks, keywords)

result = reason_over_evidence(claim, evidence)

print(result)
