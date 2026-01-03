"""
Validation Script for KIBO-RA
Demonstrates how to use validation metrics with KIBO Requirements Auditor.

HOW TO USE:
1. Make sure you have ground truth data (expert assessments) in GROUND_TRUTH below
2. Make sure you have requirement texts in REQUIREMENTS below
3. Run: python validate_kibo_ra.py
4. Check the output:
   - Console will show summary
   - validation_report.json will be created (all metrics)
   - validation_report_detailed.csv will be created (per-requirement details)

If you're confused, first run: python simple_validation_example.py
"""

import json
from typing import Dict, List
from validation_metrics import (
    ValidationMetrics,
    load_ground_truth_from_dict,
    calculate_validation_based_confidence
)
from krr import KIBORequirementsAuditor, RISK_PROTOTYPES


# Ground truth data (expert assessments)
GROUND_TRUTH = {
    "R1": {
        "performance": 0.83,
        "security": 0.21,
        "io_accuracy": 0.58,
        "user_error": 0.32,
        "compliance": 0.22,
        "complexity": 0.13,
        "ambiguity": 0.26,
        "delivery_predictability": 0.52  # Estimated if not provided
    },
    "R2": {
        "performance": 0.81,
        "security": 0.24,
        "io_accuracy": 0.63,
        "user_error": 0.19,
        "compliance": 0.12,
        "complexity": 0.12,
        "ambiguity": 0.31,
        "delivery_predictability": 0.52  # Estimated
    },
    "R3": {
        "performance": 0.91,
        "security": 0.19,
        "io_accuracy": 0.71,
        "user_error": 0.79,
        "compliance": 0.39,
        "complexity": 0.89,
        "ambiguity": 0.44,
        "delivery_predictability": 0.61  # Estimated
    },
    "R4": {
        "performance": 0.3,
        "security": 0.23,
        "io_accuracy": 0.29,
        "user_error": 0.54,
        "compliance": 0.24,
        "complexity": 0.33,
        "ambiguity": 0.32,
        "delivery_predictability": 0.60  # Estimated
    },
    "R5": {
        "performance": 0.8,
        "security": 0.32,
        "io_accuracy": 0.57,
        "user_error": 0.22,
        "compliance": 0.22,
        "complexity": 0.21,
        "ambiguity": 0.21,
        "delivery_predictability": 0.53  # Estimated
    },
    "R6": {
        "performance": 0.33,
        "security": 0.81,
        "io_accuracy": 0.18,
        "user_error": 0.41,
        "compliance": 0.71,
        "complexity": 0.62,
        "ambiguity": 0.51,
        "delivery_predictability": 0.52  # Estimated
    },
    "R7": {
        "performance": 0.94,
        "security": 0.92,
        "io_accuracy": 0.74,
        "user_error": 0.28,
        "compliance": 0.9,
        "complexity": 0.91,
        "ambiguity": 0.89,
        "delivery_predictability": 0.64  # Estimated
    }
}

# Requirement texts
REQUIREMENTS = [
    "The user selects Bundles & Services and the system loads the Add TV menu",
    "The user selects AddTv and the system loads the Plan Selection screen",
    "The user selects Billing Account, Installation Address and selects Plan and the system loads the Plan Configuration menu",
    "The user selects plan and adds NFLX addOn and selects continue",
    "The system loads overview and the user accepts configured plan",
    "The system prompts for account login and the user selects existing or create new CosmoteID",
    "The system loads credit control screen, deliveries, shipments, additional information, contracts & fees overview and prompts to select order contact, to verify MSISDN via OTP"
]


def run_validation():
    """Run validation against ground truth."""
    print("=" * 80)
    print("KIBO-RA Validation Report")
    print("=" * 80)
    print()
    
    # Initialize auditor
    auditor = KIBORequirementsAuditor(RISK_PROTOTYPES)
    
    # Get predictions
    print("Assessing requirements...")
    results = auditor.assess_batch(REQUIREMENTS)
    
    # Convert predictions to dict format
    predictions = {}
    for i, result in enumerate(results):
        req_id = f"R{i+1}"
        predictions[req_id] = {
            "performance": result.scores.get("performance", 0.0),
            "security": result.scores.get("access_security", 0.0),
            "io_accuracy": result.scores.get("io_accuracy", 0.0),
            "user_error": result.scores.get("user_error", 0.0),
            "compliance": result.scores.get("compliance", 0.0),
            "complexity": result.scores.get("complexity", 0.0),
            "ambiguity": result.scores.get("ambiguity", 0.0),
            "delivery_predictability": result.scores.get("delivery_predictability", 0.0)
        }
    
    # Initialize validator
    validator = ValidationMetrics(GROUND_TRUTH)
    
    # Calculate accuracy metrics
    print("Calculating accuracy metrics...")
    accuracy_metrics = validator.calculate_accuracy_metrics(predictions)
    
    # Generate validation report
    print("Generating validation report...")
    report = validator.generate_validation_report(
        predictions,
        output_file="validation_report.json"
    )
    
    # Print summary
    print("\n" + "=" * 80)
    print("VALIDATION SUMMARY")
    print("=" * 80)
    print()
    
    print("Overall Accuracy Metrics:")
    if "overall" in accuracy_metrics:
        overall = accuracy_metrics["overall"]
        print(f"  Mean Absolute Error (MAE): {overall['mae']:.4f}")
        print(f"  Root Mean Squared Error (RMSE): {overall['rmse']:.4f}")
        print(f"  Pearson Correlation: {overall['correlation']:.4f} (p={overall['correlation_p_value']:.4f})")
        print(f"  R-squared: {overall['r_squared']:.4f}")
        print(f"  Within ±25% Tolerance: {overall['within_tolerance_25pct']:.1f}%")
        print(f"  Mean Percentage Error: {overall['mean_percentage_error']:.2f}%")
        print(f"  Max Percentage Error: {overall['max_percentage_error']:.2f}%")
    
    print("\nPer-KRI Accuracy Metrics:")
    for kri, metrics in accuracy_metrics.items():
        if kri != "overall":
            print(f"\n  {kri.upper()}:")
            print(f"    MAE: {metrics['mae']:.4f}")
            print(f"    RMSE: {metrics['rmse']:.4f}")
            print(f"    Correlation: {metrics['correlation']:.4f}")
            print(f"    Within Tolerance: {metrics['within_tolerance_25pct']:.1f}%")
    
    # Calculate validation-based confidence
    print("\n" + "=" * 80)
    print("VALIDATION-BASED CONFIDENCE")
    print("=" * 80)
    print()
    
    validation_confidence = calculate_validation_based_confidence(accuracy_metrics)
    print(f"Overall Validation Confidence: {validation_confidence:.4f}")
    print()
    print("Note: This confidence is based on actual validation against ground truth,")
    print("      not just internal consistency. This is suitable for scientific reporting.")
    
    # Compare with internal consistency confidence
    print("\n" + "=" * 80)
    print("COMPARISON: Validation vs Internal Consistency Confidence")
    print("=" * 80)
    print()
    
    print(f"{'Requirement':<12} {'Validation':<12} {'Internal':<12} {'Difference':<12}")
    print("-" * 50)
    
    for i, result in enumerate(results):
        req_id = f"R{i+1}"
        # For requirement-specific confidence, we'd need per-requirement metrics
        # For now, use overall validation confidence
        internal_conf = result.confidence
        print(f"{req_id:<12} {validation_confidence:<12.4f} {internal_conf:<12.4f} "
              f"{abs(validation_confidence - internal_conf):<12.4f}")
    
    # Requirement-level detailed metrics
    print("\n" + "=" * 80)
    print("PER-REQUIREMENT ACCURACY")
    print("=" * 80)
    print()
    
    req_metrics = validator.calculate_requirement_level_metrics(predictions)
    print(req_metrics[["requirement", "overall_error", "overall_pct_error", 
                       "kris_within_tolerance", "kris_within_tolerance_ratio"]].to_string(index=False))
    
    print("\n" + "=" * 80)
    print("OUTPUT FILES GENERATED:")
    print("=" * 80)
    print("1. validation_report.json")
    print("   - Contains all validation metrics in JSON format")
    print("   - Includes: accuracy metrics, summary statistics, per-KRI breakdown")
    print("   - Open with: any text editor, JSON viewer, or 'cat validation_report.json'")
    print()
    print("2. validation_report_detailed.csv")
    print("   - Contains per-requirement detailed accuracy metrics")
    print("   - Includes: errors per KRI, percentage errors, tolerance status")
    print("   - Open with: Excel, Google Sheets, or 'cat validation_report_detailed.csv'")
    print()
    print("=" * 80)
    print("HOW TO VERIFY VALIDATION:")
    print("=" * 80)
    print("1. Check console output above for summary metrics")
    print("2. Open validation_report.json for detailed metrics")
    print("3. Open validation_report_detailed.csv for per-requirement analysis")
    print("4. Look for:")
    print("   - MAE < 0.10 (good accuracy)")
    print("   - Correlation > 0.80 (strong relationship)")
    print("   - Within Tolerance > 75% (most predictions acceptable)")
    print("=" * 80)


if __name__ == "__main__":
    run_validation()
