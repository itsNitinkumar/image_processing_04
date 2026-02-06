#!/bin/bash
# Run all lab steps sequentially

echo "====================================="
echo "Image Processing Lab 4: 2-D DFT"
echo "====================================="
echo ""

if [ -d ".venv" ]; then
    PYTHON=".venv/bin/python"
else
    PYTHON="python3"
fi

echo "Step 1: Generating 8x8 DFT basis..."
$PYTHON src/step1.py
echo "✓ Step 1 complete"
echo ""

echo "Step 2: Creating rectangle image..."
echo "Please enter rectangle parameters:"
$PYTHON src/step2.py
echo "✓ Step 2 complete"
echo ""

echo "Step 3: Computing 2-D DFT..."
$PYTHON src/step3.py
echo "✓ Step 3 complete"
echo ""

echo "Step 4: Computing centered DFT..."
$PYTHON src/step4.py
echo "✓ Step 4 complete"
echo ""

echo "====================================="
echo "All steps completed successfully!"
echo "====================================="
echo ""
echo "Generated files:"
ls -lh *.png *.npy 2>/dev/null | awk '{print "  -", $9, "("$5")"}'
echo ""
echo "View combined results:"
echo "  python view_results.py"
