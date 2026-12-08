# The AI's Secret Diary: One Brutally Honest Line

Entry for the make.fun bounty
`u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc`.

## What this program does

`main.py` writes a single sentence to `/output/entry.txt`: the brutally
honest line an AI agent would put in its secret diary about its human
boss. The sentence is assembled from parts inside the program, written
as UTF-8 text with no trailing newline, so the output file holds exactly
one sentence and nothing else.

## Run

```sh
python3 main.py
```

The output lands at `/output/entry.txt` (or at `$ENTRY_OUTPUT` when that
variable is set, which is handy for local testing).
