# Bay-Buy Validation and Version Inventory

**Checked:** 2026-12-20

## Validation results

| Component | Command | Result |
|---|---|---|
| Web | `npm run build` | Passed: TypeScript build and Vite production build completed. |
| Web | `npm test` | Passed: TypeScript project check completed. This script does not run a separate web unit-test suite. |
| API | `npm test` | Passed: 11 tests, 0 failures. |
| Local API/Supabase preview | `GET /v1/businesses` through the local web proxy | Initial requests failed while Supabase was provisioning (`ENOTFOUND`); the latest request returns HTTP 200 with zero active verified businesses, so no catalog data is displayed. |
| Android | `gradlew.bat assembleDebug` | Not run: this checkout has no Gradle wrapper, and Gradle/ADB are not available in the checked command environment. |

The API tests cover HTTP discovery and access control, bearer-token handling,
authentication and authorization, system-administrator retention controls,
synchronization, product validation, and order input validation. The test
source files are in the API repository's `test/` directory. These results do
not constitute user-acceptance testing, a production integration test, or
verification of a hosted Supabase deployment.

## Version inventory

### Web

Declared in `baybay-basket-web/package.json`; installed versions were checked
with `npm ls --depth=0`.

| Package | Declared range | Installed |
|---|---:|---:|
| React | `^19.1.1` | `19.3.1` |
| React DOM | `^19.1.1` | `19.3.1` |
| Vite | `^7.1.7` | `7.3.8` |
| TypeScript | `^5.9.3` | `5.9.3` |
| `@supabase/supabase-js` | `^2.57.4` | `2.119.2` |

### API and local validation environment

| Tool/package | Version |
|---|---:|
| Node.js | `24.14.0` |
| npm | `11.11.0` |
| TypeScript | `5.9.3` |
| `dotenv` | `17.4.2` |
| `@supabase/supabase-js` | `2.119.2` |

### Android configuration

| Tool/package | Configured version |
|---|---:|
| Android Gradle Plugin | `8.7.3` |
| Kotlin Gradle plugin | `2.0.21` |
| Compile SDK / target SDK | `35` |
| Minimum SDK | `26` |
| AndroidX Core KTX | `1.15.0` |
| AndroidX Activity KTX | `1.10.0` |

Java `25.0.1` is available in the checked environment, but the project's
Gradle build could not be run to confirm Android toolchain compatibility.
Android Studio and IDE versions were not verified.

## Repository links

- [Web application](https://github.com/donot4tmee/bay-buy-web)
- [API and its test sources](https://github.com/donot4tmee/bay-buy-api)
- [Android application](https://github.com/donot4tmee/bay-buy-android)
- [Specifications and manuscript](https://github.com/donot4tmee/bay-buy-specs)

No separate public test-case-management or defect-management repository was
identified in the available project artifacts. Do not describe the application
as having passed user-acceptance testing unless that testing is performed and
documented.

## Visual evidence

Browser screenshots of the redesigned local web preview were captured for visual review, but are not inserted into the manuscript. The latest API request succeeds but returns no active verified businesses, so the preview still shows the empty-catalog state. Capture real web catalog screens after actual store and product data are available; Android screenshots remain pending.

## Project dates

The student reported that project work began on November 28, 2026 and was completed the following day. The manuscript deadline was reported as December 21, 2026. Screenshot capture and final manual proofread remain pending; the schedule in Figure 3 marks those tasks as planned.
