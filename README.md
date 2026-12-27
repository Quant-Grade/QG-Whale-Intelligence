# Whale Intelligence

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  On-chain research

Whale Intelligence brings provider reports and Ethereum observations into a common review workflow. I wanted to preserve what the analyst saw when the same transfer was revised or its block was replaced.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Whale-Intelligence/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Whale-Intelligence/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/whale-intelligence.md)

## When the block changes under a transfer

A vendor can add a second leg to a transfer. A chain can replace the block containing the original log. The first changes the description of a movement. The second changes which observations belong to the current branch.

![Block identity → Parent link → Log receipt → Review. Height occupied. Parent mismatch. Review chain branch.](docs/decision.svg)

**Historical collection and recovery records · synthetic chain.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

Whale Intelligence brings vendor reports and Ethereum chain observations into a review workflow. A transfer can appear in fragments, get corrected or lose its place on the canonical chain. A reader needs the current view and enough history to understand how it changed.

## Two ledgers answer different questions

For the vendor stream, the system groups transfer legs by blockchain, transaction and asset. Identical content leaves the current revision alone. A new leg can produce a revised movement without creating a second transfer. The queue update and replay position belong in the same transaction so an interruption cannot skip a report.

An Ethereum log also belongs to a particular block. When a competing block replaces it at the same height, the height alone still looks occupied. A historical regression showed an empty gap list even though the replacement block’s observations were missing. A coverage check must compare the expected block identity and its logs with the retained evidence.

<details>
<summary>Inspect the responsibilities</summary>

- **Transfer stream** · One movement can acquire additional wallet legs. Preserve prior revisions.
- **Chain stream** · A block fingerprint and log position identify an observation. Track provisional, retracted and finalized states.
- **Human review** · Attach a note to the version actually reviewed so a later correction remains visible.

</details>

## What the pilot established

A December exercise retained 273 provisional observations across two blocks. The review checked a restored copy without new network requests. This establishes a narrow recovery example. It leaves sustained collection, finality and wallet attribution separate questions. A transfer amount alone cannot identify a holder’s motive.

## Closing the gap between two known blocks

Suppose the collector retains blocks 100 and 104. A repair fetches 101 through 103. Each recovered block has to name its predecessor, beginning with the saved identity of 100. The final block must also match the parent recorded by 104. Three consecutive heights can still belong to the wrong branch. Checking both ends catches a plausible sequence that cannot actually reconnect the stored observations.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Canonical window — 3 distinct logs](art/first.svg)

Start with the linked chain. Swap in the old branch and compare the height count with the identity check. The empty-log case also shows why a checked block with zero transfers differs from an unread block.

![Replaced block — Branch mismatch](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Canonical window | 3 distinct logs |
| Replaced block | Branch mismatch |
| Missing height | Repair window |
| No log receipt | Read logs |
| Duplicate log | 3 distinct logs |
| Wrong parent | Branch mismatch |
| Two candidates | Repair window |

The synthetic chain uses short labels for block identities. It starts from a supplied canonical window and checks stored observations against it. No wallet, node or provider is connected.

**Look closer.** Keep the three heights occupied and swap one identity. A height-only completeness check still passes. The parent and identity checks reveal the break.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "blocks": [
    [
      101,
      "L",
      "K",
      [
        0
      ]
    ],
    [
      102,
      "M",
      "L",
      [
        0,
        1
      ]
    ],
    [
      103,
      "N",
      "M",
      []
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Trade corrections pose a parallel problem for Data Collector. The identity rules differ across the two systems.

**Continue to [Data Collector](https://github.com/Quant-Grade/QG-Data-Collector)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
