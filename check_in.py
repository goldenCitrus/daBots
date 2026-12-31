
CHECK_IN_CHANNEL = {"check-in"}

def check_in(info):
     if info.reaction.message.channel.name in CHECK_IN_CHANNEL:
          