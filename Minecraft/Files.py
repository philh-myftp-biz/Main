from philh_myftp_biz.web.minecraft import ModrinthMod, FabricMC
from philh_myftp_biz.pc.Path import Path
from functools import cached_property
from philh_myftp_biz.web import URL
from typing import Callable
from . import version

class JarFile:

    def __init__(self,
        name: str,
        url: Callable[[], URL],
    ):
        self.name = name
        self._get_url = url

    @cached_property
    def url(self) -> URL:
        return self._get_url()

    def download(self, dst: Path) -> None:
        self.url.download(
            path = dst.child(self.name),
            force = False,
        )

#========================================================================

files: list[JarFile] = []

#========================================================================
# Geyser

files += JarFile(
    'mods/Geyser.jar',
    lambda: ModrinthMod('geyser', version).url,
),

#========================================================================
# Get Off My Lawn ReServed

files += JarFile(
    'mods/goml.jar',
    lambda: ModrinthMod('goml-reserved', version).url,
),

#========================================================================
# Polymer

files += JarFile(
    'mods/Polymer.jar',
    lambda: ModrinthMod('polymer', version).url,
),

#========================================================================
# Fabric Server

files += JarFile(
    'fabric-server-launch.jar',
    lambda: FabricMC(version).server_jar,
),

#========================================================================
# Floodgate

files += JarFile(
    'mods/Floodgate.jar',
    lambda: ModrinthMod('floodgate', version).url,
),

#========================================================================
# Fabric API

files += JarFile(
    'mods/Fabric API.jar',
    lambda: ModrinthMod('fabric-api', version).url,
),

#========================================================================
