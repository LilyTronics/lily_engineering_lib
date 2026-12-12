"""
Toolbox data container.
"""

import os

ROOT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), *['..'] * 2))

# KiCad paths
KICAD_PATH = os.path.join(ROOT_PATH, 'kicad')
KICAD_FOOTPRINTS_LIB_PATH = os.path.join(KICAD_PATH, 'lily_footprints.pretty')
KICAD_SYMBOLS_LIB_PATH = os.path.join(KICAD_PATH, 'lily_symbols', 'lily_symbols.kicad_sym')
KICAD_3D_MODELS_PATH = os.path.join(KICAD_PATH, '3d_models')
KICAD_TEST_PROJECTS_PATH = os.path.join(KICAD_PATH, 'test_projects')
KICAD_LIB_TEST_PROJECTS_PATH = os.path.join(KICAD_TEST_PROJECTS_PATH, 'lib_test')
KICAD_DESIGN_BLOCKS_PATH = os.path.join(KICAD_PATH, 'lily_design_blocks.kicad_blocks')
KICAD_DATASHEET_BASE_URL = 'https://lilytronics.github.io/lily_engineering_lib/datasheets/'
# Templates
TEMPLATES_PATH = os.path.join(ROOT_PATH, 'toolbox', 'common', 'templates')


if __name__ == '__main__':

    print('Root path             :', ROOT_PATH)
    print('KiCad footprints lib path   :', KICAD_FOOTPRINTS_LIB_PATH)
    print('KiCad symbols lib path      :', KICAD_SYMBOLS_LIB_PATH)
    print('KiCad 3D models path        :', KICAD_3D_MODELS_PATH)
    print('KiCad test projects path    :', KICAD_TEST_PROJECTS_PATH)
    print('KiCad lib test projects path:', KICAD_LIB_TEST_PROJECTS_PATH)
    print('KiCad design blocks path    :', KICAD_DESIGN_BLOCKS_PATH)
    print('Templates path              :', TEMPLATES_PATH)
