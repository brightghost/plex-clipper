# PlexClipper

PlexClipper uses the Plex API to connect to your Plex server and allow you to grab a screenshot of whatever you're currently watching. It will eventually have a WebUI where you can select the best grab out of several, so you can get just the right moment.

## Configuration

All configuration is done by setting environment variables, either at runtime or in the .env file.

Here is an example of what the .env file should contain:

    USERNAME = "myplex@email.address" # used to authenticate with the plex API; you can specify a different user to capture sessions from below
    PASSWORD = "my password"
    SERVERNAME = "servername" # the name of your server, as displayed in the top corner of the web ui https://app.plex.tv
    USERDISPLAYNAME = "ghossssh." # user whose session you want to capture; if this is you, the server owner, I believe it will always be the same as the SERVERNAME
    LOGLEVEL = "[error|warn|info|debug]" # you can omit this unless you need detailed logs for dev/debugging
