<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class ReTest extends Model
{
    protected $fillable = [
        'pengajuan_id',
        'pemilik_id',
        'alasan',
        'status'
    ];

    public function pengajuan(): BelongsTo
    {
        return $this->belongsTo(
            SoilTestModel::class,
            'pengajuan_id'
        );
    }

    public function pemilik(): BelongsTo
    {
        return $this->belongsTo(
            User::class,
            'pemilik_id'
        );
    }
}