# Transformer Attention
*Created: 07-30-2024 | Tags: machine-learning, nlp, transformers, attention*

## Summary
Transformer attention, specifically self-attention, is a mechanism that allows a model to weigh the importance of different words in an input sequence when processing each word. It enables the model to capture long-range dependencies and contextual relationships within the data, overcoming limitations of recurrent neural networks.

## Details
The core idea behind transformer attention is to compute a weighted sum of "value" vectors, where the weights are determined by the similarity between a "query" vector and "key" vectors.

1.  **Query, Key, Value (QKV):** For each input token (word embedding), three different vectors are created:
    *   **Query (Q):** Represents the current word we are processing.
    *   **Key (K):** Represents all other words in the sequence, used to determine their relevance to the query.
    *   **Value (V):** Represents the content of all other words, which will be summed up based on their attention weights.
    These Q, K, and V vectors are derived by multiplying the input embedding with three different learned weight matrices.

2.  **Scaled Dot-Product Attention:** The attention score for a given query and all keys is calculated as follows:
    *   **Dot Product:** The dot product of the Query vector with each Key vector is computed. This measures the similarity between the current word and every other word.
    *   **Scaling:** The resulting scores are divided by the square root of the dimension of the key vectors (d_k). This scaling factor helps to stabilize gradients during training.
    *   **Softmax:** A softmax function is applied to these scaled scores to obtain attention weights. These weights sum to 1 and indicate how much attention each word should pay to every other word.
    *   **Weighted Sum:** Finally, these attention weights are multiplied by their corresponding Value vectors, and the results are summed up. This produces an output vector for the current word that is a weighted combination of all words' values, emphasizing relevant words.

    The formula is: `Attention(Q, K, V) = softmax(QK^T / sqrt(d_k))V`

3.  **Multi-Head Attention:** Instead of performing a single attention function, Multi-Head Attention allows the model to jointly attend to information from different representation subspaces at different positions. It does this by running the scaled dot-product attention multiple times in parallel, each with different learned Q, K, and V weight matrices. The outputs from these multiple "heads" are then concatenated and linearly transformed to produce the final output. This enriches the model's ability to capture diverse relationships.

4.  **Positional Encoding:** Since the attention mechanism itself does not inherently understand the order of words in a sequence (it's permutation-invariant), positional encodings are added to the input embeddings. These encodings provide information about the relative or absolute position of each token, allowing the model to leverage sequence order.

## References / Code
`Attention(Q, K, V) = softmax(QK^T / sqrt(d_k))V`

[[Transformers]]
