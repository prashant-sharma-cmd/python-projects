import pandas as pd
from fpdf import FPDF
import glob
from pathlib import Path

from pandas.core.computation.align import align_terms

# Create a list containing files paths
filepaths = glob.glob("animals/*.txt")

# Generate a PDF file
pdf = FPDF("P", "mm", "A4")

# Loop through all the text files
for filepath in filepaths:

    # Get the filename
    filename = Path(filepath).stem

    # Add a page in the PDF file
    pdf.add_page()

    # Insert the animal's name into the file
    pdf.set_font(family="Times", size=20, style="B" )
    pdf.cell(w=50,h=12,txt=f"{filename.capitalize()}", ln=1)

    # Read the datafiles and store in variable
    with(open(filepath, "r")) as f:
        content = f.read()

    # Adding the animal's description
    pdf.set_font(family="Times", size=12)
    pdf.multi_cell(w=0, h=6, txt=f"{content}")

# Produce the final pdf file
pdf.output("output.pdf")

