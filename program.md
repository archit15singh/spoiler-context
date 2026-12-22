# Research instructions

Compare the sentence alone with a target-first pair, reversed pair and target-only pooling. The prior sentence may provide plot cues, but averaging both segments can blur which event is being judged.

Follow the [fixed study protocol](https://github.com/archit15singh/goodreads-autoresearch/blob/451173e83748d85a72e9719c16152c9a69224682/cycle2/program.md). Start from the shared context-solo baseline. Edit only train.py for model changes. Each additional wave must address an observed failure or cost. Record the hypothesis before running. Keep the result ledger and document rejected changes. Preserve a single sealed evaluation across all three studies.

## Wave 2

The prefix beat solo by 0.02485 AUC and the target-first pair by 0.00349. Use prefix as parent. Test two and three prior sentences separately to locate the useful window. Drop the preceding sentence on 25% of training rows to reduce dependence on context. Separately triple the pooling weight for the second segment to emphasize the current sentence. Keep longest-first truncation at 128 tokens. At larger depths the tokenizer may truncate the target too.
