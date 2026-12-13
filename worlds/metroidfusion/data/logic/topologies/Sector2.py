from ..Connection import Connection
from ..Requirement import Requirement, PONRRequirement
from ..VariableConnection import VariableConnection
from ..Requirements import *
from ..FusionLocation import FusionLocation
from ..FusionRegion import connection_to

from ..regions.MainDeck import SectorHubElevator2Top, SiloTunnelLeft
from ..regions.Sector1 import Sector1TubeRight
from ..regions.Sector2 import *
from ..regions.Sector4 import Sector4TubeLeft

from ..rules.FusionRule import *
from ..rules.FusionTrick import TrickType, TrickDifficulty
from ..FusionEnemy import Enemy
from rule_builder.rules import (True_, False_, And, Or, Has, HasAll, HasAllCounts, HasAny,
                                HasAnyCount, HasFromList, HasFromListUnique, HasGroup, HasGroupUnique,
                                CanReachLocation, CanReachRegion, CanReachEntrance)


# Elevator and Tube Connections
Sector2EntranceElevatorBottom.connections = [
    VariableConnection(SectorHubElevator2Top, True_()),
    Connection(EntranceNavigation, True_())
]

Sector2TubeLeft.connections = [
    VariableConnection(Sector1TubeRight, True_()),
    Connection(KagoItem, Has("Screw Attack"))
]

Sector2TubeRight.connections = [
    VariableConnection(Sector4TubeLeft, True_()),
    Connection(SecurityAccess, Has("Screw Attack"))
]

OvergrownEntrance.connections = [
    Connection(SiloTunnelLeft, And(
        Has("Morph Ball"),
        IsLocationCollected("Sector 2 (TRO) -- Nettori Arena"),
        Or(
            Has("Space Jump"),
            And(
                # Video demonstration: https://youtu.be/wMkvuz92ZwE
                CanClearEnemy(enemy=Enemy.KIHUNTER_AIR, enemy_count=2),
                CanDestroyBombBlocks(chain=True),
                TricksEnabled({(TrickType.SHINESPARK.value, TrickDifficulty.BEGINNER.value)})
            ),
            And(
                # Video demonstration: https://youtu.be/Zdyr1CPJCr4
                CanFreezeEnemies(2, diff_ammo=1),
                TricksEnabled({(TrickType.FROZEN_ENEMIES.value, TrickDifficulty.INTERMEDIATE.value)})
            ),
            And(
                # Video demonstration: https://youtu.be/jZdNjWwfv08
                Has("Hi-Jump"),
                TricksEnabled({
                    (TrickType.JUMP_BOMB_JUMP.value, TrickDifficulty.MASTER.value),
                    (TrickType.WALL_JUMP.value, TrickDifficulty.MASTER.value)
                })
            )
        )
    )),
    Connection(OvergrownHallway, Or(
        CanPONR(),
        connection_to(OvergrownEntrance, SiloTunnelLeft)
    ))
]


# Region Connections
EntranceNavigation.connections = [
    Connection(Sector2EntranceElevatorBottom, True_()),
    Connection(EntranceSave, True_())
]

EntranceSave.connections = [
    Connection(EntranceNavigation, True_()),
    Connection(EntranceRecharge, True_())
]

EntranceRecharge.connections = [
    Connection(EntranceSave, True_()),
    Connection(EntranceLobby, True_())
]

EntranceLobby.connections = [
    Connection(EntranceRecharge, True_()),
    Connection(Kago, True_()),
    Connection(CourtyardAccess, True_()),
    Connection(DessgeegaDorm, CanDestroyBombBlocks(tunnel=True)),
    Connection(KihunterHallway, And(
        CanPowerBomb(),
        Or(
            CanJumpHigh(),
            TricksEnabled({(TrickType.WALL_JUMP.value, TrickDifficulty.BEGINNER.value)})
        )
    )),
    Connection(LobbyCache, Has("Level 1 Keycard")),
    Connection(SecurityCorridor, True_())
]

Kago.connections = [
    Connection(EntranceLobby, True_()),
    Connection(KagoItem, Or(
        HasAny("Screw Attack", "Space Jump"),
        And(
            # Video demonstration: https://youtu.be/5R2Ua15sYGM
            CanFreezeEnemies(2),
            Or(
                Has("Hi-Jump"),
                TricksEnabled({(TrickType.FROZEN_ENEMIES.value, TrickDifficulty.BEGINNER.value)})
            )
        ),
        And(
            # Video demonstration: https://youtu.be/MC8EAAKgN-c
            Has("Hi-Jump"),
            Or(
                TricksEnabled({(TrickType.GENERIC_MOVEMENT.value, TrickDifficulty.INTERMEDIATE.value)}),
                And(
                    HasEnergy(34),
                    TricksEnabled({(TrickType.DAMAGE_BOOST.value, TrickDifficulty.BEGINNER.value)})
                )
            )
        ),
        And(
            # Kago Jump
            # Video demonstration: https://youtu.be/SyBz4LLiKaI
            HasEnergy(34),
            TricksEnabled({
                (TrickType.DAMAGE_BOOST.value, TrickDifficulty.EXPERT.value),
                (TrickType.WALL_JUMP.value, TrickDifficulty.MASTER.value)
            })
        ),
        # Video demonstration: https://youtu.be/Vj4czMXvx4M
        TricksEnabled({(TrickType.SHINESPARK.value, TrickDifficulty.BEGINNER.value)})
    ))
]

KagoItem.connections = [
    Connection(Sector2TubeLeft, Has("Screw Attack")),
    Connection(EntranceLobby, Or(
        HasAny("Screw Attack", "Space Jump"),
        CanFreezeEnemies(2),
        # Assume the shinespark trick occurred to get here
        TricksEnabled({(TrickType.SHINESPARK.value, TrickDifficulty.BEGINNER.value)}),
        And(
            # Video demonstration: https://youtu.be/MC8EAAKgN-c?t=9
            Has("Hi-Jump"),
            TricksEnabled({(TrickType.GENERIC_MOVEMENT.value, TrickDifficulty.INTERMEDIATE.value)})
        ),
        # Video demonstration: https://youtu.be/cbgXDxu9rmU
        TricksEnabled({(TrickType.GENERIC_MOVEMENT.value, TrickDifficulty.ADVANCED.value)}),
        And(
            # Video demonstration: https://youtu.be/2_3yWlyZrYQ
            HasEnergy(34),
            TricksEnabled({(TrickType.DAMAGE_BOOST.value, TrickDifficulty.BEGINNER.value)})
        )
    ))
]

SecurityCorridor.connections = [
    Connection(EntranceLobby, True_()),
    Connection(SecurityAccess, True_())
]

SecurityAccess.connections = [
    Connection(SecurityCorridor, True_()),
    Connection(Sector2TubeRight, Has("Screw Attack")),
    Connection(L1Security, Or(
        CanPONR(),
        HasAny("Space Jump", "Level 1 Keycard")
    ))
]

L1Security.connections = [
    Connection(SecurityAccess, HasAny("Space Jump", "Level 1 Keycard")),
    Connection(CrumbleCity, And(
        Has("Screw Attack"),
        Or(
            Has("Space Jump"),
            And(
                # Video demonstration: https://youtu.be/pEP-Sys6cJI
                HasAll("Hi-Jump", "Level 1 Keycard"),
                TricksEnabled({
                    (TrickType.KNOWLEDGE.value, TrickDifficulty.ADVANCED.value),
                    (TrickType.SHINESPARK.value, TrickDifficulty.EXPERT.value)
                })
            ),
            And(
                # Video demonstration: https://youtu.be/A0e_o5otNC4
                Has("Hi-Jump"),
                TricksEnabled({
                    (TrickType.WALL_JUMP.value, TrickDifficulty.ADVANCED.value),
                    (TrickType.SHINESPARK.value, TrickDifficulty.EXPERT.value)
                })
            ),
            And(
                # Video demonstration: https://youtu.be/Gt3qi5ueffc
                Has("Morph Ball"),
                TricksEnabled({
                    (TrickType.WALL_JUMP.value, TrickDifficulty.MASTER.value),
                    (TrickType.JUMP_EXTEND.value, TrickDifficulty.MASTER.value)
                })
            )
        )
    ))
]

CrumbleCity.connections = [
    Connection(L1Security, And(
        Has("Screw Attack"),
        Or(
            Has("Space Jump"),
            # Video demonstration: https://youtu.be/g_jse1Z8TUE?t=12
            TricksEnabled({(TrickType.WALL_JUMP.value, TrickDifficulty.BEGINNER.value)}),
            # Video demonstration: https://youtu.be/g_jse1Z8TUE
            TricksEnabled({(TrickType.SHINESPARK.value, TrickDifficulty.BEGINNER.value)})
        )
    )),
    Connection(SecurityAccess, And(
        connection_to(CrumbleCity, L1Security),
        # Video demonstration: https://youtu.be/qF0QoBiFf-g
        TricksEnabled({
            (TrickType.GENERIC_MOVEMENT.value, TrickDifficulty.INTERMEDIATE.value),
            (TrickType.JUMP_EXTEND.value, TrickDifficulty.ADVANCED.value)
        })
    ))
]


Sector2Hub.connections = [
    VariableConnection(SectorHubElevator2Top, []),
    Connection(Sector2TubeLeft, [
        HasScrewAttack()
    ]),
    Connection(Sector2TubeRight, [
        HasScrewAttack()
    ]),
    Connection(Sector2LeftSide, [
        HasMorph("Traverse from Data Room to Zig-Zag-Zone", [
            CanDestroyBombBlocks()
        ], [
            CanBallJump(),
            PONRRequirement("PONR - To Zig-Zag-Zone")
        ])
    ], two_way=True),
    Connection(Sector2ZazabiZoneUpper, [
        CanBomb(),
        CanPowerBomb(power_bomb_ammo_needed=2)
    ]),
    Connection(Sector2NettoriZone, [
        HasMorph("Can Enter Hub Power Bomb Tunnel", [
            CanPowerBomb()
        ], [
            CanJumpHigh(),
            CanDoSimpleWallJump()
        ])
    ])
]

Sector2LeftSide.connections = [
    Connection(Sector2Hub, [
        CanBallJump("Maintenance Wing -> Data Courtyard", [
            CanBomb(None, [HasScrewAttack()]),
            CanPowerBomb(power_bomb_ammo_needed=4)
        ], [
            HasSpaceJump(),
            CanDoAdvancedWallJump(None, [
                HasHiJump()
            ])
        ])
    ], two_way=True),
    Connection(Sector2ZazabiZone, [
        Requirement("", [
            CanBomb(),
            CanPowerBomb(power_bomb_ammo_needed=4)
        ],[
            CanJumpHigh(),
            PONRRequirement(),
        ])
    ], two_way=True)
]

Sector2TubeLeft.connections = [
    VariableConnection(Sector1TubeRight, [])
]

Sector2TubeRight.connections = [
    VariableConnection(Sector4TubeLeft, [])
]

Sector2ZazabiZone.connections = [
    Connection(Sector2LeftSide, [
        Requirement("Climb Cultivation Station to Zig-Zag-Zone", [
            CanBomb("Spring Ball Bomb", [HasHiJump()]),
            CanPowerBomb(),
            HasScrewAttack()
        ], [
            HasSpaceJump(),
            CanDoSimpleWallJump(None, [
                HasHiJump()
            ]),
            CanDoAdvancedWallJump()
        ], [
            # Required if coming from Cathedral
            CanFreezeEnemies(),
            CanJumpHigh()
        ], [
            PONRRequirement("PONR - To Zig-Zag-Zone"),
            CanBallJump()
        ])
    ], two_way=True),
    Connection(Sector2NettoriZone, [
        HasSpaceJump()
    ]),
    Connection(Sector2ZazabiZoneUpper, [
        Requirement("Climb Cathedral", [
            CanBomb(),
            CanPowerBomb(power_bomb_ammo_needed=2)
        ], [
            CanJumpHigh()
        ])
    ]),
]

Sector2ZazabiZoneUpper.connections = [
    Connection(Sector2ZazabiZone, [
        Requirement("Drop Down Cathedral",[
            CanBomb(),
            CanPowerBomb()
        ],[
            CanJumpHigh(),
            PONRRequirement("PONR - Drop Down Cathedral")
        ])
    ], two_way=True)
]

# Item Locations
Sector2Hub.locations = [
    FusionLocation("Sector 2 (TRO) -- Crumble City -- Lower Item", False, [
        CanCollectCrumbleCity()
    ]),
    FusionLocation("Sector 2 (TRO) -- Crumble City -- Upper Item", False, [
        CanCollectCrumbleCity()
    ]),
    FusionLocation("Sector 2 (TRO) -- Data Courtyard", False, [
        CanBomb(),
        CanPowerBomb()
    ]),
    FusionLocation("Sector 2 (TRO) -- Data Room", True, [
        HasKeycard1()
    ]),
    FusionLocation("Sector 2 (TRO) -- Kago Room", False, [
        CanJumpHigh(),
        HasScrewAttack(),
        CanFreezeEnemies(missile_ammo_needed=3),
        CanDoBeginnerShinespark()
    ]),
    FusionLocation("Sector 2 (TRO) -- Level 1 Security Room", True, [
        Requirement("Use the Security Terminal", [
            HasSpaceJump("Fly"),
            HasKeycard1("Open the Door"),
            PONRRequirement("PONR - Level 1 Security Room")
        ])
    ]),
    FusionLocation("Sector 2 (TRO) -- Lobby Cache", False, [
        HasKeycard1("Can Collect Lobby Cache", [
            # These bomb blocks don't return once broken, even on room reload.
            CanBomb(),
            CanPowerBomb()
        ])
    ]),
]

Sector2LeftSide.locations = [
    FusionLocation("Sector 2 (TRO) -- Zig-Zag-Zone", False, [
        HasMorph("Can Obtain Zig-Zag-Zone Item", [
            CanActivatePillar(power_bomb_ammo_needed=2),
            CanJumpHigh()
        ])
    ])
]

Sector2NettoriZone.locations = [
    FusionLocation("Sector 2 (TRO) -- Nettori Arena", True, [
        CanFightMidGameBoss(boss_hp=2000, immunities={"Beam", "Bomb", "Screw Attack"}),
        CanFightMidGameBossOnAdvanced(boss_hp=2000, immunities={"Beam", "Bomb", "Screw Attack"})
    ]),
    FusionLocation("Sector 2 (TRO) -- Overgrown Cache", False, [
        HasMorph()
    ]),
    FusionLocation("Sector 2 (TRO) -- Puyo Palace", False, [
        Requirement("Obtain Puyo Palace Item from Above", [
            PONRRequirement("PONR - Puyo Palace Item from Above"),
            HasSpaceJump("Obtain Puyo Palace Item and Return")
        ])
    ])
]

Sector2ZazabiZone.locations = [
    FusionLocation("Sector 2 (TRO) -- Cultivation Station", False, [
        Requirement("Can Obtain Cultivation Station Item", [
            # Need to break a chain of bomb blocks. Satisfies CanActivatePillar
            CanBomb(),
            CanPowerBomb(power_bomb_ammo_needed=3)
        ], [
            # Required when coming from Cathedral
            CanFreezeEnemies(),
            CanJumpHigh()
        ])
    ]),
    FusionLocation("Sector 2 (TRO) -- Oasis", False, [
        CanJumpHigh(),
        CanFreezeEnemies(missile_ammo_needed=5)
    ]),
    FusionLocation("Sector 2 (TRO) -- Oasis Storage", False, [
        HasMorph("Can Obtain Oasis Storage Item", [
            CanPowerBomb("Power Bomb the Block and Use the Pillar"),
            CanBomb("Use the Pillar to Bomb the Block", [
                HasHiJump(),
                # Good movement from pillar can be used to barely be able to bomb the block.
                #future CanDoMidairMorph()
            ]),
            HasGravity("Move Underwater", [
                CanBomb("Bomb Jump from Pillar"),
                HasWaveBeam("Screw Attack from the Pillar", [
                    HasScrewAttack()
                ]),
                CanJumpHigh("Screw Attack from the Ground", [
                    HasScrewAttack()
                ])
            ])
        ], [
            # Getting into the room from Oasis
            CanActivatePillar(),
            CanFreezeEnemies("Freeze the Fish")
        ])
    ]),
    FusionLocation("Sector 2 (TRO) -- Ripper Tower -- Lower Item", False, [
        CanDestroyBombBlocks("Grab Ripper Tower Items and Leave", [
            CanObtainRipperTower()
        ], [
            HasMorph(),
            PONRRequirement("PONR - Ripper Tower Lower Item")
        ]),
    ]),
    FusionLocation("Sector 2 (TRO) -- Ripper Tower -- Upper Item", False, [
        CanDestroyBombBlocks("Grab Ripper Tower Items and Leave", [
            CanObtainRipperTower()
        ], [
            HasMorph(),
            PONRRequirement("PONR - Ripper Tower Upper Item")
        ]),
    ]),
    FusionLocation("Sector 2 (TRO) -- Zazabi Arena", True, [
        CanFightZazabi()
    ]),
    FusionLocation("Sector 2 (TRO) -- Zazabi Arena Access", False, []),
    FusionLocation("Sector 2 (TRO) -- Zazabi Speedway -- Lower Item", False, [
        CanFightZazabi("Kill Zazabi and Enter Zazabi Speedway", [
            HasSpaceJump()
        ], [
            HasScrewAttack()
        ], [
            HasSpeedBooster()
        ]),
    ]),
    FusionLocation("Sector 2 (TRO) -- Zazabi Speedway -- Upper Item", False, [
        CanFightZazabi("Kill Zazabi and Enter Zazabi Speedway", [
            HasSpaceJump()
        ], [
            HasScrewAttack()
        ], [
            HasSpeedBooster()
        ]),
    ])
]

Sector2ZazabiZoneUpper.locations = [
    FusionLocation("Sector 2 (TRO) -- Dessgeega Dorm", False, [
        PONRRequirement("PONR - Dessgeega Dorm", [
            HasScrewAttack()
        ], [
            HasMorph()
        ]),
        CanBomb(),
        CanPowerBomb(power_bomb_ammo_needed=2)
    ])
]
