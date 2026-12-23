---
name: android-apk-guide
description: Plan, build and verify Android APKs and troubleshoot Gradle, Compose, performance, testing, navigation, device support and Android app releases. Includes a topic index for Android developers.
---
# Android APK guide

Start with the existing project, its build instructions and the intended device. Identify the application module, Gradle wrapper, Android Gradle Plugin, JDK, SDK, namespace, application ID, minSdk, targetSdk, flavors, build types and installed version. Preserve the signing identity and update path.

## Build and verify

1. Match the variant to the request. For an existing trusted Gradle project, list tasks with the wrapper before choosing module-specific test, lint and assemble tasks. For example, for an app module and debug variant use ./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug when available. An Android App Bundle requires a separate distribution workflow.
2. Investigate the first concrete failure. Distinguish missing tools and unavailable dependencies from code failures. Inspect dependency versions and the Java compatibility matrix before upgrading. Keep changes scoped to the relevant module.
3. Check the actual output under the module's build/outputs/apk directory. Verify the package name, version name, version code, ABI support and minSdk using APK Analyzer or aapt. Verify the signature with apksigner verify --verbose --print-certs and compare the public certificate fingerprint for updates. Keep signing secrets private.
4. Use a test device or emulator when available. Exercise cold launch, background and resume, rotation or window resizing, permission denial, offline handling and reconnect. Check touch targets and system bars. For a WebView game, profile frame time, memory growth, audio focus and lifecycle transitions. Test sustained load separately from launch.
5. Report exact variant, filename, signing status, versions, tests run and remaining device checks. Distinguish a built artifact from an installed or published release. Keep production deployment separate from development builds.

## Android topic directory

Use the following links as a subject index. The external packages and scripts are not bundled. Check platform behavior against the official developer documentation for the target SDK.

- [agp-9-upgrade](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/build-system/agp/agp-9-upgrade)
- [camerax](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/camera/camerax)
- [android-for-cars-parked-apps](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/cars/android-for-cars-parked-apps)
- [appfunctions](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/appfunctions)
- [litert-lm](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/litert/litert-lm)
- [litert-runtime](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/litert/litert-runtime)
- [ml-kit-genai-decision](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/ml-kit-genai-decision)
- [ml-kit-genai-embedding](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/ml-kit-genai-embedding)
- [ml-kit-genai-prompt-api](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/ml-kit-genai-prompt-api)
- [mlkit-agent-api](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/device-ai/mlkit-agent-api)
- [android-cli](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/devtools/android-cli)
- [credential-holder](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/digital-credentials/credential-holder)
- [credential-issuer](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/digital-credentials/credential-issuer)
- [credential-verifier](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/digital-credentials/credential-verifier)
- [phone-number-verification](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/digital-credentials/phone-number-verification)
- [restore-credentials](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/restore-credentials)
- [verified-email](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/identity/verified-email)
- [adaptive](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/jetpack-compose/adaptive)
- [ink-app-builder](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/jetpack-compose/ink/ink-app-builder)
- [ink-custom-brush-builder](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/jetpack-compose/ink/ink-custom-brush-builder)
- [jetpack-compose-performance](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/jetpack-compose/jetpack-compose-performance)
- [migrate-xml-views-to-jetpack-compose](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose)
- [media3-cast-integration](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/media/media3-cast-integration)
- [ios-to-android](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/migration/ios-to-android)
- [navigation-3](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/navigation/navigation-3)
- [navigation-event](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/navigation/navigation-event)
- [anr-audit-and-fix](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/performance/anr-audit-and-fix)
- [r8-analyzer](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/performance/r8-analyzer)
- [engage-sdk-integration](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/play/engage-sdk-integration)
- [play-billing-library-version-upgrade](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/play/play-billing-library-version-upgrade)
- [play-policy-insights](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/play/play-policy-insights)
- [android-profiler](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/profilers/android-profiler)
- [android-intent-security](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/security/android-intent-security)
- [android-jni-security](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/security/android-jni-security)
- [android-permissions-security](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/security/android-permissions-security)
- [edge-to-edge](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/system/edge-to-edge)
- [glance-appwidget-updates-and-memory](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/system/glance-appwidget-updates-and-memory)
- [glance-canonical-layouts](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/system/glance-canonical-layouts)
- [testing-setup](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/testing/testing-setup)
- [leanback-to-compose-tv-migration](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/tv/leanback-to-compose-tv-migration)
- [wear-compose-m3](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/wear/wear-compose-m3)
- [wear-widgets](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/wear/wear-widgets)
- [display-glasses-with-jetpack-compose-glimmer](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/xr/display-glasses-with-jetpack-compose-glimmer)
- [projected-hardware](https://github.com/android/skills/tree/8e780adf75c24cefcd8d0f239c4b9cd0a4227724/xr/projected-hardware)
