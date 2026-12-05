# Windows (Git Bash) で C/C++ 拡張を MSVC で build する前に source する: . tools/env_msvc.sh
# setuptools<81 は VS 18 を自動検出できないため、vcvars64.bat の環境を取り込んで SDK 指定で build させる
export PATH="/c/Program Files (x86)/Microsoft Visual Studio/Installer:$PATH" # vcvars 内でも vswhere を使う
vs=$(vswhere.exe -latest -products '*' \
    -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath | tr -d '\r')
while IFS='=' read -r k v; do
    case "$k" in
    PATH) export PATH="$(cygpath -p "$v"):$PATH" ;;
    INCLUDE | LIB | LIBPATH | VCToolsInstallDir | WindowsSdkDir | WindowsSDKVersion | VSCMD_ARG_TGT_ARCH) export "$k=$v" ;;
    esac
done < <(MSYS_NO_PATHCONV=1 cmd /d /c call "$vs\\VC\\Auxiliary\\Build\\vcvars64.bat" ">nul" "&&" set | tr -d '\r')
export DISTUTILS_USE_SDK=1 MSSdk=1
# praat-parselmouth 0.4.7 同梱の pybind11 2.6.2 は MSVC 14.5x (v145) で build 不可
export CMAKE_GENERATOR_TOOLSET=v143
unset vs k v
