# How to Start the Application

## Quick Start

**Always run these commands together in your terminal:**

```bash
cd /Users/dheerajsajja/Documents/local\ rag/build_your_local_RAG_system
conda deactivate
source .venv/bin/activate
streamlit run Welcome.py
```

## What This Does

1. **`cd ...`** - Navigate to the project directory
2. **`conda deactivate`** - Deactivate Anaconda base environment (important!)
3. **`source .venv/bin/activate`** - Activate the virtual environment (you'll see `(.venv)` in your prompt)
4. **`streamlit run Welcome.py`** - Start the Streamlit app using the virtual environment's Python

## Important Notes

- ✅ **Always activate `.venv` before running Streamlit**
- ❌ **Don't run** `streamlit run Welcome.py` without activating the venv first
- The virtual environment has the correct NumPy version (1.26.4)
- Your system Python has NumPy 2.1.2 which causes errors

## Verify You're Using the Virtual Environment

After activating, you can verify with:

```bash
which python
# Should show: /Users/dheerajsajja/Documents/local rag/build_your_local_RAG_system/.venv/bin/python

python -c "import numpy; print(numpy.__version__)"
# Should show: 1.26.4
```

## Stopping the App

Press **Ctrl+C** in the terminal to stop Streamlit.

## Troubleshooting

If you still get NumPy errors:
1. Make sure you activated the venv (look for `(.venv)` in your terminal prompt)
2. Stop any running Streamlit processes
3. Run the commands above in order
