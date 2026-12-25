from philh_myftp_biz.terminal import Args
from philh_myftp_biz.text import contains
from philh_myftp_biz.terminal import Log
from philh_myftp_biz.pc import Path
from typing import Generator, Type
from itertools import chain
from . import Media

def children[T](dir, clazz:Type[T]):

    path = Path(f'E:/Plex/Media/{dir}/')

    dirs = filter(
        lambda p: \
            contains.any(p.name, Args['filter']) and \
            contains.all(p.name, list("()")),
        path.children
    )

    for path in dirs:

        item = clazz(
            title = path.name.split(' (')[0],
            year = int(path.name.split('(')[1].split(')')[0])
        )

        if path.is_file:
            item.finish = path.delete

        if not item.exists:
            yield item

def notexists[T](items:list[T]) -> 'filter[T]':
    return filter(lambda e: not e.exists, items)

Movies: Generator[Media.Movie, None, None] = children('Movies', Media.Movie)

def Shows() -> Generator[Media.Episode, None, None]:
    for show in children('Shows', Media.Show):
        for season in notexists(show.seasons):
            season.start()
            yield from notexists(season.episodes)

Missing = chain(Movies, Shows())

