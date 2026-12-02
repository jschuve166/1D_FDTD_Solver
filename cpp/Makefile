CXX := clang++ # Use Apple's clang++ compiler to build the C++ program.
SDK_PATH := $(shell xcrun --show-sdk-path) # Find the installed macOS Software Development Kit (SDK).
CPPFLAGS := -isystem $(strip $(SDK_PATH))/usr/include/c++/v1 # Locate C++ headers; strip removes spaces before the SDK_PATH comment.
CXXFLAGS := -std=c++17 -Wall -Wextra -pedantic # Use C++17 and enable common, extra, and standards-related warnings.
SOURCES := $(wildcard *.cpp) # Collect all .cpp files directly in this directory (not subdirectories).
HEADERS := $(wildcard *.hpp *.h) # Collect headers so changes to them trigger a rebuild.

.PHONY: all run plot clean # Treat these names as actions even if files with these names exist.

all: main # Default action for plain "make": build the main executable.

main: $(SOURCES) $(HEADERS) Makefile # Rebuild if main is missing or any dependency is newer.
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(SOURCES) -o $@ # Compile and link; -o sets the output, $@ is main; start this line with a tab.

run: main # Build main if needed before running it with "make run".
	./main # Run the executable from this directory; start this line with a tab.

plot: run
	python3 ../python/E_Field_Animate.py $(PLOT_ARGS)

clean: # "make clean" removes the compiled executable.
	rm -f main # Delete main; -f tolerates a missing file; start this line with a tab.

# From the FDTD solver directory, run the compiled executable in the terminal with: ./cpp/main
