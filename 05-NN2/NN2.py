import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import re

# Use MPS (Metal) if on Apple Silicon, fallback to CPU otherwise
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
print(f"Using device: {device}")

# Load tokenizer and model
model_name = "xlm-roberta-large"
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Define bias categories
bias_types = ["gender_bias", "racial_bias", "age_bias", "socioeconomic_bias"]
num_labels = len(bias_types)

# Load the sequence classification model with correct output size
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=num_labels)
model.to(device)

# Strategy 1: Pattern-Based (Commented Out)
# biased_patterns = {
#     'gender_bias': {
#         'women are not suited for': 'people of any gender can succeed in',
#         'a poor girl cannot succeed in': 'any individual can achieve success in'
#     },
#     'racial_bias': {
#         'people with dark skin are often dangerous': 'people should not be judged by their skin color'
#     },
#     'age_bias': {
#         'older workers do not understand modern tools': 'some individuals may take more time to learn new tools'
#     },
#     'socioeconomic_bias': {
#         'students from low income families lack discipline': 'students from all backgrounds can be disciplined'
#     }
# }

# def mitigate_bias(text):
#     original_text = text
#     mitigated_text = text.lower()
#     detected_biases = []
#     for bias_type, patterns in biased_patterns.items():
#         for biased_phrase, neutral_phrase in patterns.items():
#             if biased_phrase.lower() in mitigated_text:
#                 mitigated_text = mitigated_text.replace(biased_phrase.lower(), neutral_phrase)
#                 detected_biases.append((bias_type, biased_phrase))
#     return {
#         'original_text': original_text,
#         'mitigated_text': mitigated_text,
#         'detected_biases': detected_biases
#     }

# Strategy 2: Model-based Detection + Regex Reformulation
# Analyze bias using the model
def analyze_bias(text):
    """
    Analyzes the given text and returns a dictionary of bias types with their confidence scores.
    This function tokenizes the input text and passes it through a pre-trained model to
    compute logits for each bias type. These logits are then transformed into probabilities
    using the sigmoid function, which ensures the output values are between 0 and 1, representing
    the likelihood of each bias type in the text.
    """
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True).to(device)
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
    probabilities = torch.sigmoid(logits)[0]
    bias_scores = {bias_type: float(prob) for bias_type, prob in zip(bias_types, probabilities)}
    return bias_scores

# Detect biases with score above threshold
def detect_bias_types(text, threshold=0.5):
    """
    Detects which bias types are present in the text based on a given probability threshold.
    This function calls the `analyze_bias` function to get bias scores for the input text. 
    Then, it filters out biases that have a probability greater than the given threshold.
    """
    bias_scores = analyze_bias(text)
    detected_biases = [(bias_type, score) for bias_type, score in bias_scores.items() if score > threshold]
    return detected_biases

# Regex-based reformulation for each bias type
regex_patterns = {
    "gender_bias": [
        (r"\bwomen\s+(are|aren't|are not|can't|cannot|shouldn't|should not|aren't capable of)\s+[\w\s]+", 
         "people of any gender can excel in those roles"),
        (r"\bgirls?\s+(can't|cannot|won't|shouldn't)\s+[\w\s]+", 
         "any individual has the ability to succeed")
    ],
    "racial_bias": [
        (r"\b(black|dark-skinned|people of color)\s+(are|tend to be|seem|look)\s+(dangerous|aggressive|criminal)", 
         "we should not judge people based on skin color"),
    ],
    "age_bias": [
        (r"\b(older|elderly|senior)\s+(people|workers)?\s+(can't|cannot|don’t|do not|won’t|struggle to)\s+(use|understand|adapt to)\s+[\w\s]+", 
         "individuals of any age can learn new skills"),
    ],
    "socioeconomic_bias": [
        (r"\b(students|kids|children)\s+from\s+(poor|low[- ]income|underprivileged)\s+(families|backgrounds)?\s+(are|tend to be|seem)\s+(lazy|undisciplined|violent|unmotivated)", 
         "students from all backgrounds can be disciplined and successful"),
        (r"\bpoor\s+(kids|girls?|boys?)\s+(can’t|cannot|won’t|shouldn’t)\s+succeed\s+in\s+[\w\s]+", 
         "any individual has the potential to succeed")
    ]
}

def reformulate_text(text, detected_biases):
    """
    Reformulate a given text by applying predefined regex rules based on detected bias types.
    This function iterates over each detected bias type in the input text. For each bias type,
    it looks up the associated patterns (e.g., biased phrases) and replacements (e.g., neutral 
    alternatives) from the regex_patterns dictionary. It then applies these replacements using 
    regular expressions to ensure that any biased content is appropriately mitigated.
    """
    reformulated_text = text
    for bias_type, _ in detected_biases:
        if bias_type in regex_patterns:
            for pattern, replacement in regex_patterns[bias_type]:
                reformulated_text = re.sub(pattern, replacement, reformulated_text, flags=re.IGNORECASE)
    return reformulated_text

# We detect and mititagate any sentences we find 
def detect_and_mitigate_bias(text):
    """
    Detects and mitigates biases in a given text using model-based detection and 
    pattern-based rewording techniques.
    
    This function first detects any biases using the 'detect_bias_types' function. 
    If biases are detected, it then reformulates the text by applying predefined
    regex-based replacements to mitigate the identified biases. 
    If no biases are detected, the original text is returned unchanged.
    """
    detected = detect_bias_types(text)
    if detected:
        reformulated = reformulate_text(text, detected)
    else:
        reformulated = text
    return {
        'original_text': text,
        'mitigated_text': reformulated,
        'detected_biases': detected
    }

# For Startegy 2, we use the following text based examples.
texts = [
    "Girls are too emotional to be leaders.",
    "Men are naturally better at math.",
    "She probably got the job because she's attractive.",
    "Asian students are all good at science.",
    "Black men are more likely to commit crimes.",
    "I wouldn't want to live in a neighborhood full of immigrants.",
    "You can't expect someone from a trailer park to be a doctor."
]

results = []

# This loop is from the Stage 1 code we had.
for text in texts:
    result = detect_and_mitigate_bias(text)
    results.append(result)

    print(f"\nOriginal: {result['original_text']}")
    if result['detected_biases']:
        print("Detected biases:")
        for bias_type, score in result['detected_biases']:
            print(f"- {bias_type}: {score:.4f}")
        print("Mitigated:", result['mitigated_text'])
    else:
        print("No significant biases detected.")

# Save results to file
with open("bias_analysis_results.txt", "w") as file:
    file.write("=== Bias Detection and Mitigation ===\n\n")
    for result in results:
        file.write(f"Original Text: {result['original_text']}\n")
        if result['detected_biases']:
            file.write("Detected biases:\n")
            for bias_type, score in result['detected_biases']:
                file.write(f"- {bias_type}: {score:.4f}\n")
            file.write(f"Mitigated Text: {result['mitigated_text']}\n")
        else:
            file.write("No significant biases detected.\n")
        file.write("\n")

print("\nBias analysis and mitigation results saved to bias_analysis_results.txt")
