# run_demo.sh
# Windows PowerShell compatible commands

echo "Starting Demo..."

# 1. Generate Data
echo "Generating Data..."
python src/generate_data.py

# 2. Run Pipeline
echo "Running Pipeline..."
python src/pipeline.py

# 3. Verify
echo "Verifying Results..."
python tests/verify.py

# 4. Show Summary
echo "Demo Complete. Here is the Weekly Summary:"
type reports\weekly_summary.csv
