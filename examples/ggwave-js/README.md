# ggwave-js

Live demo: https://ggwave-js.ggerganov.com

The demo sends up to 140 UTF-8 bytes in a single transmission. The limit is
in bytes, not characters: for example, `é` takes two bytes. The demo rejects
longer messages rather than letting the encoder truncate them. It does not
change the library's payload limit.
