"""Kiem tra nhanh cho chi_tieu.py. Chay: py -m unittest -v"""
import unittest

import chi_tieu


class TestChiTieu(unittest.TestCase):
    def test_dinh_dang_tien(self):
        self.assertEqual(chi_tieu.dinh_dang_tien(35000), "35.000 dong")
        self.assertEqual(chi_tieu.dinh_dang_tien(1000000), "1.000.000 dong")

    def test_tong_bang_khong_khi_chua_co_gi(self):
        goc = chi_tieu.tai_du_lieu
        chi_tieu.tai_du_lieu = lambda: []
        try:
            self.assertEqual(chi_tieu.tong_ket(), 0)
        finally:
            chi_tieu.tai_du_lieu = goc


if __name__ == "__main__":
    unittest.main()
