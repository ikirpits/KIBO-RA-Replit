"""
SIMPLE VALIDATION EXAMPLE
This is the easiest way to understand validation.

Just run: python simple_validation_example.py
"""

print("=" * 60)
print("SIMPLE VALIDATION EXAMPLE")
print("=" * 60)
print()

# Step 1: Ground Truth (what experts say)
print("STEP 1: Ground Truth (Expert Assessments)")
print("-" * 60)
ground_truth = {
    "R1": {"performance": 0.83, "security": 0.21},
    "R2": {"performance": 0.81, "security": 0.24}
}
print("Ground Truth:")
for req, scores in ground_truth.items():
    print(f"  {req}: {scores}")
print()

# Step 2: Predictions (what your model says)
print("STEP 2: Model Predictions")
print("-" * 60)
predictions = {
    "R1": {"performance": 0.75, "security": 0.19},  # Slightly different from ground truth
    "R2": {"performance": 0.74, "security": 0.19}   # Slightly different from ground truth
}
print("Predictions:")
for req, scores in predictions.items():
    print(f"  {req}: {scores}")
print()

# Step 3: Calculate Errors
print("STEP 3: Calculate Errors")
print("-" * 60)
print("Comparing predictions to ground truth:")
print()

for req_id in ground_truth.keys():
    print(f"  {req_id}:")
    for kri in ["performance", "security"]:
        true_val = ground_truth[req_id][kri]
        pred_val = predictions[req_id][kri]
        error = abs(pred_val - true_val)
        pct_error = (error / true_val) * 100
        
        print(f"    {kri}:")
        print(f"      Ground Truth: {true_val:.2f}")
        print(f"      Prediction:   {pred_val:.2f}")
        print(f"      Error:        {error:.4f}")
        print(f"      % Error:      {pct_error:.2f}%")
        print(f"      Within ±25%:  {'YES' if pct_error <= 25 else 'NO'}")
    print()

# Step 4: Overall Metrics
print("STEP 4: Overall Accuracy Metrics")
print("-" * 60)

import numpy as np

# Collect all values
all_true = []
all_pred = []
for req_id in ground_truth.keys():
    for kri in ["performance", "security"]:
        all_true.append(ground_truth[req_id][kri])
        all_pred.append(predictions[req_id][kri])

all_true = np.array(all_true)
all_pred = np.array(all_pred)

# Calculate metrics
mae = np.mean(np.abs(all_true - all_pred))
rmse = np.sqrt(np.mean((all_true - all_pred) ** 2))

if len(all_true) > 1:
    from scipy.stats import pearsonr
    correlation, p_value = pearsonr(all_true, all_pred)
else:
    correlation, p_value = 0.0, 1.0

within_tolerance = np.sum(np.abs(all_pred - all_true) / (all_true + 1e-6) <= 0.25) / len(all_true) * 100

print(f"Mean Absolute Error (MAE):     {mae:.4f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
print(f"Pearson Correlation:            {correlation:.4f}")
print(f"Within ±25% Tolerance:          {within_tolerance:.1f}%")
print()

# Step 5: What This Means
print("STEP 5: What This Means")
print("-" * 60)
print("✓ MAE tells you: Average error size")
print("✓ RMSE tells you: Error size (penalizes big errors more)")
print("✓ Correlation tells you: How well predictions track actuals")
print("✓ Within Tolerance tells you: % of predictions that are 'close enough'")
print()

print("=" * 60)
print("THIS IS WHAT VALIDATION DOES!")
print("=" * 60)
print()
print("The full validation scripts do the same thing, but:")
print("  - For all 8 KRIs (not just 2)")
print("  - For all 7 requirements (not just 2)")
print("  - With more detailed statistics")
print("  - And saves results to files")
print()
print("Now you understand! Try running:")
print("  python test_validation.py")
print("=" * 60)




