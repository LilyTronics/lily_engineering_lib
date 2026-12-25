"""
Process a KiCad design.
"""

import os
import shutil

from datetime import datetime
from pathlib import Path

from toolbox.common.checkers.design_checker import DesignChecker
from toolbox.common.models.show_messages import show_messages

from toolbox.tools.process_design.copy_design import copy_design
from toolbox.tools.process_design.output_generator import OutputGenerator
from toolbox.tools.process_design.process_context import ProcessContext


def process_design(design_filename, output_options, bom_options, logger):
    report = ['Process design\n']
    logger('Process design\n')

    context = ProcessContext(timestamp=datetime.now().strftime("%Y%m%d"))
    context.design_filename = design_filename
    context.project_folder = os.path.dirname(context.design_filename)
    context.design_name = os.path.basename(context.design_filename).replace('.kicad_pro', '')
    context.sch_filename = context.design_filename.replace('.kicad_pro', '.kicad_sch')
    context.pcb_filename = context.design_filename.replace('.kicad_pro', '.kicad_pcb')
    context.pca_folder = os.path.join(context.project_folder, f'PCA_{context.timestamp}')
    context.output_folder = os.path.join(context.pca_folder, 'output')
    context.output_options = output_options
    context.bom_options = bom_options

    logger(str(context))
    report.extend(str(context).split('\n'))

    # Clear or create PCA folder
    if not os.path.exists(context.pca_folder):
        os.makedirs(context.pca_folder)
    else:
        for item in Path(context.pca_folder).iterdir():
            if item.is_file() or item.is_symlink():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)

    # Create output folder
    os.makedirs(context.output_folder)

    # Check design
    DesignChecker.stdout = logger
    messages = DesignChecker.run(context.project_folder)
    report.append('Desing check results:')
    report.extend(show_messages(messages, print_output=False))
    report.append('')

    # Generate output
    OutputGenerator.run(context, report, logger)

    # Copy design files
    copy_design(context, report, logger)

    report_filename = os.path.join(context.pca_folder, f"{context.timestamp}_process_report.txt")
    with open(report_filename, 'w', encoding='utf-8') as fp:
        fp.write('\n'.join(report) + '\n')
    logger(f'Result are written to: {report_filename}')


if __name__ == '__main__':

    import toolbox.common.toolbox_data as ToolboxData

    from toolbox.tools.process_design.process_options import ProcessOptions


    process_design(
        os.path.join(
            ToolboxData.KICAD_TEST_PROJECTS_PATH, 'multi_channel', 'multi_channel.kicad_pro'
        ),
        ProcessOptions.OUTPUT_OPTIONS,
        ProcessOptions.BOM_OPTIONS,
        print
    )
