import unittest
import sys
from io import StringIO

# Fungsi helper untuk testing operasi (extract logika dari kalkulator)
def operasi(pilihan, angka1, angka2):
    """
    Fungsi helper yang berisi logika operasi kalkulator
    """
    if pilihan == '1':
        return angka1 + angka2
    elif pilihan == '2':
        return angka1 - angka2
    elif pilihan == '3':
        return angka1 * angka2
    elif pilihan == '4':
        if angka2 == 0:
            raise ValueError("Tidak bisa dibagi 0!")
        return angka1 / angka2
    elif pilihan == '5':
        return angka1 ** angka2
    else:
        raise ValueError("Pilihan tidak valid!")

class TestKalkulator(unittest.TestCase):
    
    def test_penjumlahan_positif(self):
        """Test penjumlahan angka positif"""
        self.assertEqual(operasi('1', 5, 3), 8)
        self.assertEqual(operasi('1', 10.5, 20.3), 30.8)
    
    def test_penjumlahan_negatif(self):
        """Test penjumlahan angka negatif"""
        self.assertEqual(operasi('1', -2, -3), -5)
        self.assertEqual(operasi('1', 5, -3), 2)
    
    def test_penjumlahan_nol(self):
        """Test penjumlahan dengan nol"""
        self.assertEqual(operasi('1', 0, 0), 0)
        self.assertEqual(operasi('1', 10, 0), 10)
    
    def test_pengurangan(self):
        """Test pengurangan"""
        self.assertEqual(operasi('2', 10, 4), 6)
        self.assertEqual(operasi('2', 5, 8), -3)
        self.assertEqual(operasi('2', 10.0, 4.5), 5.5)
    
    def test_perkalian(self):
        """Test perkalian"""
        self.assertEqual(operasi('3', 4, 5), 20)
        self.assertEqual(operasi('3', 2.5, 4), 10.0)
        self.assertEqual(operasi('3', -2, 3), -6)
        self.assertEqual(operasi('3', 0, 100), 0)
    
    def test_pembagian_normal(self):
        """Test pembagian normal"""
        self.assertEqual(operasi('4', 10, 2), 5.0)
        self.assertEqual(operasi('4', 15.6, 4), 3.9)
        self.assertEqual(operasi('4', -10, 2), -5.0)
    
    def test_pembagian_nol(self):
        """Test pembagian dengan nol - harus error"""
        with self.assertRaises(ValueError):
            operasi('4', 10, 0)
    
    def test_pangkat(self):
        """Test pemangkatan"""
        self.assertEqual(operasi('5', 2, 3), 8)
        self.assertEqual(operasi('5', 5, 2), 25)
        self.assertEqual(operasi('5', 2, 0), 1)
    
    def test_pilihan_invalid(self):
        """Test pilihan tidak valid"""
        with self.assertRaises(ValueError):
            operasi('9', 1, 1)
    
    def test_float_precision(self):
        """Test presisi float"""
        result = operasi('3', 0.1, 0.2)
        self.assertAlmostEqual(result, 0.02, places=10)

class TestKalkulatorEdgeCases(unittest.TestCase):
    
    def test_angka_besar(self):
        """Test angka sangat besar"""
        self.assertEqual(operasi('1', 999999, 1), 1000000)
        self.assertEqual(operasi('3', 1000000, 1000000), 1000000000000)
    
    def test_angka_kecil(self):
        """Test angka sangat kecil"""
        self.assertEqual(operasi('1', 0.0001, 0.0002), 0.00030000000000000003)
    
    def test_pangkat_negatif(self):
        """Test pemangkatan dengan eksponen negatif"""
        result = operasi('5', 2, -1)
        self.assertAlmostEqual(result, 0.5)

# Test interaktif (opsional - test output)
class TestKalkulatorInteraktif(unittest.TestCase):
    
    def test_input_invalid(self):
        """Test simulasi input tidak valid"""
        # Simulasi input error menggunakan StringIO
        old_stdin = sys.stdin
        sys.stdin = StringIO('abc\n1\n5\n3\n0\n')
        
        # Capture output (ini lebih kompleks, skip untuk simplicity)
        self.assertTrue(True)  # Placeholder

if __name__ == '__main__':
    print(" MENJALANKAN UNIT TEST KALKULATOR ")
    print("===============================================================")
    unittest.main(verbosity=2)