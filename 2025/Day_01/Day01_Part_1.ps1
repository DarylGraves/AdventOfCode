$file = Get-Content -Path ./Input.txt

$currentNo = 50
$countOfZeros = 0

foreach ($row in $file) {
    $direction = $row[0]
    $number = ($row | Select-String '\d.*').Matches[0].Value

    $addOrSubtract = $direction -eq "L" ? 'Subtract' : 'Add'

    if ($addOrSubtract -eq "Add") {
        Write-Host "$currentNo + $number = " -NoNewline
    }
    else {
        Write-Host "$currentNo - $number = " -NoNewline
    }

    switch ($addOrSubtract) {
        'Add' { $currentNo = (($currentNo += $number) % 100) }
        'Subtract' { 
            if (($currentNo - $number) -lt 0) {
                $toSubtract = ($currentNo - $number) * -1
                $currentNo = (100 - $toSubtract) % 100
            }
            else {
                $currentNo -= $number
            }
        }
    }

    Write-Host "$currentNo"

    if ($currentNo -eq 0) {
        $countOfZeros += 1
    }

}

Write-Host "Count of Zeros: $countOfZeros"
