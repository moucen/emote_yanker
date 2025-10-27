import urllib.request
import urllib.error
from pathlib import Path


emoteIds = [
    795465869496549416,
    1328725632586354781,
    1166387242906955896
]

stickerIds= [
    1371087674399789126,
    1239194283873927169,
    1151693885324656730
]

#make sure the directories exist at the specified path
saveDir = "./emotes/"
Path(saveDir+"emojis/").mkdir(parents=True, exist_ok=True)
Path(saveDir+"stickers/").mkdir(parents=True, exist_ok=True)

def _getEmote(emote_id:int, emote_format:str):
    emote_id_str= str(emote_id)
    emote_link="https://cdn.discordapp.com/emojis/"+emote_id_str+"."+emote_format + "?size=320&quality=lossless"
    urllib.request.urlretrieve(emote_link, saveDir+"emojis/"+emote_id_str+"."+emote_format)

def _getSticker(sticker_id:int, sticker_format:str):
    sticker_id_str = str(sticker_id)
    sticker_link = "https://media.discordapp.net/stickers/" + sticker_id_str + "." + sticker_format + "?size=320&quality=lossless"
    urllib.request.urlretrieve(sticker_link, saveDir+"stickers/"+sticker_id_str+"."+sticker_format)

def getEmotes (ids:list):
    for emote_id in ids:
        try:
            _getEmote(emote_id, "gif")
        except urllib.error.HTTPError:
            _getEmote(emote_id, "png")
        finally:
            print("successfully extracted " + str(emote_id))

def getStickers (ids:list):
    for sticker_id in ids:
        try:
            _getSticker(sticker_id, "gif")
        except urllib.error.HTTPError:
            _getSticker(sticker_id, "png")
        finally:
            print("successfully extracted " + str(sticker_id))

# Add headers to the request so that discord doesnt block it
opener = urllib.request.build_opener()
opener.addheaders = [('User-Agent', 'MyApp/1.0')]
urllib.request.install_opener(opener)

# Get the emotes/stickers
getEmotes(emoteIds)
getStickers(stickerIds)