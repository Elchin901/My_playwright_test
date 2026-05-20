Feature: Sifarişlərin Yoxlanılması  # <--- BU SƏTİR MÜTLƏQDİR!

  Scenario Outline: Sifariş tarixçəsində müxtəlif məhsulların yoxlanılması
    Given İstifadəçi login olub və dashboard-dadır
    When İstifadəçi <product_name> məhsulunu səbətə əlavə edib sifariş verir
    And Sifarişlər bölməsinə keçid edir
    Then Məhsul siyahıda <product_name> adı ilə görünməlidir

    Examples:
      | product_name    |
      | ADIDAS ORIGINAL |
      | ZARA COAT 3     |