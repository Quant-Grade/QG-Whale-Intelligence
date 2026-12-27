# Whale Intelligence

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  On-chain research

A transfer can disappear from the current chain while the block count stays exactly the same. I built Whale Intelligence to keep the original observation and its replacement available for review.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Whale-Intelligence/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Whale-Intelligence/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/whale-intelligence.md)

## When the block changes under a transfer

The sample expects L, M and N. Replace M with X at height 102. The collector still sees three heights, but N names M as its parent. Reconnecting the history requires a check on both sides of the replacement.

![All three heights are present, but block X at 102 cannot be the parent M required by block N at 103.](docs/decision.svg)

The [three-block exercise](cases.json) compares identities, parents and log receipts on a synthetic chain. The original provider adapters and wallet research stay private.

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

## Break the chain in three different ways

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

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

Keep the three heights occupied and swap one identity. A height-only completeness check still passes. The parent and identity checks reveal the break.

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
