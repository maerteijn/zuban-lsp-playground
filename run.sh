#!/bin/bash
docker build . -f docker/Dockerfile  -t zuban-lsp-playground
docker run --rm --entrypoint /bin/bash -ti --mount type=bind,source=$PWD,target=$PWD --workdir $PWD zuban-lsp-playground -c 'uv sync --link-mode=copy && uv run lsp_client'
