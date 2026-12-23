#!/usr/bin/env python3
"""Quan ly chi tieu ca nhan - du an Python dau tien, chay tren Windows PowerShell.

Chi dung thu vien chuan, khong can cai them gi.
Du lieu luu trong file du_lieu.json cung thu muc.
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

# Windows PowerShell doi khi hien sai tieng Viet co dau; dong nay giup in dung UTF-8.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FILE_DU_LIEU = Path(__file__).with_name("du_lieu.json")


def tai_du_lieu():
    if not FILE_DU_LIEU.exists():
        return []
    try:
        return json.loads(FILE_DU_LIEU.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("File du_lieu.json bi loi dinh dang, bat dau lai voi danh sach trong.")
        return []


def luu_du_lieu(cac_khoan):
    FILE_DU_LIEU.write_text(
        json.dumps(cac_khoan, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f} dong".replace(",", ".")


def them_khoan(ten, so_tien, danh_muc="khac"):
    cac_khoan = tai_du_lieu()
    khoan_moi = {
        "ten": ten,
        "so_tien": so_tien,
        "danh_muc": danh_muc,
        "ngay": date.today().isoformat(),
    }
    cac_khoan.append(khoan_moi)
    luu_du_lieu(cac_khoan)
    print(f"Da them: {ten} - {dinh_dang_tien(so_tien)} ({danh_muc})")
    return khoan_moi


def xem_danh_sach():
    cac_khoan = tai_du_lieu()
    if not cac_khoan:
        print("Chua co khoan chi nao. Thu them mot khoan bang lenh: them")
        return cac_khoan
    for i, khoan in enumerate(cac_khoan, start=1):
        print(
            f"{i}. [{khoan['ngay']}] {khoan['ten']} - "
            f"{dinh_dang_tien(khoan['so_tien'])} ({khoan['danh_muc']})"
        )
    return cac_khoan


def tong_ket():
    cac_khoan = tai_du_lieu()
    tong = sum(khoan["so_tien"] for khoan in cac_khoan)
    print(f"Tong chi: {dinh_dang_tien(tong)} ({len(cac_khoan)} khoan)")
    theo_danh_muc = {}
    for khoan in cac_khoan:
        theo_danh_muc[khoan["danh_muc"]] = (
            theo_danh_muc.get(khoan["danh_muc"], 0) + khoan["so_tien"]
        )
    for danh_muc, so_tien in sorted(theo_danh_muc.items()):
        print(f"  - {danh_muc}: {dinh_dang_tien(so_tien)}")
    return tong


def main():
    parser = argparse.ArgumentParser(description="Quan ly chi tieu ca nhan")
    lenh_con = parser.add_subparsers(dest="lenh")

    p_them = lenh_con.add_parser("them", help="Them mot khoan chi")
    p_them.add_argument("ten", help="Ten khoan chi, vi du: ca phe")
    p_them.add_argument("so_tien", type=float, help="So tien, vi du: 35000")
    p_them.add_argument("--danh-muc", default="khac", help="Danh muc, mac dinh: khac")

    lenh_con.add_parser("xem", help="Xem danh sach chi tieu")
    lenh_con.add_parser("tong", help="Tong ket chi tieu")

    args = parser.parse_args()
    if args.lenh == "them":
        them_khoan(args.ten, args.so_tien, args.danh_muc)
    elif args.lenh == "xem":
        xem_danh_sach()
    elif args.lenh == "tong":
        tong_ket()
    else:
        print("Chao Tien! Day la du an dau tien cua ban.")
        print("Thu ngay: py chi_tieu.py them \"ca phe\" 35000 --danh-muc an-uong")
        parser.print_help()


if __name__ == "__main__":
    main()
