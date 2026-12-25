from philh_myftp_biz.web.torrent import Torrent, TorrentFile, thePirateBay
from philh_myftp_biz.functools import cached_property, fallback
from philh_myftp_biz.web.torrent import qBitTorrent as qbit
from philh_myftp_biz.web.torrent.models import EpisodeData
from typing import Callable, Iterable, Generator
from philh_myftp_biz.text import contains
from philh_myftp_biz.terminal import Args
from philh_myftp_biz.json import List
from philh_myftp_biz.web import Omdb
from philh_myftp_biz.pc import Path
from funcy import collecting
from functools import cache
from sys import maxsize

try:
    from .weights import Weights
except ImportError:
    Weights = object()

#================================================

overrides = List(
    Torrent(name=name, url=url, seeders=maxsize)
    for name, url in
    Path('E:/Plex/Torrenting/Overrides.json').JSON.Dict.items()
)

#================================================

class MediaItem:

    queries: list[str]
    """List of queries for the pirate bay"""

    paths: tuple[Path, Path]
    """Get the source and destination paths of the file"""

    finish: Callable[[], None] = lambda s: None
    """tasks to run after the download is complete"""

    dir: Path
    """Parent Folder"""

    weights: 'Weights' # pyright: ignore[reportInvalidTypeForm]

    file: None|TorrentFile = None

    torrent: None|Torrent = None

    Title = None
    Year = None

    def __bool__(self):
        return contains.any(self.name, Args['filter']) \
           and contains.all(self.name, list("()"))

    def __init__(self, path: Path) -> None:
        self.name = path.name
        if self:
            self.Title = path.name.split(' (')[0]
            self.Year = int(path.name.split('(')[1].split(')')[0])

    @property
    def exists(self) -> bool:
        """Check if the destination file already exists"""
        return any(
            (self.weights(p) and p.size>0) for p in self.dir.children
        )

    @cache
    def start(self, filew: Weights, i:int=0) -> None:
        
        torrents: List[Torrent]
        match i:
            case 0: torrents = overrides.copy()
            case 1: torrents = List(qbit.queue)
            case 2: torrents = List(thePirateBay.search(*self.queries))
            case 3: return

        torrents.filter(self.weights)
        torrents.sort(lambda m: -m.seeders)

        if self.torrent:
            torrents.insert(0, self.torrent)

        for self.torrent in torrents:

            self.torrent.start(stop_files=True)

            files: List[TorrentFile] = List(self.torrent.files)
            files.filter(filew)
            files.filter(lambda f: f.path.type=='video')

            self.file = files.max(lambda f: f.size)
            if self.file:
                self.file.start()
                return
        
        MediaItem.start(self, filew, i=i+1)

class Movie(MediaItem):

    dir = Path('E:/Plex/Media/Movies/')

    def __init__(self, path: Path):
        super().__init__(path)
        if not self: return
        
        self.finish = path.delete

        self.queries = [
            self.Title,
            f'{self.Title} {self.Year}'
        ]

        self.weights = Weights(
            TITLE = [self.Title],
            YEAR = self.Year,
        )

    @cached_property
    def paths(self) -> tuple[Path, Path]:
        return (
            self.file.path, 
            self.dir.child(f"{self.Title} ({self.Year}).{self.file.path.ext}")
        )

    def start(self):
        super().start(self.weights)

    def __iter__(self):
        yield self

class Show(MediaItem):

    def __init__(self, path: Path):
        super().__init__(path)
        if not self: return

        self.dir = Path(f"E:/Plex/Media/Shows/{self.Title} ({self.Year})/")
        """../Media/Shows/{Title} ({Year})/"""

    @cached_property
    @fallback((IndexError), [])
    @collecting
    def seasons(self) -> Generator['Season', None, None]:
        for k, v in Omdb.show(self.Title, self.Year).Seasons.items():
            yield Season(
                show = self,
                num = int(k),
                _episode_data = v.values(),
                dir = self.dir.child(f"/Season {int(k):02d}/"),
            )

    @property
    def exists(self) -> bool:
        return all(s.exists for s in self.seasons)

    def __iter__(self) -> Iterable['Episode']:
        for s in self.seasons:
            yield from s.episodes

class Season(MediaItem):

    show: Show
    num: int
    _episode_data: Iterable['EpisodeData']

    def __init__(self, **kwargs):
        self.__dict__ |= kwargs
        
        self.dir.mkdir()

        self.queries = [
            self.show.Title,
            f'{self.show.Title} {self.show.Year}',
            f'{self.show.Title} Season {self.num}',
            f'{self.show.Title} s{self.num:02d}',
            f'{self.show.Title} s{self.num}',
            f'{self.show.Title} {self.num}',
        ]

        self.weights = Weights(
            TITLE = [self.show.Title],
            SEASON = self.num,
            EPISODE = None,
            YEAR = self.show.Year,
        )

    @cached_property
    @collecting
    def episodes(self) -> Generator['Episode', None, None]:
        for e in self._episode_data:
            yield Episode(
                show = self.show,
                season = self,
                Title = e.Title,
                num = e.Number,
                dir = self.dir,
            ) 

    @property
    def exists(self) -> bool:
        return all(e.exists for e in self.episodes)
    
class Episode(MediaItem):

    show: Show
    season: Season
    Title: str
    num: int

    def __init__(self, **kwargs):
        self.__dict__ |= kwargs
        
        self.queries = [
            self.show.Title,
            f'{self.show.Title} s{self.season.num:02d}e{self.num:02d}',
            f'{self.show.Title} {self.season.num:02d}x{self.num:02d}',
            f'{self.show.Title} {self.season.num}{self.num:02d}',
            f'{self.show.Title} {self.season.num} {self.num:02d}'
        ]

        self.weights = Weights(
            TITLE = [self.show.Title, self.Title, None],
            YEAR = self.show.Year,
            SEASON = self.season.num,
            EPISODE = self.num,
        )

    def start(self) -> None:
        self.season.start(self.weights)
        self.file = self.season.file
        self.torrent = self.season.torrent
        super().start(self.weights)

    @cached_property
    def paths(self) -> tuple[Path, Path]:
        return (
            self.file.path,
            self.dir.child(f'/Season {self.season.num:02d} Episode {self.num:02d}.{self.file.path.ext}')
        )
    
