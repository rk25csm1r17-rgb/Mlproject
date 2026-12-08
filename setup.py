from setuptools import find_packages,setup
from typing import List
from pathlib import Path

def get_requirements(file_path: str) -> List[str]:
    '''
        this function will return the list of requirements
    '''
    with open(Path(__file__).parent / file_path) as file_obj:
        requirements = [requirement.strip() for requirement in file_obj]
    return [requirement for requirement in requirements if requirement and not requirement.startswith("-e ")]

setup(
    name="mlproject",
    version="0.0.1",
    author="ravi",
    author_email="rk25csm1r17@student.nitw.ac.in",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')

)