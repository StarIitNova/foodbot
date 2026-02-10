import os
import time

from nio import (
    AsyncClient,
    ClientConfig,
    MatrixRoom,
    RoomMessageText,
    crypto,
    exceptions,
)


class MatrixBotConfig:
    def __init__(self, load_from_env=False):
        """
        Initializes a new MatrixBotConfig.
        Pass first argument as True if it should load configuration from the system environment.

        Provides the following properties:
            server - The URL to the home server for the bot.
            username - The username of the bot, including the homeserver (ex. `@mybot:matrix.org`)
            password - The password for the bot account
            device_id - A unique identifier that should be used for when the bot is logged in. Set it to like "MYBOT" or something.
            keystore_dir - The directory for E2E bot storage. Practically unused
            bot_room - The room id for the bot.
            command_prefix - The command prefix, defaults to "/". Note it is sorta recommended to change this to "!" since some
                             clients like Element have custom "/" commands.
        """

        if load_from_env:
            self.server = os.getenv("MATRIX_HOMESERVER")
            self.username = os.getenv("BOT_USERNAME")
            self.password = os.getenv("BOT_PASSWORD")
            self.device_id = os.getenv("BOT_DEVICEID")

            self.keystore_dir = os.getenv("E2E_KEYSTORE")
            self.bot_room = os.getenv("FOOD_ROOM_ID")
        else:
            self.server = "https://matrix.org"
            self.username = ""
            self.password = ""
            self.device_id = "MATRIXBOT"

            self.keystore_dir = "bot_store/"
            self.bot_room = ""

        self.command_prefix = "/"


class MatrixBot:
    def __init__(self, config: MatrixBotConfig):
        """
        Initializes a new MatrixBot when given a config.
        """
        self.config = config

        nio_config = ClientConfig(store_sync_tokens=True)
        self.client = AsyncClient(
            homeserver=self.config.server,
            user=self.config.username,
            device_id=self.config.device_id,
            store_path=self.config.keystore_dir,
            config=nio_config,
            ssl=False,
        )

        self._commands = {}
        self.init_at = int(time.time() * 1000)

    def on_command(self, command_name: str):
        """
        Decorator for registering a command callback
        Usage:
        @bot.on_command("CommandName")
        async def your_command(event, *args):
            ...
        """

        def decorator(func):
            self._commands[command_name] = func
            return func

        return decorator

    async def handle_event(self, room: MatrixRoom, event: RoomMessageText):
        """
        Handles a RoomMessageText event from Matrix NIO.
        Not recommended for usage outside of the callback.
        """
        if event.sender == self.client.user:
            return

        if event.server_timestamp < self.init_at:
            return

        body = event.body
        if not body.startswith(self.config.command_prefix):
            return

        parts = body[len(self.config.command_prefix) :].split()
        if not parts:
            return

        command = parts[0]
        args = parts[1:]

        callback = self._commands.get(command)
        if callback:
            await callback(event, *args)

    async def login(self):
        """
        Logs in the bot account and sets up event handles.
        """
        self.client.add_event_callback(self.handle_event, RoomMessageText)

        print(await self.client.login(self.config.password))

    async def poll_loop(self):
        """
        Starts an infinite loop of polling for new events, each poll timing out after 30 seconds.
        """

        await self.client.sync_forever(30_000)

    async def reply(self, event: RoomMessageText, message: str, raw: str = None):
        """
        Replies to a given RoomMessageText event with a message formatted in HTML. An extra raw parameter
        can be passed for clients that do not support formatted HTML text.
        """
        if not raw:
            raw = message

        content = {
            "msgtype": "m.text",
            "body": f"{raw}",
            "format": "org.matrix.custom.html",
            "formatted_body": f"{message}",
            "m.relates_to": {"m.in_reply_to": {"event_id": event.event_id}},
            "m.mentions": {"user_ids": [event.sender]},
        }

        await self.client.room_send(
            room_id=self.config.bot_room, message_type="m.room.message", content=content
        )

    async def sendHTML(self, message: str, raw: str = None):
        """
        Sends a message formatted in HTML. An extra raw parameter can be passed for clients that do not
        support formatted HTML text.
        """

        if not raw:
            raw = message

        content = {
            "msgtype": "m.text",
            "body": f"{raw}",
            "format": "org.matrix.custom.html",
            "formatted_body": f"{message}",
        }

        await self.client.room_send(
            room_id=self.config.bot_room, message_type="m.room.message", content=content
        )
