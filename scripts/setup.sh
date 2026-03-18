#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   bash scripts/setup.sh
#   CONDA_ENV_NAME=pylsl-learning bash scripts/setup.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${ROOT_DIR}"

if ! command -v conda >/dev/null 2>&1; then
	echo "Error: conda is required but not found in PATH."
	echo "Install Miniconda/Anaconda first, then re-run this script."
	exit 1
fi

eval "$(conda shell.bash hook)"

ENV_NAME="${CONDA_ENV_NAME:-pylsl-learning}"

if ! conda env list | awk '{print $1}' | grep -Fxq "${ENV_NAME}"; then
	conda create -y -n "${ENV_NAME}" python=3.10
fi

conda activate "${ENV_NAME}"

# Install liblsl and a compatible C++ runtime from conda-forge.
conda install -y -c conda-forge liblsl libstdcxx-ng

python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt -r requirements-dev.txt

LIBLSL_PATH="${CONDA_PREFIX}/lib/liblsl.so"
if [[ -f "${LIBLSL_PATH}" ]]; then
	mkdir -p "${CONDA_PREFIX}/etc/conda/activate.d" "${CONDA_PREFIX}/etc/conda/deactivate.d"

	cat > "${CONDA_PREFIX}/etc/conda/activate.d/pylsl.sh" <<EOF
#!/usr/bin/env bash
export PYLSL_LIB="${LIBLSL_PATH}"
EOF

	cat > "${CONDA_PREFIX}/etc/conda/deactivate.d/pylsl.sh" <<'EOF'
#!/usr/bin/env bash
unset PYLSL_LIB
EOF

	chmod +x "${CONDA_PREFIX}/etc/conda/activate.d/pylsl.sh" "${CONDA_PREFIX}/etc/conda/deactivate.d/pylsl.sh"
fi

echo "Environment ready."
echo "Conda env: ${ENV_NAME}"
echo "Python: $(python -c 'import sys; print(sys.executable)')"
echo "PYLSL_LIB: ${LIBLSL_PATH}"
echo "Next: conda activate ${ENV_NAME} && python src/chapter1/sender.py"
