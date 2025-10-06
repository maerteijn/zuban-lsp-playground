import asyncio
import logging
import os
from pathlib import Path

from lsprotocol import types
from pygls.lsp.client import BaseLanguageClient

logging.basicConfig()
logging.getLogger("pygls.protocol.json_rpc").setLevel(logging.DEBUG)

logger: logging.Logger = logging.getLogger(__name__)

current_dir: Path = Path(__file__).parent.absolute()
project_dir = current_dir.parent.parent.absolute()


def initialize(pid: int, workspace_dir: Path) -> types.InitializeParams:
    """
    See an example here: https://github.com/microsoft/monitors4codegen/blob/main/src/monitors4codegen/multilspy/language_servers/jedi_language_server/initialize_params.json
    """
    return types.InitializeParams(
        capabilities=types.ClientCapabilities(
            text_document=types.TextDocumentClientCapabilities(
                hover=types.HoverClientCapabilities(
                    dynamic_registration=False,
                    content_format=[
                        types.MarkupKind.Markdown,
                        types.MarkupKind.PlainText,
                    ],
                )
            )
        ),
        process_id=pid,
        client_info=types.ClientInfo(name="PyGLS client", version="0.0.1"),
        root_path=str(workspace_dir),
        trace=types.TraceValue.Verbose,
        workspace_folders=[
            types.WorkspaceFolder(uri=f"file://{workspace_dir}", name="workspace")
        ],
    )


async def lsp_send_hover():
    client: BaseLanguageClient = BaseLanguageClient(
        name="My PyGLS Client", version="0.0.1"
    )

    @client.feature(types.WINDOW_SHOW_MESSAGE)
    def show_message(client: BaseLanguageClient, params):
        logger.error(params.message)

    await client.start_io(".venv/bin/zuban", "server")

    await client.initialize_async(
        params=initialize(pid=os.getpid(), workspace_dir=project_dir)
    )

    client.initialized(params=types.InitializedParams())

    await client.text_document_hover_async(
        params=types.HoverParams(
            text_document=types.TextDocumentIdentifier(
                uri=f"file://{current_dir / 'main.py'}",
            ),
            position=types.Position(line=0, character=40),
        )
    )


def main():
    asyncio.run(lsp_send_hover())


if __name__ == "__main__":
    main()
