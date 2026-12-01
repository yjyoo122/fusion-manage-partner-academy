<#
.SYNOPSIS
  Regenerate the language "door" preview images (docs/assets/door-<lang>.png) from the real cover page.
  Run after the cover changes:  .\tools\make_doors.ps1
#>
$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$tmp = Join-Path $env:TEMP "fmacad_doors"
New-Item -ItemType Directory -Force $tmp, (Join-Path $root "docs\assets") | Out-Null
function Shot([string[]]$a) {
  $pr = Start-Process -FilePath $edge -PassThru -WindowStyle Hidden -ArgumentList $a
  if (-not $pr.WaitForExit(45000)) {
    Get-CimInstance Win32_Process -Filter "Name='msedge.exe'" | Where-Object { $_.CommandLine -like '*fmacad_doors*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    Write-Warning "capture timed out: $($a[-1])"
  }
  Start-Sleep -Milliseconds 800
}
$prep = @"
<script>localStorage.clear();localStorage.setItem('fmacad:1:ack',JSON.stringify({v:'1',ts:1}));
setInterval(function(){document.querySelectorAll('.cv-st b').forEach(function(b){b.textContent=b.getAttribute('data-to')})},50);</script>
<style>.side,.menu-btn,.banner,.resume,.cv-down,.cv-first,.cv-st{display:none!important}.main{margin-left:0!important}.cv{min-height:720px!important}
.cv-k,.cv-t,.cv-s,.cv-cta,.cv-st{animation:none!important;opacity:1!important}</style>
"@
$live = @("ko", "ja", "en") | Where-Object { Test-Path (Join-Path $root "src\content\$_.json") }
foreach ($l in $live) {
  & python -I (Join-Path $root "tools\build.py") $l --pages --out (Join-Path $tmp $l) | Out-Null
  $html = [IO.File]::ReadAllText((Join-Path $tmp "$l\index.html"))
  $i = $html.IndexOf('<script>window.ACADEMY')
  $page = Join-Path $tmp "door_$l.html"
  [IO.File]::WriteAllText($page, $html.Insert($i, $prep), [Text.UTF8Encoding]::new($false))
  $out = Join-Path $root "docs\assets\door-$l.png"
  Shot @('--headless=new', '--disable-gpu', "--user-data-dir=$tmp\prof_$l", '--window-size=1280,720', '--hide-scrollbars', '--virtual-time-budget=6000', "--screenshot=$out", ("file:///" + ($page -replace '\\', '/')))
  Write-Host "door-$l.png" (Test-Path $out)
}
if ($live -contains "en") { exit 0 }
# English placeholder (coming soon)
$en = Join-Path $tmp "door_en.html"
[IO.File]::WriteAllText($en, @"
<!DOCTYPE html><html><body style="margin:0;background:#000;color:#fff;font-family:Arial,sans-serif;width:1280px;height:720px;display:flex;flex-direction:column;justify-content:center;padding:0 96px;box-sizing:border-box;position:relative;overflow:hidden">
<div style="position:absolute;right:-120px;top:120px;width:620px;height:620px;border-radius:50%;border:1px dashed #555"></div>
<div style="position:absolute;right:20px;top:260px;width:340px;height:340px;border-radius:50%;border:1px solid #333"></div>
<div style="font-size:15px;letter-spacing:.14em;color:#A3A3A3">UNOFFICIAL REFERENCE</div>
<div style="font-size:76px;font-weight:700;line-height:84px;margin:20px 0">Fusion Manage<br><span style="color:#FFFF00">partner</span><br>implementation guide</div>
<div style="display:inline-block;align-self:flex-start;border:1px dashed #888;color:#C9C9C9;padding:14px 28px;font-size:22px;border-radius:4px">English edition &middot; coming soon</div>
</body></html>
"@, [Text.UTF8Encoding]::new($false))
$out = Join-Path $root "docs\assets\door-en.png"
Shot @('--headless=new', '--disable-gpu', "--user-data-dir=$tmp\prof_en", '--window-size=1280,720', '--hide-scrollbars', "--screenshot=$out", ("file:///" + ($en -replace '\\', '/')))
Write-Host "door-en.png" (Test-Path $out)
