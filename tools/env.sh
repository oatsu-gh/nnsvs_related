# C/C++ 拡張を build する前に source する: . tools/env.sh
root=$(cd "$(dirname "${BASH_SOURCE:-$0}")/.." && pwd)
export CC="$root/tools/zig_cc/cc" CXX="$root/tools/zig_cc/c++"
# cmake / ninja (scikit-build 系の build で必要)
export PATH="$root/.venv/bin:$PATH"
