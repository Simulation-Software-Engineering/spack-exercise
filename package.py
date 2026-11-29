# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class SpackExercise(CMakePackage):
    """A small C++ example application that builds an executable and a
    library with CMake and demonstrates the packaging of version-dependent
    dependencies with Spack."""

    homepage = "https://simulation-software-engineering.github.io/homepage/"
    url = "https://github.com/Simulation-Software-Engineering/spack-exercise/archive/refs/tags/v0.1.0.tar.gz"
    git = "https://github.com/Simulation-Software-Engineering/spack-exercise.git"
    maintainers("dogukangundemir")

    license("MIT")

    version("main", branch="main")
    version("0.3.0", sha256="94a017921b35be2a49580b51f1a5689f211f92aece4861f5993663c067e8483c")
    version("0.2.0", sha256="78cd3a5df770dd34dd2dd8a092e9c07214079a192ff7feefc479989f8d078fcf")
    version("0.1.0", sha256="d336ea7954fc019f0d2cf1b6cbcfce7cb8b4d68fb3c103766fa9c950054a26ae")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("boost@1.65.1:", when="@0.2.0:")
    depends_on("yaml-cpp@0.7.0", when="@0.3.0:")

    def patch(self):
        # The 0.1.0 release archive still compiles the library from sources
        # that require yaml-cpp although the release itself does not depend
        # on it. Build only the executable for this version.
        if self.spec.satisfies("@0.1.0"):
            filter_file(
                r"^add_library\(spackexamplelib",
                "# add_library(spackexamplelib",
                "CMakeLists.txt",
            )
            filter_file(
                r"^install\(TARGETS spackexample spackexamplelib",
                "install(TARGETS spackexample",
                "CMakeLists.txt",
            )
