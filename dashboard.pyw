{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "fd2e5305-a2aa-4185-90ca-c228142be890",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Index(['company', 'location', 'total_laid_off', 'date', 'percentage_laid_off',\n",
       "       'industry', 'source', 'stage', 'funds_raised', 'country', 'date_added'],\n",
       "      dtype='object')"
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import pandas as pd\n",
    "\n",
    "df = pd.read_csv(\"layoffs.csv\")\n",
    "df.head()\n",
    "df.columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "1d835f72-df86-4c1d-bd25-56054046ba1e",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-06-07 13:03:03.574 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.632 \n",
      "  \u001b[33m\u001b[1mWarning:\u001b[0m to view this Streamlit app on a browser, run it with the following\n",
      "  command:\n",
      "\n",
      "    streamlit run /opt/conda/envs/anaconda-2025.12-py312/lib/python3.12/site-packages/ipykernel_launcher.py [ARGUMENTS]\n",
      "2026-06-07 13:03:03.633 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.634 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.636 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.637 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.638 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.638 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.639 Session state does not function when running a script without `streamlit run`\n",
      "2026-06-07 13:03:03.640 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.642 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.642 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.649 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.650 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.651 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.688 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.689 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.690 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.691 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.693 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:03.695 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:04.075 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:04.076 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-07 13:03:04.077 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "\n",
    "# -----------------------------\n",
    "# LOAD DATA\n",
    "# -----------------------------\n",
    "df = pd.read_csv(\"layoffs.csv\")\n",
    "\n",
    "# -----------------------------\n",
    "# CLEAN DATE COLUMN\n",
    "# -----------------------------\n",
    "df['date'] = pd.to_datetime(df['date'], errors='coerce')\n",
    "\n",
    "# Create a YYYY-MM month column\n",
    "df['month_period'] = df['date'].dt.to_period('M').astype(str)\n",
    "\n",
    "# -----------------------------\n",
    "# UI LAYOUT\n",
    "# -----------------------------\n",
    "st.title(\"Layoff Dashboard (Working Version)\")\n",
    "\n",
    "# Month selector\n",
    "months = sorted(df['month_period'].dropna().unique())\n",
    "selected_month = st.selectbox(\"Select Month\", months)\n",
    "\n",
    "# Filter by month\n",
    "filtered = df[df['month_period'] == selected_month]\n",
    "\n",
    "# -----------------------------\n",
    "# DISPLAY COMPANIES\n",
    "# -----------------------------\n",
    "st.subheader(f\"Companies with Layoffs in {selected_month}\")\n",
    "st.dataframe(filtered[['company', 'total_laid_off', 'industry', 'location']])\n",
    "\n",
    "# -----------------------------\n",
    "# BAR CHART\n",
    "# -----------------------------\n",
    "st.subheader(\"Layoff Count by Company\")\n",
    "company_counts = filtered['company'].value_counts().reset_index()\n",
    "company_counts.columns = ['company', 'layoff_count']\n",
    "st.bar_chart(company_counts.set_index('company'))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "aa8a0654-fdbf-4a24-b467-def2b63bd0fb",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "anaconda-2025.12-py312",
   "language": "python",
   "name": "conda-env-anaconda-2025.12-py312-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.12"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
