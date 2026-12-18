# Known limitations

- Fab is experimental and disabled by default. Store browsing and login were observed in isolated tests. Fab asset transfer failed. Local Interchange import does not establish Fab delivery.
- Autodesk FBX is disabled.
- CEF works from the desktop shortcut in the observed environment. GNOME application menu and dock launches may fall back to native Slate because of sandbox restrictions. No system security policy changes are included.
- Vulkan shutdown may report unfreed Buffer resources. The root cause remains unproven. Successful exit does not establish clean resource release.
- Epic v26 ABI compatibility has not been verified.
- Clean-machine installation and long-duration stability are NOT_TESTED. Portable native build hooks remain incomplete.

The public installer cannot execute. Its portable hooks and clean-machine validation are incomplete.
