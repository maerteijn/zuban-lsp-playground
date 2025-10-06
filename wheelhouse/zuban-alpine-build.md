# Alpine build

```shell
apk add curl build-base py3-maturin git

mkdir -p /usr/local/src/rustup && cd /usr/local/src/rustup
wget https://sh.rustup.rs -O -| bash -s -- -y
. "$HOME/.cargo/env"

cd /usr/local/src
git clone --recursive https://github.com/zubanls/zuban
cd zuban && ./scripts/install-locally.sh
```

## Use with uv
```toml
[tool.uv]
index-strategy = "unsafe-first-match"

[[tool.uv.index]]
name = "wheelhouse"
url = "./wheelhouse"
format = "flat"
```

## Zed config
```json
    "zuban": {
      "binary": {
        "path": ".venv/bin/zuban",
        "arguments": ["server"]
      }
    }
```
