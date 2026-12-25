"""
Process context class.
"""

import os
import shutil

from dataclasses import dataclass
from dataclasses import field
from datetime import datetime
from pathlib import Path

import toolbox.common.toolbox_data as ToolboxData

from toolbox.tools.process_design.process_options import ProcessOptions


@dataclass
class ProcessContext:
    timestamp: str
    project_folder: str = ''
    design_filename: str = ''
    design_name: str = ''
    sch_filename: str = ''
    pcb_filename: str = ''
    pca_folder: str = ''
    output_folder: str = ''
    output_options: tuple = field(default_factory=tuple)
    bom_options: tuple = field(default_factory=tuple)

    def __repr__(self):
        output = ''
        output += f'Timestamp      : {self.timestamp}\n'
        output += f'Project folder : {self.project_folder}\n'
        output += f'Design filename: {self.design_filename}\n'
        output += f'Design name    : {self.design_name}\n'
        output += f'SCH filename   : {self.sch_filename}\n'
        output += f'PCB filename   : {self.pcb_filename}\n'
        output += f'PCA folder     : {self.pca_folder}\n'
        output += f'Output folder  : {self.output_folder}\n'
        output += f'Output options : {', '.join(self.output_options)}\n'
        output += f'BOM options    : {', '.join(self.bom_options)}\n'
        return output


def test_context():
    context = ProcessContext(timestamp=datetime.now().strftime("%Y%m%d"))
    context.design_filename = os.path.join(
        ToolboxData.KICAD_TEST_PROJECTS_PATH, 'multi_channel', 'multi_channel.kicad_pro'
    )
    context.project_folder = os.path.dirname(context.design_filename)
    context.design_name = os.path.basename(context.design_filename).replace('.kicad_pro', '')
    context.sch_filename = context.design_filename.replace('.kicad_pro', '.kicad_sch')
    context.pcb_filename = context.design_filename.replace('.kicad_pro', '.kicad_pcb')
    context.pca_folder = os.path.join(context.project_folder, 'PCA_TEST')
    context.output_folder = os.path.join(context.pca_folder, 'output')
    context.output_options = ProcessOptions.OUTPUT_OPTIONS
    context.bom_options = ProcessOptions.BOM_OPTIONS

    if not os.path.exists(context.pca_folder):
        os.makedirs(context.pca_folder)
    else:
        # Clear PCA folder
        for item in Path(context.pca_folder).iterdir():
            if item.is_file() or item.is_symlink():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)
    if not os.path.exists(context.output_folder):
        os.makedirs(context.output_folder)

    return context


if __name__ == '__main__':

    print(test_context())
