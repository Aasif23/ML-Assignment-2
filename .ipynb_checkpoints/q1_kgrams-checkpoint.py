"""
Question 1: Create k-Grams [20 points]
- Construct 2-grams (characters), 3-grams (characters), 2-grams (words) for all documents
- Compute Jaccard similarity for all pairs (6 pairs x 3 gram types = 18 numbers)
"""
import itertools

def read_document(filepath):
    with open(filepath, 'r') as f:
        return f.read().strip()

def char_ngrams(text, n):
    """Generate unique character n-grams from text."""
    return set(text[i:i+n] for i in range(len(text) - n + 1))

def word_ngrams(text, n):
    """Generate unique word n-grams from text."""
    words = text.split()
    return set(tuple(words[i:i+n]) for i in range(len(words) - n + 1))

def jaccard_similarity(set_a, set_b):
    """Compute exact Jaccard similarity between two sets."""
    intersection = len(set_a & set_b)
    union = len(set_a | set_b)
    if union == 0:
        return 0.0
    return intersection / union

def main():
    # Load documents
    doc_names = ['D1', 'D2', 'D3', 'D4']
    docs = {}
    for name in doc_names:
        docs[name] = read_document(f'{name}.txt')

    gram_types = {
        '2-char-grams': lambda text: char_ngrams(text, 2),
        '3-char-grams': lambda text: char_ngrams(text, 3),
        '2-word-grams': lambda text: word_ngrams(text, 2),
    }

    # Build k-grams for all documents and gram types
    all_grams = {}
    for gram_name, gram_fn in gram_types.items():
        all_grams[gram_name] = {}
        for doc_name in doc_names:
            grams = gram_fn(docs[doc_name])
            all_grams[gram_name][doc_name] = grams

    # Print k-gram counts
    print("=" * 60)
    print("QUESTION 1: k-Grams")
    print("=" * 60)

    for gram_name in gram_types:
        print(f"\n--- {gram_name} ---")
        for doc_name in doc_names:
            grams = all_grams[gram_name][doc_name]
            print(f"  {doc_name}: {len(grams)} unique {gram_name}")
            # Show first 10 as sample
            sample = list(grams)[:10]
            print(f"    Sample: {sample}")

    # Compute Jaccard similarity for all pairs
    pairs = list(itertools.combinations(doc_names, 2))

    print("\n" + "=" * 60)
    print("QUESTION 1B: Jaccard Similarity (all pairs, all gram types)")
    print("=" * 60)

    for gram_name in gram_types:
        print(f"\n--- {gram_name} ---")
        for d1, d2 in pairs:
            sim = jaccard_similarity(all_grams[gram_name][d1], all_grams[gram_name][d2])
            print(f"  J({d1}, {d2}) = {sim:.6f}")

    # Summary table
    print("\n" + "=" * 60)
    print("SUMMARY TABLE (18 numbers)")
    print("=" * 60)
    header = f"{'Pair':<12}" + "".join(f"{g:<18}" for g in gram_types)
    print(header)
    print("-" * len(header))
    for d1, d2 in pairs:
        row = f"{d1+','+d2:<12}"
        for gram_name in gram_types:
            sim = jaccard_similarity(all_grams[gram_name][d1], all_grams[gram_name][d2])
            row += f"{sim:<18.6f}"
        print(row)

if __name__ == '__main__':
    main()
