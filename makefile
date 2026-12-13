.PHONY: all clean archive serve

ZIP_FILE_NAME := brain.zip
DIRECTORY_PATH := brain
IGNORE_PATTERN := *__pycache__*
PYTHON_COMMAND := python3

all: clean archive serve

clean:
	rm -f $(ZIP_FILE_NAME)

archive:
	cd $(DIRECTORY_PATH) && zip -r ../$(ZIP_FILE_NAME) . -x "$(IGNORE_PATTERN)"

serve:
	${PYTHON_COMMAND} -m http.server