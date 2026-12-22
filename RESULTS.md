# Results

## Ranked search runs

One epoch on 50,007 training sentences. Score 40,030 search sentences (1,097 marked). The reference is the full sentence-only encoder. Seconds cover training. Memory is peak PyTorch allocation on one T4. All rows use seed 42.

|Variant|AUC|Δ vs reference|AP|Recall|FPR|Seconds|MiB|Trainable|Skipped|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|context-focus|0.8034|+0.0260|0.1464|0.3200|0.0495|54.55|1145|22,565,761|0|
|context-two|0.8023|+0.0249|0.1480|0.3236|0.0493|56.85|1148|22,565,761|0|
|context-prefix|0.8023|+0.0248|0.1462|0.3273|0.0499|49.56|1145|22,565,761|0|
|context-target|0.8008|+0.0234|0.1403|0.3145|0.0500|53.79|1145|22,565,761|0|
|context-three|0.8006|+0.0232|0.1470|0.3218|0.0491|63.61|1148|22,565,761|0|
|context-drop|0.7992|+0.0217|0.1384|0.3181|0.0494|49.33|1145|22,565,761|0|
|context-pair|0.7988|+0.0214|0.1418|0.3218|0.0498|48.34|1145|22,565,761|0|
|context-solo|0.7774|+0.0000|0.1231|0.2707|0.0498|36.01|1152|22,565,761|0|

## Confirmation on 50,005 sentences

The highest search AUC among the study variants determines the challenger. Only its seed-42 checkpoint and the shared reference proceed to test in this study.

|Variant|AUC 42|AUC 17|AUC 73|Mean|Sample SD|
|---|---:|---:|---:|---:|---:|
|context-solo|0.7546|0.7587|0.7566|0.7566|0.0021|
|context-focus|0.7753|0.7755|0.7747|0.7752|0.0004|

## Joint sealed test

80,028 sentences across 1,276 works, with 2,547 marked spoilers. Every cutoff was chosen on search. Paired percentile intervals use 1,000 bootstrap samples of works. Miss rate is the fraction of reviews with marked spoilers where at least one was missed.

|Variant|ROC-AUC|95% interval|AP|Cutoff|Recall|FPR|Review miss rate|
|---|---:|---:|---:|---:|---:|---:|---:|
|context-solo|0.7608|[0.7453, 0.7761]|0.1141|-1.659180|0.2367|0.0478|0.9032|
|context-focus|0.7906|[0.7726, 0.8080]|0.1408|-1.061523|0.2870|0.0478|0.8775|

Paired ROC-AUC difference +0.0298, 95% interval [+0.0224, +0.0367].

The studies share a reference and splits. They are correlated comparisons. The intervals describe sampling uncertainty over works for fixed checkpoints. They do not cover seed variation or multiple testing.
