# Kurulum

## Önkoşullar

NVIDIA Vulkan sürücüsü, Git, GCC, make, CMake ve Python 3 bulunan ARM64 Linux kullanın. Kurulum sonrası en az 50 GiB boş alan bırakın. [Epic kaynak deposuna](https://github.com/UnrealEngine/UnrealEngine) yetkili erişim sağlayın. [Kaynak yönergelerini](https://dev.epicgames.com/documentation/en-us/unreal-engine/downloading-source-code-in-unreal-engine) ve [EULA](https://www.unrealengine.com/eula/unrealengine) koşullarını inceleyin. Kimlik bilgilerini paylaşmayın. Pinned commit `3eff67728f3af055923319b71972e86b39cc77bd`.

Doğrulanan sistemde Clang/libc++ 20.1.8, .NET 10.0.404, ISPC 1.25.3, Ninja 1.13.2 ve CPython 3.13.17 kullanıldı. Kesin kaynaklar, hash değerleri ve ilişkiler kısıtlı envanterdedir. İndirmeleri güvenilir upstream manifestleriyle doğrulayın. Resmi CEF 147 runtime API 14700 kullanır. Sistem kütüphanelerini ve SDK sürümlerini reçeteyle karşılaştırın.

## Önkontrol ve plan

```sh
python3 tools/gx10_preflight.py --root /path/to/new-install --budget-gib 100
python3 tools/gx10_install.py --root /path/to/new-install --budget-gib 100
```

Installer varsayılan olarak dry-run çalışır. Bütçe ek alanı belirtir. 50 GiB rezerv ayrıca korunur. Ölçülen mevcut bileşenler yaklaşık 54 GiB tutar. Yeni derleme cache ve geçici dosyalara göre yaklaşık 64–84+ GiB gerektirebilir. Varsayılan 100 GiB bütçe bir planlama payıdır.

## Derleme sırası

1. Yetkili pinned kaynağı edinin, kısıtlı patch ve reçeteyi inceleyin.
2. Sistem önkontrolünü yapın. Pinned LLVM, .NET, ISPC, Ninja, libc++ ve native Linux SDK hazırlayın. Sistem güvenliğini değiştirmeyin.
3. İncelenen patch'i uygulayın. GitDependencies işlemini native .NET ile yürütün ve girdileri doğrulayın.
4. Native Python ve üçüncü taraf kütüphaneleri hazırlayın. UBT, UHT ve ShaderCompileWorker için dört paralel iş kullanın.
5. UnrealEditor Linux ARM64 derlemesini yapın. CEF wrapper, EpicWebHelper ve gerekli modülleri hazırlayıp Python ve masaüstü başlatıcılarını yapılandırın.
6. Runtime ve GUI testlerini ayrı doğrulayın. Slate fallback, TLS ve sandbox korumalarını sürdürün.

## Çalıştırma durumu

Public installer yalnız plan üretir. Taşınabilir native build hook’ları ve temiz makine doğrulaması eksiktir. Çalıştırma seçenekleri reddedilir. Kısıtlı Engine patch’leri ve build girdileri dahil edilmez. Sistem paketleri otomatik kurulmaz.

Ayrı hazırlanmış kurulumda başlatıcı proje yolunu doğrudan veya `--project` ile alır. Editor açmadan kontrol etmek için `--dry-run` kullanın.
