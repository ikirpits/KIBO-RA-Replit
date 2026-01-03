"""
Simple test script to demonstrate validation output.

HOW TO USE:
Just run: python test_validation.py

This will:
1. Show you how validation works with example data
2. Create test_validation_report.json
3. Create test_validation_report_detailed.csv
4. Print everything to console

No setup needed - just run it!
"""

from validation_metrics import ValidationMetrics, calculate_validation_based_confidence

# Example ground truth (expert assessments)
ground_truth = {
    "R1": {
        "performance": 0.83,
        "security": 0.21,
        "io_accuracy": 0.58,
        "user_error": 0.32,
        "compliance": 0.22,
        "complexity": 0.13,
        "ambiguity": 0.26
    },
    "R2": {
        "performance": 0.81,
        "security": 0.24,
        "io_accuracy": 0.63,
        "user_error": 0.19,
        "compliance": 0.12,
        "complexity": 0.12,
        "ambiguity": 0.31
    }
}

# Example predictions (from your model)
predictions = {
    "R1": {
        "performance": 0.75,  # Example: slightly lower than ground truth
        "security": 0.19,    # Example: close to ground truth
        "io_accuracy": 0.72, # Example: higher than ground truth
        "user_error": 0.36,  # Example: slightly higher
        "compliance": 0.24,  # Example: close
        "complexity": 0.16,  # Example: slightly higher
        "ambiguity": 0.31    # Example: slightly higher
    },
    "R2": {
        "performance": 0.74,
        "security": 0.19,
        "io_accuracy": 0.72,
        "user_error": 0.21,
        "compliance": 0.14,
        "complexity": 0.14,
        "ambiguity": 0.37
    }
}

print("=" * 80)
print("VALIDATION TEST - How to See/Verify Validation Results")
print("=" * 80)
print()

# Initialize validator
validator = ValidationMetrics(ground_truth)

# Calculate metrics
print("1. Calculating accuracy metrics...")
accuracy_metrics = validator.calculate_accuracy_metrics(predictions)

# Show what metrics are calculated
print("\n2. Accuracy Metrics Calculated:")
print("   - Mean Absolute Error (MAE)")
print("   - Root Mean Squared Error (RMSE)")
print("   - Pearson Correlation")
print("   - R-squared")
print("   - Within Tolerance Percentage")
print("   - Mean/Max Percentage Error")
print()

# Display overall metrics
if "overall" in accuracy_metrics:
    print("3. Overall Accuracy Metrics:")
    overall = accuracy_metrics["overall"]
    print(f"   MAE: {overall['mae']:.4f}")
    print(f"   RMSE: {overall['rmse']:.4f}")
    print(f"   Correlation: {overall['correlation']:.4f} (p={overall['correlation_p_value']:.4f})")
    print(f"   R-squared: {overall['r_squared']:.4f}")
    print(f"   Within ±25% Tolerance: {overall['within_tolerance_25pct']:.1f}%")
    print(f"   Mean % Error: {overall['mean_percentage_error']:.2f}%")
    print()

# Display per-KRI metrics
print("4. Per-KRI Accuracy Metrics:")
for kri, metrics in accuracy_metrics.items():
    if kri != "overall":
        print(f"\n   {kri.upper()}:")
        print(f"     MAE: {metrics['mae']:.4f}")
        print(f"     Correlation: {metrics['correlation']:.4f}")
        print(f"     Within Tolerance: {metrics['within_tolerance_25pct']:.1f}%")

# Generate report (this creates output files)
print("\n5. Generating validation report files...")
report = validator.generate_validation_report(
    predictions,
    output_file="test_validation_report.json"
)

print("   ✓ Created: test_validation_report.json")
print("   ✓ Created: test_validation_report_detailed.csv")
print()

# Show requirement-level metrics
print("6. Per-Requirement Metrics:")
req_metrics = validator.calculate_requirement_level_metrics(predictions)
print(req_metrics[["requirement", "overall_error", "overall_pct_error", 
                   "kris_within_tolerance"]].to_string(index=False))
print()

# Calculate validation-based confidence
print("7. Validation-Based Confidence:")
validation_conf = calculate_validation_based_confidence(accuracy_metrics)
print(f"   Confidence: {validation_conf:.4f}")
print("   (This is based on actual accuracy, suitable for scientific reporting)")
print()

print("=" * 80)
print("OUTPUT FILES GENERATED:")
print("=" * 80)
print("1. test_validation_report.json")
print("   - Contains all metrics in JSON format")
print("   - Can be opened in any text editor or JSON viewer")
print()
print("2. test_validation_report_detailed.csv")
print("   - Contains per-requirement detailed metrics")
print("   - Can be opened in Excel, Google Sheets, or any CSV viewer")
print()
print("=" * 80)
print("TO VIEW THE FILES:")
print("=" * 80)
print("• JSON file: Open with text editor or use: cat test_validation_report.json")
print("• CSV file: Open with Excel or use: cat test_validation_report_detailed.csv")
print("=" * 80)
