"""How should the classifier read preceding sentences?"""
import numpy as np

IDS = ['solo','pair','prefix','target','two','three','drop','focus']


def inputs(rows, tok, variant, training, seed):
    text = [r['text'] for r in rows]
    args = dict(max_length=128,truncation=True,return_attention_mask=False)
    if variant == 'solo':
        return tok(text, **args)
    depth = {'two':2,'three':3}.get(variant,1)
    previous = [' '.join(r['prev'][-depth:]) for r in rows]
    if variant == 'drop' and training:
        rng = np.random.default_rng(seed+1000)
        previous = ['' if rng.random()<.25 else s for s in previous]
    if variant in ('pair','target'):
        return tok(text,previous,**args)
    return tok(previous,text,**args)


def pool(x, weights, segment, variant):
    if variant == 'target':
        weights = weights*(segment == 0).unsqueeze(-1)
    if variant == 'focus':
        weights = weights*(1+2*segment.unsqueeze(-1))
    return (x*weights).sum(1)/weights.sum(1)
