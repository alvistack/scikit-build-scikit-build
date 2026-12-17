from setuptools import setup

setup(
    name='scikit-build',
    version='1.0.1',
    description='Improved build system generator for Python C/C++/Fortran/Cython extensions',
    author='The scikit-build team',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Natural Language :: English',
        'Programming Language :: Python :: 3 :: Only',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
        'Typing :: Typed',
    ],
    install_requires=[
        'scikit-build-core[setuptools]>=1.0',
    ],
    entry_points={
        'cmake.module': [
            'skbuild = skbuild.resources:cmake_module_dir',
        ],
    },
    packages=[
        'skbuild',
        'skbuild.resources',
        'skbuild.resources.cmake',
        'skbuild.resources.empty',
    ],
)
