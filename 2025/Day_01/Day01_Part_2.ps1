# Note: Not happy with this one.
# I preferred the idea of using "% 10" to get the number of clicks but couldn't get it
# working and eventually gave up!

$file = Get-Content -Path './Input.txt'

$currentNo = 50
$clicks = 0

foreach ($row in $file) {
    $direction = $row[0]
    $number = [int] ($row | Select-String '\d.*').Matches[0].Value

    $addOrSubtract = $direction -eq "L" ? 'Subtract' : 'Add'

    for ($i = 0; $i -lt $number; $i++) {
        switch ($addOrSubtract) {
            'Add' { $currentNo += 1 }
            'Subtract' { $currentNo -= 1 }
        }

        if ($currentNo -eq 100) { $currentNo = 0 }
        if ($currentNo -eq -1) { $currentNo = 99 }
        if ($currentNo -eq 0) { $clicks += 1 }
    }
}

Write-Host "Clicks: $clicks"