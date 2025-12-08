from setuptools import setup, find_packages

setup(
    name="drf-guardian",
    version="0.1.0",
    author="João Amaral",
    author_email="jaumdevfac@gmail.com",  
    description="Complete authentication solution for Django REST Framework",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/JVAmaralR/drf-guardian",
    packages=find_packages(exclude=["testes", "example_project"]),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Django",
        "License :: OSI Approved :: MIT License",
    ],
    python_requires=">=3.8",
    install_requires=[
        "Django>=4.0",
        "djangorestframework>=3.14.0",
        "djangorestframework-simplejwt>=5.3.0",
        "django-allauth>=0.57.0",
        "dj-rest-auth>=5.0.0",
        "PyJWT>=2.8.0",
    ],
)