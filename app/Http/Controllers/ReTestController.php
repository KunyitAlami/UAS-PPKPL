<?php

namespace App\Http\Controllers;

use App\Models\ReTest;
use App\Models\SoilTestModel;
use Illuminate\Support\Facades\Auth;

class ReTestController extends Controller
{
    public function store($id)
    {
        $pengajuan = SoilTestModel::findOrFail($id);

        // Hanya boleh jika status tidak layak
        if (strtolower($pengajuan->status) !== 'tidak layak') {

            return back()->with(
                'error',
                'Re-Test hanya dapat diajukan jika status Tidak Layak.'
            );
        }

        // Cegah duplikasi
        $sudahAda = ReTest::where(
            'pengajuan_id',
            $pengajuan->id
        )->exists();

        if ($sudahAda) {

            return back()->with(
                'error',
                'Re-Test sudah pernah diajukan.'
            );
        }

        ReTest::create([
            'pengajuan_id' => $pengajuan->id,
            'pemilik_id' => Auth::id(),
            'status' => 'Menunggu'
        ]);

        // SoilTestModel::create([
        //     'proyek_id' => $pengajuan->proyek_id,
        //     'kontraktor_id' => $pengajuan->kontraktor_id,
        //     'jenis_pengujian' => $pengajuan->jenis_pengujian,
        //     'status' => 'Re-Test',
        // ]);

        return redirect()
            ->route('pemilik.index')
            ->with(
                'success',
                'Permintaan Re-Test berhasil diajukan.'
            );
    }
}