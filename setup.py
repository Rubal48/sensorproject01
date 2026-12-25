from setuptools import find_packages,setup
from typing import List

HYPEN_E_DOTE='-e.'
def get_requirements(file_path:str)->List[str]:
    requiremts=[]
    with open(file_path) as file_obj:
        requiremts=file_obj.readlines()
        requiremts=[req.replace("\n","") for req in requiremts]
        return requiremts
    if HYPEN_E_DOTE in requiremts:
        requiremts.remove(HYPEN_E_DOTE)
        return requiremts
setup(
    name='Fault Detection',
    version='0.0.1',
    author='Rubal',
    author_mail='rubals7777@gmail.com',
    install_requirements=get_requirements('requirements.txt'),
    packages=find_packages()
)