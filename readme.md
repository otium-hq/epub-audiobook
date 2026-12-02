# Epub Audiobook 🎧

![](https://img.shields.io/gitlab/pipeline-status/otium-hq/epub-audiobook?branch=main&logo=gitlab)
![](https://gitlab.com/otium-hq/epub-audiobook/badges/main/coverage.svg)
![](https://img.shields.io/badge/3.13.2-gray?logo=python)

## 📖 About

Turns an epub into an m4b audiobook with local text-to-speech on the tower, then drops it into Audiobookshelf. See the [system](../otium/readme.md).

## Diagrams

```plantuml
participant epub_audiobook
participant speech
participant audiobookshelf

epub_audiobook -> epub_audiobook: split epub into chapters
loop each chapter
    epub_audiobook -> speech: text
    speech --> epub_audiobook: audio
end
epub_audiobook -> epub_audiobook: join chapters into m4b
epub_audiobook -> audiobookshelf: m4b + cover + chapter marks
```
