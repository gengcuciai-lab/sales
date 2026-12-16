# Pemasangan pilihan untuk Windows x64

Komputer yang sudah dipasang tidak perlu menjalankan langkah ini lagi.
Untuk komputer baharu, gunakan PowerShell, Python 3.13 dan Codex CLI.
Jalankan arahan dari akar repo selepas menyediakan .venv seperti dalam README utama.

## 1. Sediakan fail

Letakkan ZIP asal berikut dalam Downloads. [packages.json](packages.json)
merekodkan commit sumber dan SHA-256. ZIP daripada commit lain atau ZIP
yang dimampatkan semula akan gagal semakan. Simpan salinan ZIP asal secara berasingan.

- skills-main.zip daripada mattpocock/skills
- i-have-adhd-main.zip daripada ayghri/i-have-adhd
- TokenEconomizer-main.zip daripada microsoft/TokenEconomizer

rtk-develop.zip ialah rujukan sumber pilihan. Skrip menggunakan keluaran
Windows RTK 0.49.0 dan menyemak hash arkib sumber jika ada.

```powershell
$tools = Join-Path $HOME 'SalesTools'
$rtk = (Get-Content ./setup/packages.json -Raw | ConvertFrom-Json).'rtk.zip'
$zip = Join-Path $HOME 'Downloads/rtk.zip'
if (!(Test-Path $zip)) { Invoke-WebRequest $rtk.url -OutFile $zip }
.\.venv\Scripts\python.exe setup/prepare.py --target $tools
if ($LASTEXITCODE) { throw 'Semak fail ZIP dan gunakan folder sasaran baharu.' }
```

Skrip menyemak hash sebelum menulis, menyediakan pelancar Windows dan
menyalin kod Python ke dalam plugin. Kekalkan lokasi Python dan folder
pemasangan kerana hook menggunakan laluan tempatan.

## 2. Pasang dalam profil pengguna

Semak kandungan kemahiran dan plugin dahulu. Hook TokenEconomizer boleh
membaca rekod sesi dan mengubah tetapan alat projek. Langkah ini menambah
41 kemahiran dan mendaftarkan plugin dengan lima kemahiran lagi.

```powershell
$profileRoot = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME\.codex" }
$skills = Join-Path $profileRoot 'skills'
$items = Get-ChildItem "$tools\skills" -Directory
foreach ($item in $items) {
    if (Test-Path (Join-Path $skills $item.Name)) { throw "Sudah ada $($item.Name)" }
}
New-Item -ItemType Directory -Force $skills | Out-Null
$items | Copy-Item -Destination $skills -Recurse -ErrorAction Stop
codex plugin marketplace add "$tools\TokenEconomizer-main"
if ($LASTEXITCODE) { throw 'Semak marketplace Codex.' }
codex plugin add tokeneconomizer@tokeneconomizer
if ($LASTEXITCODE) { throw 'Semak plugin Codex.' }
$bin = "$tools\bin"
$userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
if ($userPath -split ';' -notcontains $bin) {
    [Environment]::SetEnvironmentVariable('Path', (@($userPath, $bin) -ne '' -join ';'), 'User')
}
$env:Path += ";$bin"
```

## 3. Uji

Buka semula Codex. Semak permintaan kepercayaan hook jika dipaparkan.
Dalam terminal di folder SALES, jalankan arahan berikut.

```powershell
rtk --version
rtk git status
te status
```

RTK digunakan melalui awalan rtk. Jika terminal terhad gagal mencari
direktori konfigurasi, tetapkan `$env:CLAUDE_CONFIG_DIR = "$HOME\.claude"`
dan `$env:CODEX_HOME = "$HOME\.codex"` jika kedua-duanya belum ditetapkan.
Selepas menamatkan satu sesi Codex, semak bilangan sesi melalui `te status`.
