"""How should the classifier read preceding sentences?"""
IDS = ['solo','pair','prefix','target']


def inputs(rows, tok, variant, training, seed):
    text = [r['text'] for r in rows]
    args = dict(max_length=128,truncation=True,return_attention_mask=False)
    if variant == 'solo':
        return tok(text, **args)
    previous = [' '.join(r['prev'][-1:]) for r in rows]
    if variant == 'prefix':
        return tok(previous,text,**args)
    return tok(text,previous,**args)


def pool(x, weights, segment, variant):
    if variant == 'target':
        weights = weights*(segment == 0).unsqueeze(-1)
    return (x*weights).sum(1)/weights.sum(1)
