#!/bin/python3

# uses the plex api to grab a [series of] screenshot[s] of the user's current stream.

import os
import requests
import logging
from plexapi.myplex import MyPlexAccount
from dotenv import load_dotenv, dotenv_values
from IPython import embed

# loading vars from .env file
load_dotenv()

loglevel = os.getenv('LOGLEVEL')
match loglevel:
    case "error":
        loglevel = logging.ERROR
    case "warn":
        loglevel = logging.WARN
    case "info":
        loglevel = logging.INFO
    case "debug":
        loglevel = logging.DEBUG
    case _:
        loglevel = logging.ERROR

logger = logging.getLogger(__name__)
logging.basicConfig(level=loglevel)
logger.info("set log level %s", loglevel)

def get_server_connection():
    '''Authenticates with the info set in env and returns a PlexServer object to interact with the API.'''
    account = MyPlexAccount(os.getenv('USERNAME'), os.getenv('PASSWORD'))
    plex = account.resource(os.getenv('SERVERNAME')).connect()  # returns a PlexServer instance
    logger.info("got a server object: %s", plex)
    return plex

def get_sessions(server):
    '''Returns a list of active playback sessions on the provided server.'''
    sessions = server.sessions()
    logger.debug("got session list: %s", sessions)
    for sess in sessions:
        logger.info("Session: %s", sess)
        logger.debug("vars: %s", vars(sess))
    return sessions


if __name__ == "__main__":
    srv = get_server_connection()
    sess = None
    for session in get_sessions(srv):
        if session.user.username == os.getenv("USERDISPLAYNAME"):
            # TODO if the user has multiple sessions, this will just return the last listed
            logger.info("Found a session for user %s: %s", session._username, session)
            sess = session
    if sess == None:
        raise(NotImplementedError)
    libsec = srv.library.sectionByID(sess.librarySectionID)
    logger.info("Active session media is from library section %s", libsec)

    item = sess.source()
    logger.info("Located session item %s", item)
    duration = item.duration # seems to be ms
    offset = item.viewOffset # playback location
    media = item.media[0]
    path = None
    for part in item.iterParts():
        path = part.file
        logger.info("Set file url to %s, offset %s of total duration %s", path, offset, duration)
    embed()

