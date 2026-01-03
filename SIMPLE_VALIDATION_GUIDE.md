# Simple Guide: How to Use Validation

## Step 1: Understand What You Need

You need **two things**:
1. **Your model's predictions** (from KIBO-RA)
2. **Ground truth** (expert assessments - the "correct" answers)

## Step 2: Run the Validation

### Option A: Use Your Actual Data

1. Open `validate_kibo_ra.py` in a text editor
2. Make sure the `GROUND_TRUTH` dictionary has your expert assessments
3. Make sure the `REQUIREMENTS` list has your requirement texts
4. Run: `python validate_kibo_ra.py`
5. Check the output files that are created

### Option B: Test with Example Data

1. Just run: `python test_validation.py`
2. This uses example data to show you how it works
3. Check the output files that are created

## Step 3: What Happens When You Run It?

When you run either script:

1. **Console shows**: Summary of results printed to screen
2. **JSON file created**: `validation_report.json` (or `test_validation_report.json`)
3. **CSV file created**: `validation_report_detailed.csv` (or `test_validation_report_detailed.csv`)

## Step 4: View the Results

### View in Console
Just look at the output when you run the script - it prints everything!

### View JSON File
- Open `validation_report.json` in any text editor
- Or use: `type validation_report.json` (Windows) or `cat validation_report.json` (Linux/Mac)

### View CSV File
- Open `validation_report_detailed.csv` in Excel
- Or use: `type validation_report_detailed.csv` (Windows) or `cat validation_report_detailed.csv` (Linux/Mac)

## Still Confused?

**Just run this one command:**
```bash
python test_validation.py
```

Then look at:
1. The output printed on screen
2. The files `test_validation_report.json` and `test_validation_report_detailed.csv` that are created

That's it! The test script shows you everything.




