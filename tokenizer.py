from datasets import load_dataset

ds = load_dataset("manu/project_gutenberg")


N = 100
sample_text = [ds['en'][i]['text'] for i in range(N)]
corpus= "\n\n".join(sample_text)

from collections import defaultdict

corpus = data
pairs = {}
def get_pair(ids):
    pairs = defaultdict(int)
    for i in range(len(ids)-1):
        pair = (ids[i], ids[i+1])
        pairs[pair] +=1
    return pairs


def merge(ids,new_token_id, best_pair):
    new_ids = []
    i=0
    while i < len(ids):
            if i < len(ids)-1 and ((ids[i], ids[i+1] ) == best_pair):
                new_ids.append(new_token_id)
                i+=2
            else:
                new_ids.append(ids[i])
                i+=1

    return new_ids

def train(data, step = 10):
    byte = bytearray(data,'utf-8')
    ids = list(byte)
    vocab = {}
    vocab_reverse = {}
    token_id =256
    for i in range(step):
        pairs = get_pair(ids)
        best_pair = max(pairs, key=pairs.get)
        vocab[best_pair] = token_id
        vocab_reverse[token_id] = best_pair
        ids = merge(ids,token_id, best_pair)
        token_id+=1
    return ids , vocab, vocab_reverse


def encode(corpus, merge_rules):
        byte = bytearray(corpus,'utf-8')
        ids = list(byte)
        changed = True
        print(merge_rules)
        merge_rules = sorted(merge_rules.items(), key=lambda x: x[1])


        while(changed):
            i=0
            new_ids = []
            changed = False

            while i < (len(ids)):
              merged = False
              for (pair, token_id) in merge_rules:


                if i < len(ids)-1 and (ids[i], ids [i+1]) == pair:
                    new_ids.append(token_id)
                    i += 2
                    changed = True
                    merged = True
                    break
              if not merged:
                new_ids.append(ids[i])
                i+=1
            ids = new_ids
        return ids


def decode(encoded_text, vocab_reversed):
     i=0

     changed = True

     while( changed ) :
          new_encoded_text = []
          changed = False
          for i in range(len(encoded_text)):
               if encoded_text[i] in vocab_reversed:
                    new_encoded_text.extend(vocab_reversed[encoded_text[i]])
                    changed = True
               else:
                    new_encoded_text.append(encoded_text[i])
          encoded_text = new_encoded_text
     decoded_text = bytes(encoded_text).decode("utf-8")
     return decoded_text


ids , vocab , vocab_reversed= train(corpus, 1000)

encoded_text = encode(corpus, vocab)
decoded_text = decode(encoded_text,vocab_reversed)
print("Merge rules:")
print(vocab)
working = sum(x >= 256 for x in encoded_text)
print(working)
print("this is Encoded corpus:", encoded_text)



original_bytes = len(bytearray(corpus, 'utf-8'))
encoded_length = len(encoded_text)
ratio = original_bytes / encoded_length
print(f"Compression ratio: {ratio:.2f}x")

import json

with open("tokenizer.json", "w") as f:
  json.dump({str(k): v for k, v in vocab.items()},f)

with open("tokenizer.json" ) as f:
  raw = json.load(f)
  vocab = {tuple(map(int,k.strip("()").split(", "))):v for k,v in raw.items()}

