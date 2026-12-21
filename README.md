# ROB RUN Status

Updates a Discord message with the current Steam player count for app 4262460.

## Setup
1. Create a Discord webhook in your game-status channel.
2. In GitHub repository Settings → Secrets and variables → Actions, add an Actions secret named DISCORD_WEBHOOK_URL containing the webhook URL.
3. Run the ROB RUN Status workflow manually from Actions. Copy the message ID printed in its log.
4. Add an Actions variable named DISCORD_MESSAGE_ID with that ID. Subsequent runs edit the same message.

The schedule requests updates every five minutes. GitHub may delay scheduled jobs. The player count measures Steam activity, and does not establish game server availability. Public repositories can use standard GitHub-hosted runners without usage charges. Never commit the webhook URL.
