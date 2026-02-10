import asyncio

from dotenv import load_dotenv

from .BotMessageStorage import get_food_about_message, get_food_help_message
from .Database import Database
from .MatrixBot import MatrixBot, MatrixBotConfig
from .QRRequestProcessor import (
    QRRequestType,
    process_food_request,
    qr_request_string_to_enum,
)


async def main():
    db: Database = Database("bot.db")

    load_dotenv()

    config = MatrixBotConfig(True)
    client = MatrixBot(config)

    @client.on_command("food")
    async def on_command_food(event, *args):
        request_mode = QRRequestType.KAHLERT
        if len(args) > 0:
            match args[0].lower():
                case "help":
                    await client.reply(event, get_food_help_message())
                    return
                case "about":
                    await client.reply(event, get_food_about_message())
                    return
                case _:
                    pass

            request_mode = qr_request_string_to_enum(args[0])
            db.update_foodqr_default(event.sender, args[0])
        else:
            saved_mode = db.get_foodqr_default(event.sender)
            saved_mode = saved_mode if saved_mode else "kv"
            request_mode = qr_request_string_to_enum(saved_mode)

        contents = process_food_request(request_mode)

        await client.reply(event, contents)

    await client.login()
    await client.poll_loop()


if __name__ == "__main__":
    asyncio.run(main())
