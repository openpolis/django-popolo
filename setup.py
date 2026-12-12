#!/usr/bin/env python
from setuptools import find_namespace_packages, setup

import popolo

setup(
    name="django-popolo",
    version=popolo.__version__,
    author="Guglielmo Celata",
    author_email="guglielmo@openpolis.it",
    # tutti i sottopacchetti (behaviors, migrations, management, utils, tests): con il solo "popolo" un'installazione
    # non modificabile (pip senza -e, uv) restava senza modelli di base, migrazioni e comandi
    packages=find_namespace_packages(include=["popolo", "popolo.*"]),
    include_package_data=True,
    url='https://gitlab.depp.it/openpolis/django-popolo',
    project_urls={
        'Source': 'https://gitlab.depp.it/openpolis/django-popolo',
        'Mirror': 'https://github.com/openpolis/django-popolo'
    },
    license="AGPL-3.0",
    description=popolo.__doc__,
    classifiers=[
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Intended Audience :: Developers",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Framework :: Django",
        "Framework :: Django :: 3.2",
        "Framework :: Django :: 4.2",
        "Framework :: Django :: 5.2",
        "License :: OSI Approved :: GNU Affero General Public License v3",
        "Development Status :: 4 - Beta",
        "Operating System :: OS Independent",
    ],
    long_description=open("./README.md").read(),
    long_description_content_type="text/markdown",
    zip_safe=False,
    python_requires=">=3.8",
    install_requires=(
        # Package requirements (pin major versions)
        "django>=3.2,<6",  # Django 3.2, 4.2 e 5.2 LTS - https://github.com/django/django
        "django-autoslug<2",  # https://github.com/justinmayer/django-autoslug
        "django-model-utils<6",  # https://github.com/jazzband/django-model-utils
    ),
    extras_require={
        "test": (
            # Test requirements
            "faker",  # https://github.com/joke2k/faker
            "factory_boy",  # https://github.com/FactoryBoy/factory_boy
        ),
        "dev": (
            # Development requirements
            "black",  # https://github.com/psf/black
            "coverage",  # https://github.com/nedbat/coveragepy
        ),
    },
)
