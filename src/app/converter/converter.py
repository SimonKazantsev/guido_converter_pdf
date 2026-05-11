import subprocess
from pathlib import Path

class PDFConverter:
    def convert_musicxml_to_lilypond(self, input_xml):
        output_ly = Path(input_xml).stem + '.ly'
        command = ['musicxml2ly', '-o', output_ly, input_xml]
        subprocess.run(command, check=True)
        return output_ly

    def compile_lilypond_to_pdf(self, input_ly):
        output_pdf = Path(input_ly).stem
        command = ['lilypond', '--output', output_pdf, input_ly]
        subprocess.run(command)
        return output_pdf + '.pdf'