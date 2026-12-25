import setuptools


version = "0.3.0"

if __name__ == "__main__":
    with open("README.md", "r") as rdme:
        long_description = rdme.read()
        

    setuptools.setup(
        name = "lms-api-wrapper",
        version = version,
        description = "Unofficial Python wrapper for the LMStudio-API ",
        long_description=long_description,
        long_description_content_type="text/markdown",
        packages=setuptools.find_packages(where="src"),
        package_dir={"": "src"},
        python_requires=">=3.11",
        author="FuchsCrafter",
        classifiers = [
            "Programming Language :: Python :: 3",
            "Operating System :: OS Independent"
        ],
        install_requires=["requests"]
    )