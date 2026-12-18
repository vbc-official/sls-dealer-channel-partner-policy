<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-dealer-channel-partner-policy.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-dealer-channel-partner-policy'
)

$ErrorActionPreference = 'Stop'
$SkillId = '191'
$SkillSlug = 'sls-dealer-channel-partner-policy'
$RepoUrl = 'https://github.com/vbc-official/sls-dealer-channel-partner-policy.git'

$RequiredInputs = @(
    @{ Field = 'Cấu trúc giá bán lẻ đề xuất (RRP) & Giá vốn'; Detail = 'Giá bán lẻ thị trường mong muốn và tổng biên độ chiết khấu tối đa có thể chia cho toàn hệ thống kênh.' },
    @{ Field = 'Phân cấp đối tác dự kiến'; Detail = 'Nhà phân phối độc quyền vùng (NPP), Đại lý cấp 1, Đại lý cấp 2, CTV/Affiliate.' },
    @{ Field = 'Kênh bán hàng hiện hữu'; Detail = 'Tỷ trọng bán trực tiếp của công ty (Website, Sàn TMĐT, B2B Sales) so với kênh đại lý.' },
    @{ Field = 'Rủi ro thị trường hiện tại'; Detail = 'Tình trạng phá giá, hàng giả, hoặc tranh chấp khách hàng giữa các kênh.' }
)
$Checklist = @(
    'Tài liệu Chính sách đại lý & Nhà phân phối (Chiết khấu, Thưởng Rebate, Điều kiện công nợ, Hỗ trợ MDF).',
    'Quy chế Bảo vệ cơ hội (Deal Registration) và Phân định ranh giới kênh bán trực tiếp vs đại lý.',
    'Chế tài xử lý vi phạm bán lấn vùng và bán phá giá.',
    'Khung nội dung cốt lõi cho Hợp đồng nguyên tắc đại lý thương mại.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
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
