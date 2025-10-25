import pandas as pd
import subprocess



# -----------------------------
# Load mock VEP output
# -----------------------------
vep_df = pd.read_csv("annotations/vep_output.txt", sep="\s")
vep_df.columns = vep_df.columns.str.strip()

# -----------------------------
# Load mock ANNOVAR output
# -----------------------------
annovar_df = pd.read_csv("annotations/annovar_output.txt", delim_whitespace=True)
annovar_df.columns = annovar_df.columns.str.strip()

# -----------------------------
# Merge on gene symbol
# -----------------------------
merged_df = pd.merge(
    vep_df,
    annovar_df,
    left_on='Symbol',
    right_on='Gene.refGene',
    how='outer'
)

# -----------------------------
# Select relevant columns
# -----------------------------
final_df = merged_df[[
    '#Uploaded_variation', 'Symbol', 'Consequence', 'IMPACT',
    'CLIN_SIG', 'Existing_variation', 'AAChange.refGene',
    'ClinVar_20220320', 'gnomAD_AF'
]]

# Fill missing values
final_df = final_df.fillna("NA")

# Save merged CSV
final_df.to_csv("annotations/final_summaries.csv", index=False)
print("Merged file created: annotations/final_summaries.csv")

# -----------------------------
# Optional: Call LLaMA3 via Ollama for each variant
# -----------------------------
def llama3_summarize(variant_info):
    """
    Example: Calls LLaMA3 via Ollama and returns summary
    """
    cmd = [
        "ollama", "run", "llama3:latest",
        f"Summarize the clinical relevance of the variant: {variant_info}"
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"Error: {e}"

# Add summaries column (optional)
final_df['LLM_summary'] = final_df['#Uploaded_variation'].apply(llama3_summarize)

# Save final CSV with LLaMA3 summaries
final_df.to_csv("annotations/final_summaries_with_llm.csv", index=False)
print("Final CSV with LLaMA3 summaries saved: annotations/final_summaries_with_llm.csv")
