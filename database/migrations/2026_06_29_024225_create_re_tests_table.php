<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('re_tests', function (Blueprint $table) {
            $table->id();

            $table->foreignId('pengajuan_id')
                ->constrained('j1_pengajuan_uji_tanah')
                ->cascadeOnDelete();

            $table->foreignId('pemilik_id')
                ->constrained('users')
                ->cascadeOnDelete();

            $table->text('alasan')->nullable();

            $table->enum('status', [
                'Menunggu',
                'Diproses',
                'Selesai'
            ])->default('Menunggu');

            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('re_tests');
    }
};