<#
.SYNOPSIS
  Build, version, privacy-check and publish the Fusion Manage partner academy to GitHub Pages.

.EXAMPLE
  .\publish.ps1 -Notes "Added Japanese edition"
  .\publish.ps1 -NoBump -Notes "README wording only"
  .\publish.ps1 -Notes "Fix estimator" -NoRelease

.NOTES
  - The version is a plain integer in VERSION. It bumps only when something under src/ changed since the last vN tag (unless -NoBump).
  - The latest build goes to docs/<lang>/index.html. Each version is also archived to docs/archive/vN/<lang>/index.html.
  - The privacy gate must report 0 hits, otherwise nothing is committed. The denylist stays OUTSIDE the repo.
  - Guardrails: missing lists block publishing; -Notes is scanned first; the staged set is scanned after git add;
    local git hooks (pre-commit, commit-msg, pre-push) run the same gate on any manual commit or push.
#>
param(
  [string]$Notes = "",
  [switch]$NoBump,
  [switch]$NoRelease,
  [string]$Denylist = "D:\FM_Partner_Enablement\_work\denylist_publish.txt",
  [string]$Translit = "D:\FM_Partner_Enablement\_work\denylist_translit.txt",
  [string]$Katakana = "D:\FM_Partner_Enablement\_work\ja_katakana_reviewed.txt",
  [string[]]$Langs = @("ko", "ja", "en")
)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
function Run($exe, [string[]]$a) { $old = $ErrorActionPreference; $ErrorActionPreference = "Continue"; & $exe @a 2>&1 | ForEach-Object { "$_" }; $code = $LASTEXITCODE; $ErrorActionPreference = $old; if ($code -ne 0) { throw "$exe $($a -join ' ') failed ($code)" } }

# 0. Guardrails: all lists must exist (no "pattern checks only" fallback), and the release notes are scanned
#    before they can reach CHANGELOG, the commit message or the GitHub release.
foreach ($f in @($Denylist, $Translit, $Katakana)) { if (-not (Test-Path $f)) { throw "Privacy list missing: $f. Publishing is blocked." } }
$Gate = @("--require-denylist", "--denylist", $Denylist, "--denylist", $Translit, "--katakana-reviewed", $Katakana)
if ($Notes) { Run python (@("-I", "tools/scan_patterns.py", "--text", $Notes) + $Gate) }
foreach ($h in @("pre-commit", "commit-msg", "pre-push")) { if (-not (Test-Path ".git/hooks/$h")) { Write-Warning "Git hook $h is missing; the staged scan below still runs." } }

# 1. Version
$ver = [int](Get-Content VERSION -Raw).Trim()
$lastTag = (git tag --list "v*" --sort=-v:refname | Select-Object -First 1)
$bumped = $false
if ($lastTag) {
  $ErrorActionPreference = "Continue"; git diff --quiet $lastTag -- src; $changed = ($LASTEXITCODE -ne 0) -or [bool](git ls-files --others --exclude-standard -- src); $ErrorActionPreference = "Stop"
  if ($changed -and -not $NoBump) { $ver++; Set-Content VERSION "$ver" -NoNewline; $bumped = $true }
} else { $bumped = $true }   # first release keeps the current VERSION
if ($bumped -and -not $Notes) { throw "Give -Notes ""what changed"" for a new version." }
$date = Get-Date -Format "yyyy-MM-dd"
Write-Host "Version v$ver ($(if ($bumped) {'new'} else {'unchanged'})) $date"

# 2. Validate + build
foreach ($l in $Langs) {
  Run python @("-I", "tools/validate.py", $l)
  Run python @("-I", "tools/build.py", $l, "--date", $date)                                   # site/ (download copy)
  Run python @("-I", "tools/build.py", $l, "--pages", "--out", "docs/$l", "--date", $date)    # latest
  if ($bumped) { Run python @("-I", "tools/build.py", $l, "--pages", "--out", "docs/archive/v$ver/$l", "--date", $date) }
}
Run python @("-I", "tools/landing.py", "--date", $date)

# 3. Privacy gate
Run python (@("-I", "tools/scan_patterns.py", "src", "site", "docs", "tools", "README.md", "README.ko.md", "README.ja.md", "CHANGELOG.md") + $Gate)

# 4. Changelog
if ($bumped) {
  $entry = "## v$ver - $date`n`n- $Notes`n`n"
  $cl = if (Test-Path CHANGELOG.md) { Get-Content CHANGELOG.md -Raw } else { "# Changelog`n`n" }
  $cl = $cl -replace "^# Changelog\s*", ("# Changelog`n`n" + $entry)
  Set-Content CHANGELOG.md $cl -NoNewline -Encoding utf8
}

# 5. Commit, tag, push, release
Run git @("add", "-A")
Run python (@("-I", "tools/scan_patterns.py", "--staged") + $Gate)   # exactly what will be committed, incl. binaries and paths
$ErrorActionPreference = "Continue"; git diff --cached --quiet; $staged = ($LASTEXITCODE -ne 0); $ErrorActionPreference = "Stop"
if ($staged) {
  $msg = if ($bumped) { "Release v$ver - $Notes" } else { "Update site ($date)$(if ($Notes) {' - ' + $Notes})" }
  Run git @("commit", "-q", "-m", $msg, "-m", "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
}
if ($bumped) { Run git @("tag", "v$ver") }
Run git @("push", "-q", "origin", "main", "--tags")
if ($bumped -and -not $NoRelease) {
  Run gh @("release", "create", "v$ver", "--title", "v$ver", "--notes", "$Notes`n`nLive: https://yjyoo122.github.io/fusion-manage-partner-academy/ · Unofficial reference, not Autodesk material.")
}
Write-Host "Done. Live in ~1 min: https://yjyoo122.github.io/fusion-manage-partner-academy/"
