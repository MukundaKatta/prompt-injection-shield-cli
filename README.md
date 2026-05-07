# prompt-injection-shield-cli (`pis-scan`)

Tiny CLI wrapper around [prompt-injection-shield-py](https://pypi.org/project/prompt-injection-shield-py/). Scan a file or stdin for prompt-injection patterns and exit non-zero if anything is flagged.

## Install

```bash
pip install prompt-injection-shield-cli
```

Or via Homebrew (personal tap):

```bash
brew install MukundaKatta/tap/pis-scan
```

## Usage

```bash
pis-scan path/to/doc.md
cat retrieved_chunk.txt | pis-scan --threshold 0.5
pis-scan --json doc.md
```

Exit codes: `0` clean, `1` flagged.

## License

MIT.
