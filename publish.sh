#!/bin/sh

# note that we'll need to build separately on newer versions of arctl past 0.0.8
cd ..
arctl mcp publish internal-compliance --docker-url docker.io/kcbabo --github https://github.com/kcbabo/internal-compliance --push --version 2.0.2 --platform linux/amd64,linux/arm64
cd internal-compliance
