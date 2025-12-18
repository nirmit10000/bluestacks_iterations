import os
import json
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, mean_absolute_error

# Paths
QWEN_DIR = "qwen3vl_outputs"
GEMINI_DIR = "gemini3_groundtruth"
RESULTS_FILE = "results/attribute_comparison.csv"

# Attributes to compare
CATEGORICAL_ATTRS = ["session_game_mode", "map_area_type", "player_inferred_skill_level", 
                     "weapon_type_used", "match_result"]
BOOLEAN_ATTRS = ["aggressive_playstyle_observed", "team_coordination_observed", 
                 "objective_pursuit_observed", "exploration_behavior_observed", 
                 "social_interaction_observed", "unfair_gameplay_attributed_to_hacker",
                 "repeated_failures_observed", "monetization_elements_present_lobby",
                 "player_idle_in_lobby", "shop_opened_observed", 
                 "purchase_event_observed", "session_ended_cleanly"]
NUMERIC_ATTRS = ["eliminations_count", "player_deaths_count", "rounds_lost_prior"]

def load_json(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def compare_files(qwen_file, gemini_file):
    qwen_json = load_json(qwen_file)
    gemini_json = load_json(gemini_file)["data"]  # adjust if gemini has nested 'data'

    results = []

    # Categorical comparison
    for attr in CATEGORICAL_ATTRS:
        gt = gemini_json["attributes"].get(attr)
        pred = qwen_json["attributes"].get(attr)
        results.append({
            "file": os.path.basename(qwen_file),
            "attribute": attr,
            "ground_truth": gt,
            "prediction": pred,
            "match": gt == pred
        })

    # Boolean comparison
    for attr in BOOLEAN_ATTRS:
        gt = gemini_json["attributes"].get(attr)
        pred = qwen_json["attributes"].get(attr)
        results.append({
            "file": os.path.basename(qwen_file),
            "attribute": attr,
            "ground_truth": gt,
            "prediction": pred,
            "match": gt == pred
        })

    # Numeric comparison
    for attr in NUMERIC_ATTRS:
        gt = gemini_json["attributes"].get(attr)
        pred = qwen_json["attributes"].get(attr)
        mae = abs(gt - pred) if gt is not None and pred is not None else None
        results.append({
            "file": os.path.basename(qwen_file),
            "attribute": attr,
            "ground_truth": gt,
            "prediction": pred,
            "mae": mae
        })

    return results

def main():
    all_results = []

    qwen_files = sorted(os.listdir(QWEN_DIR))
    for file_name in qwen_files:
        qwen_path = os.path.join(QWEN_DIR, file_name)
        gemini_path = os.path.join(GEMINI_DIR, file_name)

        if os.path.exists(gemini_path):
            file_results = compare_files(qwen_path, gemini_path)
            all_results.extend(file_results)
        else:
            print(f"Gemini ground truth missing for {file_name}")

    # Save results
    df = pd.DataFrame(all_results)
    os.makedirs("results", exist_ok=True)
    df.to_csv(RESULTS_FILE, index=False)
    print(f"Comparison results saved to {RESULTS_FILE}")

if __name__ == "__main__":
    main()
