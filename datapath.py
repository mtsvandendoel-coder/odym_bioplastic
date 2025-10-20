
from pathlib import Path

def datapath():

    data_path = Path.cwd().parent / '_files'

    return str(data_path)

DataPath = datapath()
