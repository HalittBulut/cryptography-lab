"""Arayüz testleri: pencereyi açar, sekmeleri ve hata durumlarını dener."""

import tkinter as tk
import unittest

from arayuz.araclar import degistir
from arayuz.pencere import Uygulama


class ArayuzTesti(unittest.TestCase):
    def setUp(self):
        try:
            self.u = Uygulama()
        except tk.TclError as hata:
            self.skipTest(f"Ekran yok: {hata}")
        self.addCleanup(self.u.kok.destroy)
        self.hatalar = []
        self.u.kok.report_callback_exception = lambda *hata: self.hatalar.append(hata)
        _, self.carpim, _, self.rabin, self.sbox, self.ddt, self.lat = self.u.sekmeler

    def tearDown(self):
        self.assertEqual(self.hatalar, [])

    def ac(self, sekme):
        self.u.defter.select(sekme)
        self.u.kok.update()

    def hata(self) -> str:
        return self.u.hata_metni.cget("text")

    def test_butun_sekmeler_hatasiz_acilir(self):
        for m, polinom in ((3, "x^3+x+1"), (4, "x^4+x+1"), (8, "x^8+x^4+x^3+x+1")):
            self.u.polinom_ayarla(m, polinom)
            for sekme in self.u.sekmeler:
                self.ac(sekme)
                self.assertEqual(self.hata(), "", sekme.ad)

    def test_cisim_hatasi_rabin_sekmesinde_de_gorunur(self):
        self.ac(self.rabin)
        self.u.polinom_ayarla(3, "x^4+x+1")
        self.assertIn("derecesi 4", self.hata())

    def test_indirgenebilir_polinomun_nedeni_gosterilir(self):
        self.u.polinom_ayarla(4, "x^4+1")
        self.assertIn("indirgenebilir", self.hata())
        self.u.nedenini_goster()
        self.u.kok.update()
        self.assertIn("İNDİRGENEBİLİR", self.rabin.karar.cget("text"))

    def test_ddt_ve_lat_hangi_kutuyu_gosterdigini_yazar(self):
        self.ac(self.sbox)
        self.sbox.ornek("x^2")
        for sekme in (self.ddt, self.lat):
            self.ac(sekme)
            self.assertIn("S(x) = x^2", sekme.ozet.cget("text"))

    def test_ilk_secilen_hucre_en_buyuk_deger(self):
        self.sbox.ornek("5")   # sabit kutu: en büyük değerler ilk satır ya da sütunda
        self.ac(self.ddt)
        self.assertIn("= 16 ", self.ddt.hucre_baslik.cget("text"))
        self.ac(self.lat)
        self.assertIn("= -8 ", self.lat.hucre_baslik.cget("text"))

    def test_hatadan_sonra_eski_sonuc_kalmaz(self):
        self.ac(self.carpim)
        degistir(self.carpim.a, "x^9")
        self.carpim.calistir()
        self.assertNotEqual(self.hata(), "")
        self.assertEqual(self.carpim.sonuc.cget("text"), "")
        degistir(self.carpim.a, "x")
        self.carpim.calistir()
        self.assertEqual(self.hata(), "")


if __name__ == "__main__":
    unittest.main()
