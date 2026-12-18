# Sorun giderme

- Salt okunur önkontrolü çalıştırıp boş alan bütçesini inceleyin. Rezerv yetersizse tam derleme başlatmayın.
- CEF fallback için runtime ve sandbox tanılamalarını kontrol edin. Sandbox doğrulanmazsa native Slate kullanın. Sandbox veya TLS korumasını kapatmayın.
- Python eksikse pinned native runtime ve kütüphane yollarını inceleyin. Editor içinde `import unreal` ile doğrulayın.
- Vulkan sorunlarında kapanış günlüğünü, sürücüyü, RHI bilgisini ve tekrarlanabilir sahneyi kaydedin. Uyarıları bastırmayın.
- Fab mağazasının açılması ile gerçek asset aktarımını ayrı değerlendirin. Deneysel kapsamı ve mimari desteğini kontrol edin.
