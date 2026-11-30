# Related work

ggwave sits in a mature neighborhood of **data-over-sound** and near-ultrasonic links. Useful references when comparing designs:

| Project / paper | Notes |
|-----------------|-------|
| Chirp.io (acquired by Sonos) | Commercial M-ary FSK data-over-sound |
| Google Nearby Messages (audio) | Near-ultrasound co-presence tokens; Getreuer et al., IEEE Trans. Multimedia, 2018 |
| Hanspach & Goetz, 2013 | Covert acoustical mesh on laptops (~20 bit/s class) |
| Deshotels, USENIX WOOT 2014 | Inaudible smartphone covert channels |
| Guri et al., MOSQUITO | Speaker-to-speaker ultrasonic air-gap links |
| This library (`ggwave`) | Multi-tone FSK + Reed-Solomon; ~8-16 bytes/s application rates |

ggwave's public value is a **small, embeddable, multi-binding** implementation with audible and ultrasonic profiles — not a claim of inventing ultrasonic FSK.
