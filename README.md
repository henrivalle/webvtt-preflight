# WebVTT Preflight

[Português](README.pt-BR.md)

Check the structure and timeline of local WebVTT captions before publishing a video. Report physical line numbers for malformed timestamps, nonpositive duration, out-of-order starts, and duplicate cue identifiers.

## Quick start

Run from the repository root with Python 3.9 or later.

```bash
python3 -m webvtt_preflight examples/captions.vtt
```

Provide one UTF-8 WebVTT file. The CLI accepts a BOM and LF, CRLF, or CR line endings, and handles NOTE blocks plus STYLE and REGION preambles. It supports legally overlapping cues. Add `--require-text` to flag cues that have no text payload.

The exit status is 0 when there are no findings, 1 when there are findings, and 2 for unreadable files or bad headers. The JSON output contains lines and finding codes. A review with the video is still required to judge synchronization, text accuracy and accessibility. Cue setting syntax and markup are outside these checks.

## Overlap vs. start order

Run these examples separately from the repository root:

```bash
python3 -m webvtt_preflight examples/overlap.vtt
python3 -m webvtt_preflight examples/out-of-order.vtt
```

- [Overlap](examples/overlap.vtt) prints `[]` and exits **0**. The second cue
  starts at 2 s, after the first starts at 1 s but before it ends at 4 s.
- [Out of order](examples/out-of-order.vtt) changes only the second start to
  0.5 s. It now precedes the first start, so the command reports
  `[{"line": 6, "code": "out_of_order"}]` and exits **1**. Line 6 is the
  second timing line, counting the header and blank lines.

## Contributing

Choose a [beginner task](https://github.com/henrivalle/webvtt-preflight/contribute) and use a small synthetic file to show the expected result. [Contributing guide](CONTRIBUTING.md) · [MIT license](LICENSE)

## References

[W3C WebVTT draft](https://www.w3.org/TR/webvtt1/) · [W3C caption accessibility guidance](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html)
