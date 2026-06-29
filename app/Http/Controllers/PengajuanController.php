<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\SoilTestModel;
use App\Models\ProyekModel;
use App\Models\ReTest;
use Illuminate\Support\Facades\Auth;

class PengajuanController extends Controller
{
    public function index()
    {
        $pengajuans = SoilTestModel::where(
                'kontraktor_id',
                Auth::id()
            )
            ->with('proyek')
            ->latest()
            ->get();

        return view(
            'kontraktor.pengajuan.index',
            compact('pengajuans')
        );
    }

    public function create()
    {
        $proyeks = ProyekModel::all();

        $retests = ReTest::with('pengajuan.proyek')
            ->where('status', 'Menunggu')
            ->get();

        return view(
            'kontraktor.pengajuan.create',
            compact('proyeks', 'retests')
        );
    }

    public function store(Request $request)
    {
        $request->validate([
            'proyek_id' => 'required|exists:proyek,id',
            'jenis_pengujian' => 'required|string',
            'retest_id' => 'nullable|exists:re_tests,id',
        ]);

        SoilTestModel::create([
            'proyek_id' => $request->proyek_id,
            'kontraktor_id' => Auth::id(),
            'jenis_pengujian' => $request->jenis_pengujian,
            'status' => 'aktif',
        ]);

        // Jika pengajuan berasal dari Re-Test
        if ($request->filled('retest_id')) {

            ReTest::find($request->retest_id)
                ->update([
                    'status' => 'Diproses'
                ]);
        }

        return redirect()
            ->route('pengajuan.index')
            ->with(
                'success',
                'Jadwal uji tanah berhasil diajukan!'
            );
    }
}