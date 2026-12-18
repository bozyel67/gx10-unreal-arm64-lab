# Troubleshooting

- Run the read-only preflight and check the free-space budget. Do not start a full build when the reserve is insufficient.
- For CEF fallback, check the launcher's runtime and sandbox diagnostics. Use the native Slate panel if sandbox validation fails. Do not disable sandbox or TLS.
- For missing Python, check the pinned native runtime and its library paths. Verify with `import unreal` inside Editor.
- For Vulkan issues, retain the shutdown log and report driver, RHI and reproducible scene. Do not suppress warnings.
- For Fab, distinguish a working store from an actual asset transfer. Check the experimental scope and supported architecture.
