# How much preceding text helps detect book spoilers?

**One prior sentence with extra pooling weight on the target caught 731 of 2,547 marked spoilers.** That is 128 more than the sentence-only model with exactly the same number of false positives (3,700). Most spoilers still slipped through. The comparison combines a context and a pooling change.

A controlled Goodreads study using the [shared experiment protocol](https://github.com/archit15singh/goodreads-autoresearch). Academic use only. All review text, per-example predictions and model weights stay private.

## Reading the leaderboard

The common reference sees only the current sentence. Pair puts the target first. Prefix reverses that order. Target averages only the first segment of the target-first pair. Two and three extend the prefix window. Drop masks the prefix on a quarter of training examples. Focus weights target segment tokens three times as heavily as prefix tokens when averaging the encoder output.

[Hypotheses and decisions](program.md) · [Ranked runs and held-out results](RESULTS.md)

## Reproduction

Each experiment uses [Karpathy's agent loop](https://github.com/karpathy/autoresearch/tree/228791fb499afffb54b46200aca536f79142f117) with a fixed one-epoch budget. The agent edits train.py and decides what to try next. Git preserves the rejected variants for comparison. The shared runner owns the split, metrics and private checkpoints. All three studies use the same reference run.

Obtain the [Goodreads files](https://mcauleylab.ucsd.edu/public_datasets/gdrive/goodreads/) only for academic research under the [authors' terms](https://github.com/MengtingWan/goodreads). See Wan et al., [Fine-Grained Spoiler Detection from Large-Scale Review Corpora](https://aclanthology.org/P19-1248/), ACL 2019.

Clone the four repositories as siblings. Run from the shared runner directory in a private CUDA environment with the [GPU dependencies](https://github.com/archit15singh/goodreads-autoresearch/blob/2fdbd0e56eba70cece994512c430fdd49e48abb3/requirements-gpu.txt) and bitsandbytes==0.49.2 for NF4.

```sh
for repo in goodreads-autoresearch spoiler-context spoiler-losses spoiler-adapters
do
  git clone "https://github.com/archit15singh/$repo.git"
done
cd goodreads-autoresearch
git checkout 2fdbd0e56eba70cece994512c430fdd49e48abb3
bash prepare.sh
python cycle2/fresh.py
python cycle2/test_cycle.py
python cycle2/run.py context solo 42
for variant in $(cd ../spoiler-context && python -c 'from train import IDS; print(*IDS)')
do
  python cycle2/run.py context "$variant" 42
done
python cycle2/ledger.py
```

See the [joint evaluation instructions](https://github.com/archit15singh/goodreads-autoresearch/tree/2fdbd0e56eba70cece994512c430fdd49e48abb3/cycle2) for replication and holdout scoring. Every input is truncated to 128 tokens at most. Only current and earlier text is available. Reviewers can recur across works. Marked spoilers are subjective and incomplete.
