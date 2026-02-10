import asyncio

from dotenv import load_dotenv

from .MatrixBot import MatrixBot, MatrixBotConfig
from .QRRequestProcessor import (
    QRRequestType,
    process_food_request,
    qr_request_string_to_enum,
)


async def main():
    load_dotenv()

    config = MatrixBotConfig(True)
    client = MatrixBot(config)

    @client.on_command("food")
    async def on_command_food(event, *args):
        request_mode = QRRequestType.KAHLERT
        if len(args) > 0:
            request_mode = qr_request_string_to_enum(args[0])
        contents = process_food_request(request_mode)

        await client.reply(event, contents)

    await client.login()
    await client.poll_loop()


if __name__ == "__main__":
    asyncio.run(main())
