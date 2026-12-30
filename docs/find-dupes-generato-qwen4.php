<?php

declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    fwrite(STDERR, "Questo script puo' essere eseguito solo da CLI.\n");
    exit(1);
}

$root = dirname(__DIR__);
require_once $root . '/public_html/core/db.php';

function normalizeEmail(mixed $email): ?string
{
    if (!is_string($email)) {
        return null;
    }

    $normalized = mb_strtolower(trim($email));

    return $normalized === '' ? null : $normalized;
}

function normalizePhone(mixed $phone): ?string
{
    if (!is_string($phone)) {
        return null;
    }

    $digits = preg_replace('/[^0-9]/', '', $phone);
    if ($digits === null || $digits === '') {
        return null;
    }

    if (str_starts_with($digits, '0039')) {
        $digits = substr($digits, 4);
    } elseif (str_starts_with($digits, '39') && strlen($digits) > 10) {
        $digits = substr($digits, 2);
    }

    return strlen($digits) >= 6 ? $digits : null;
}

$stmt = $pdo->prepare('SELECT id, email, phone FROM leads');
$stmt->execute();

$byEmail = [];
$byPhone = [];

while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
    $id = (int) $row['id'];

    $email = normalizeEmail($row['email'] ?? null);
    if ($email !== null) {
        $byEmail[$email][] = $id;
    }

    $phone = normalizePhone($row['phone'] ?? null);
    if ($phone !== null) {
        $byPhone[$phone][] = $id;
    }
}

ksort($byEmail, SORT_STRING);
ksort($byPhone, SORT_STRING);

$emailGroups = 0;
$emailLeads = 0;

foreach ($byEmail as $email => $ids) {
    if (count($ids) < 2) {
        continue;
    }

    sort($ids);
    $emailGroups++;
    $emailLeads += count($ids);

    echo 'EMAIL ' . $email . ' -> ' . implode(',', $ids) . PHP_EOL;
}

$phoneGroups = 0;
$phoneLeads = 0;

foreach ($byPhone as $phone => $ids) {
    if (count($ids) < 2) {
        continue;
    }

    sort($ids);
    $phoneGroups++;
    $phoneLeads += count($ids);

    echo 'PHONE ' . $phone . ' -> ' . implode(',', $ids) . PHP_EOL;
}

echo 'TOTALI email=' . $emailGroups . ' (' . $emailLeads . ') telefono=' . $phoneGroups . ' (' . $phoneLeads . ')' . PHP_EOL;
