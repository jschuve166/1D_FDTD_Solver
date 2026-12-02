CXXFLAGS += -std=c++17 -Wall -Wextra -pedantic
VENV_PYTHON := $(wildcard ../.venv/bin/python)
PYTHON ?= $(if $(VENV_PYTHON),$(VENV_PYTHON),python3)
SOURCES := $(wildcard *.cpp)
HEADERS := $(wildcard *.hpp *.h)
SOLVER := build/main

.PHONY: all main run plot preview save clean

all: main

main: $(SOLVER)

$(SOLVER): $(SOURCES) $(HEADERS) Makefile
	mkdir -p $(@D)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) $(SOURCES) $(LDLIBS) -o $@

run: $(SOLVER)
	./$(SOLVER)

preview: PLOT_ARGS ?= --nosave
save: PLOT_ARGS ?= --save --no-show
plot preview save: run
	"$(PYTHON)" ../python/E_Field_Animate.py $(PLOT_ARGS)

clean:
	rm -f $(SOLVER)
