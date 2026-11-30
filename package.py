from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class SpackExercise(CMakePackage):
    """Spack packaging exercise."""

    homepage = "https://simulation-software-engineering.github.io/homepage/"
    url = "https://github.com/Simulation-Software-Engineering/spack-exercise/archive/refs/tags/v0.1.0.tar.gz"
    git = "https://github.com/Simulation-Software-Engineering/spack-exercise.git"

    maintainers("Hatim-Merchant")

    license("MIT", checked_by="Hatim-Merchant")

    version("main", branch="main")
    version("0.3.0", sha256="94a017921b35be2a49580b51f1a5689f211f92aece4861f5993663c067e8483c")
    version("0.2.0", sha256="78cd3a5df770dd34dd2dd8a092e9c07214079a192ff7feefc479989f8d078fcf")
    version("0.1.0", sha256="d336ea7954fc019f0d2cf1b6cbcfce7cb8b4d68fb3c103766fa9c950054a26ae")

    depends_on("cxx", type="build")
    depends_on("c", type="build")
    depends_on("boost@1.65.1:", when="@0.2.0:")
    depends_on("yaml-cpp@0.7.0", when="@0.3.0:")

    @when("@0.1.0")
    def patch(self):
        filter_file(" yamlParser/yamlParser.cpp", "", "CMakeLists.txt")
