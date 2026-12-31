from philh_myftp_biz.pc import Path
from fastapi import APIRouter
from typing import Literal

# Declare FastAPI router
router = APIRouter(
    prefix = '/Server/Plex'
)

#===========================

movies = Path('E:/Plex/Media/Movies/')
shows = Path('E:/Plex/Media/Shows/')

#===========================

@router.get('/download')
async def read_item(
    Title: str,
    Year: int,
    Type: Literal['movie', 'series']
) -> str:
    
    mess = "An unknown error has occurred"
    name = f'{Title} ({Year})'
    
    if Type == 'series':
        
        dir = shows.child(f'/{name}/')

        if dir.exists:
            mess = 'Show already exists'
        else:
            dir.mkdir()
            mess = 'Show has been added to the download queue'

    elif Type == 'movie':

        for p in movies.children:
            if p.name == name:
                mess = 'Movie already exists'
                break
            
        todo = movies.child(f'/{name}.todo')

        if todo.exists:    
            mess = 'Movie is already in the download queue'
        else:
            todo.open('w').close()
            mess = 'Movie has been added to the download queue'

    return mess

