Feature: Melumat paylasimi testi

   Scenario: Sifariş nömrəsini addımlar arasında ötürmək
    Given İstifadəçi "viwiso1228@lealking.com" və "iamlom123#A" ilə login olur
    When İstifadəçi "ADIDAS ORIGINAL" sifariş edir və ID-ni götürür
    Then Sifariş nömrəsi tarixçədə görünməlidir
