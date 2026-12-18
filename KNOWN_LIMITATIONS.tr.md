# Bilinen sınırlamalar

- Fab deneysel ve varsayılan olarak kapalıdır. İzole testlerde mağaza ve giriş çalıştı. Fab asset aktarımı başarısız oldu. Yerel Interchange aktarımı Fab teslimatını doğrulamaz.
- Autodesk FBX kapalıdır.
- Gözlenen ortamda masaüstü kısayolundan CEF çalışır. GNOME uygulama menüsü ve dock, sandbox kısıtları nedeniyle native Slate kullanabilir. Sistem güvenlik politikası değişikliği yapılmaz.
- Vulkan kapanışında unfreed Buffer resources uyarısı görülebilir. Kök neden kanıtlanmadı. Başarılı çıkış kaynakların temiz bırakıldığını kanıtlamaz.
- Epic v26 ABI uyumluluğu doğrulanmadı.
- Temiz makine kurulumu ve uzun süreli kararlılık NOT_TESTED durumundadır. Taşınabilir native derleme hook'ları eksiktir.

Public installer kurulum çalıştıramaz. Taşınabilir hook’lar ve temiz makine doğrulaması eksiktir.
