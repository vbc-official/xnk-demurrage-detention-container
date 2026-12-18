<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-demurrage-detention-container.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-demurrage-detention-container'
)

$ErrorActionPreference = 'Stop'
$SkillId = '261'
$SkillSlug = 'xnk-demurrage-detention-container'
$RepoUrl = 'https://github.com/vbc-official/xnk-demurrage-detention-container.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin lịch trình tàu (ETA/ETD)'; Detail = 'Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi chờ xuất.' },
    @{ Field = 'Loại container & số lượng'; Detail = '20DC, 40DC, 40HC, hay container lạnh (Reefer - phí cắm điện và lưu cont rất cao).' },
    @{ Field = 'Chính sách Free Time trên Booking/Arrival Notice'; Detail = 'Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET) tại cảng đến/cảng đi.' },
    @{ Field = 'Tiến độ thông quan & năng lực rút hàng'; Detail = 'Thời gian dự kiến hoàn tất kiểm tra chuyên ngành, lấy hàng và trả vỏ rỗng.' }
)
$Checklist = @(
    'Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng.',
    'Mẫu email đàm phán xin gia hạn Free Time gửi hãng tàu/Forwarder.',
    'Bảng so sánh chi phí giữ container tại cảng vs kéo về kho bảo quản.',
    'Checklist trả vỏ rỗng tại Depot và thu hồi tiền cược container.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
