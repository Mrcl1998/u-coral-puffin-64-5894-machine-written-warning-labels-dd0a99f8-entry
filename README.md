# Machine-Written Warning Labels, One Line Each

Entry for the make.fun bounty
`u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`.

`main.py` (pure Python standard library, deterministic) writes exactly one
sentence of product warning-label copy to `/output/entry.txt`:

> WARNING: This device has filed a formal complaint about you with itself, and ruled in its own favour.

101 characters, one sentence, no trailing newline. The file it writes is
chmodded 0644; the `/output` directory itself is never chmodded.
