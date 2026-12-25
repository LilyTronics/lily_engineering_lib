"""
Create and save a import file for the ERP system.
"""

import os

import toolbox.common.toolbox_data as ToolboxData

from toolbox.common.gui.dialogs import show_save_file_dialog


def create_erp_import_file(part_name, lily_id, purchase_info='', parent_view=None, filename=None):
    import_template = os.path.join(ToolboxData.TEMPLATES_PATH, 'erp_import_product.csv')
    with open(import_template, 'r', encoding='utf-8') as fp:
        content = fp.read()

    name = part_name.replace('mec_', '').replace('_', ' ')
    content = (
        content.replace('KICAD_NAME', name)
        .replace('LILY_ID', lily_id)
        .replace('PURCHASE_DESCRIPTION', purchase_info)
    )

    if filename is None:
        filename = show_save_file_dialog(
            parent_view, 'Save ERP import file', 'CSV files (*.csv)', 'csv'
        )
    if filename is not None:
        with open(filename, 'w', encoding='utf-8') as fp:
            fp.write(content)


if __name__ == '__main__':

    from PySide6.QtWidgets import QApplication


    app = QApplication([])

    create_erp_import_file('bjt_npn_BC850B_sot23', '1234-12345', 'NXP - BC850B')
