from philh_myftp_biz.json import Dict
from philh_myftp_biz.file import JSON
from ... import User, UserParam
from fastapi import APIRouter

router = APIRouter(
    prefix = '/Apps/Bookmark'
)

class BookmarkData(Dict[str]):

    def __init__(self, user:User) -> None:

        _json = JSON(user.Dir.child('Apps__Bookmark.json'))

        super().__init__(_json)

@router.get("/read")
async def _(
    user: UserParam,
    x: str
) -> str:
    """Read User Bookmark Data"""

    data = BookmarkData(user)

    if data[x] is None:
        return ''
    else:
        return data[x]

@router.get("/save")
async def read_item(
    user: UserParam,
    x: str,
    value: str
) -> None:
    """Write User Bookmark Data"""
    
    data = BookmarkData(user)

    data[x] = value
