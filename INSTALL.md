# Installation

## Prerequisites

Use an ARM64 Linux host with a supported NVIDIA Vulkan driver, Git, GCC, make, CMake, Python 3 and at least 50 GiB free after installation. Obtain authorized access to [Epic's source repository](https://github.com/UnrealEngine/UnrealEngine) and review the [source instructions](https://dev.epicgames.com/documentation/en-us/unreal-engine/downloading-source-code-in-unreal-engine) and [EULA](https://www.unrealengine.com/eula/unrealengine). Do not share credentials. The pinned commit is `3eff67728f3af055923319b71972e86b39cc77bd`.

The validated host used Clang/libc++ 20.1.8, .NET 10.0.404, ISPC 1.25.3, Ninja 1.13.2 and CPython 3.13.17. See the restricted inventory for exact sources, hashes and relationships. Verify downloads against trusted upstream manifests before use. The official CEF 147 runtime uses API 14700. System libraries and SDK versions must be checked against the recipe.

## Preflight and plan

From this directory, run

```sh
python3 tools/gx10_preflight.py --root /path/to/new-install --budget-gib 100
python3 tools/gx10_install.py --root /path/to/new-install --budget-gib 100
```

The installer defaults to a dry run. The budget is additional space, and the 50 GiB reserve is separate. The measured existing components total about 54 GiB. A new build is estimated at 64–84+ GiB before the reserve, depending on caches and temporary files. The default 100 GiB budget is a planning allowance, not a guarantee.

## Build sequence

1. Obtain the authorized pinned source and review the restricted patch and recipe.
2. Preflight the system and provision pinned LLVM, .NET, ISPC, Ninja, libc++ and the native Linux SDK. Do not change system security settings.
3. Apply the reviewed source patch. Run pinned GitDependencies with native .NET and validate inputs.
4. Prepare native Python and third-party libraries. Build UBT, UHT and ShaderCompileWorker with four parallel actions.
5. Build UnrealEditor for Linux ARM64. Prepare CEF wrapper, EpicWebHelper and required modules, then configure Python and desktop launchers.
6. Validate the runtime and GUI separately. Preserve Slate fallback and TLS and sandbox protections.

## Execution status

The public installer is plan-only. Portable native build hooks and clean-machine validation are incomplete. The installer rejects execution flags. Restricted Engine patches and build inputs are excluded. No system packages are installed automatically.

The launcher accepts a project path or `--project` after a separately prepared installation. Use `--dry-run` to check the launcher without opening Editor.
