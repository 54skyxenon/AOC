<?php
$filename = 'inputs/day25.txt';
$lines = file($filename, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);

function solvePart1(array &$lines): int
{
    $schematics = [];
    $currentSchematic = [];
    for ($i = 0; $i < count($lines); $i++) {
        if ($i > 0 and $i % 7 === 0) {
            $schematics[] = $currentSchematic;
            $currentSchematic = [$lines[$i]];
        } else {
            $currentSchematic[] = $lines[$i];
        }
    }
    $schematics[] = $currentSchematic;

    $locks = [];
    $keys = [];

    foreach ($schematics as $schematic) {
        $pattern = [];

        if ($schematic[0] === str_repeat('#', strlen($schematic[0]))) {
            for ($col = 0; $col < strlen($schematic[0]); $col++) {
                $row = 1;
                $height = 0;
                while ($row < count($schematic) and $schematic[$row][$col] === '#') {
                    $height++;
                    $row++;
                }
                $pattern[] = $height;
            }

            $locks[] = $pattern;
        } else {
            for ($col = 0; $col < strlen($schematic[0]); $col++) {
                $row = count($schematic) - 2;
                $height = 0;
                while ($row >= 0 and $schematic[$row][$col] === '#') {
                    $height++;
                    $row--;
                }
                $pattern[] = $height;
            }

            $keys[] = $pattern;
        }
    }

    $ans = 0;

    foreach ($locks as $lock) {
        foreach ($keys as $key) {
            $noOverlap = true;

            for ($i = 0; $i < count($lock); $i++) {
                if ($lock[$i] + $key[$i] >= count($schematics[0]) - 1) {
                    $noOverlap = false;
                    break;
                }
            }

            $ans += $noOverlap;
        }
    }

    return $ans;
}

function solvePart2(): string
{
    return "Congratulations!";
}

echo solvePart1($lines) . "\n";
echo solvePart2() . "\n";
