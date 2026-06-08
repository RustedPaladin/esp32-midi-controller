from time import ticks_ms 


def log(msg, prefix = 'INFO', timestamping = False):
    if timestamping:
        timestamp = f'[{ticks_ms()}]'
    else:
        timestamp = ''

    print(f'[{prefix}]{timestamp} {msg}')