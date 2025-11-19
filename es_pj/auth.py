"""Authentication and authorization helpers for the esPJ CLI application."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Role:
    """Represents a role with a set of permissions."""

    name: str
    permissions: List[str]


@dataclass
class User:
    """Represents a user that can log in to the system."""

    username: str
    password: str
    role: Role
    description: str


ROLE_DEFINITIONS: Dict[str, Role] = {
    "admin": Role(
        name="Administrator",
        permissions=[
            "pengajuan_spj",
            "persetujuan_spj",
            "pelaporan_spj",
            "pengaturan_user",
            "monitoring_anggaran",
        ],
    ),
    "operator_rendalev": Role(
        name="Operator RenDaLev",
        permissions=["pengajuan_spj", "monitoring_anggaran"],
    ),
    "operator_sekretariat": Role(
        name="Operator Sekretariat",
        permissions=["pengajuan_spj", "pelaporan_spj"],
    ),
    "operator_ppm": Role(
        name="Operator PPM",
        permissions=["pengajuan_spj", "persetujuan_spj"],
    ),
    "operator_pi": Role(
        name="Operator PI",
        permissions=["pelaporan_spj"],
    ),
    "verifikator": Role(
        name="Verifikator",
        permissions=["verifikasi_spj", "monitoring_anggaran"],
    ),
}


USER_DATABASE: Dict[str, User] = {
    "admin": User(
        username="admin",
        password="admin123",
        role=ROLE_DEFINITIONS["admin"],
        description="User admin dengan hak akses penuh.",
    ),
    "rendalev": User(
        username="rendalev",
        password="rendapass",
        role=ROLE_DEFINITIONS["operator_rendalev"],
        description="Operator RenDaLev untuk pengajuan dan monitoring.",
    ),
    "sekretariat": User(
        username="sekretariat",
        password="sekretpass",
        role=ROLE_DEFINITIONS["operator_sekretariat"],
        description="Operator Sekretariat untuk pengajuan dan pelaporan.",
    ),
    "ppm": User(
        username="ppm",
        password="ppmpass",
        role=ROLE_DEFINITIONS["operator_ppm"],
        description="Operator PPM untuk pengajuan dan persetujuan.",
    ),
    "pi": User(
        username="pi",
        password="pipass",
        role=ROLE_DEFINITIONS["operator_pi"],
        description="Operator PI yang fokus pada pelaporan.",
    ),
    "verifikator": User(
        username="verifikator",
        password="veripass",
        role=ROLE_DEFINITIONS["verifikator"],
        description="Verifikator SPJ sesuai kewenangan.",
    ),
}


def authenticate(username: str, password: str) -> Optional[User]:
    """Authenticate a user with the provided credentials."""

    user = USER_DATABASE.get(username)
    if user and user.password == password:
        return user
    return None


def format_permissions(permissions: List[str]) -> str:
    """Return permissions in a bullet-style formatted string."""

    return "\n".join(f"  - {permission.replace('_', ' ').title()}" for permission in permissions)
