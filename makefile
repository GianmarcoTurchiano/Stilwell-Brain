.PHONY: all clean archive serve

BRAIN_ZIP := brain.zip
BRAIN_DIR := brain
IGNORE_PATTERN := *__pycache__*
PYTHON_CMD := python3
MANIFEST_SCRIPT := manifest.py
SAMPLES_DIR = ./samples

all: manifest clean archive serve

clean:
	rm -f $(BRAIN_ZIP)

archive:
	cd $(BRAIN_DIR) && zip -r ../$(BRAIN_ZIP) . -x "$(IGNORE_PATTERN)"

manifest:
	${PYTHON_CMD} ${SAMPLES_DIR}/${MANIFEST_SCRIPT}

serve:
	${PYTHON_CMD} -m http.server