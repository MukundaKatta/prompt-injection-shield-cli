from setuptools import setup
setup(
    name="prompt-injection-shield-cli",
    version="0.1.0",
    description="CLI wrapper for prompt-injection-shield-py: scan a file or stdin for prompt-injection patterns.",
    author="Mukunda Rao Katta",
    author_email="mukunda.vjcs6@gmail.com",
    url="https://github.com/MukundaKatta/prompt-injection-shield-cli",
    py_modules=["pis_cli"],
    install_requires=["prompt-injection-shield-py>=0.1.0"],
    entry_points={"console_scripts": ["pis-scan=pis_cli:main"]},
    license="MIT",
    python_requires=">=3.8",
)
