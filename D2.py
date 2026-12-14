def clean(raw):
    cleaned=raw.strip().lower()
    words=cleaned.split()
    text=" ".join(words)
    length=len(words)
    return text, length
sample="HI Everyone!   THIS is  ai  LEarning  "
Cln_op, Count=clean(sample)
print(Cln_op)
print(Count)