"""
Options class for the process options.
"""

from dataclasses import dataclass


@dataclass
class ProcessOptions:

    OUTPUT_OPTIONS = (
        'Schematics to PDF',
        'Bill of materials (BOM)',
        'Gerbers and drill data',
        'Position data',
        'PCB placement to PDF',
        'ODB+',
        'PCB 3D model (step)'
    )

    BOM_OPTIONS = (
        'General',
        'LilyTronics ERP',
        'JLCPCB'
    )


if __name__ == '__main__':

    print(ProcessOptions.OUTPUT_OPTIONS)
    print(ProcessOptions.BOM_OPTIONS)
