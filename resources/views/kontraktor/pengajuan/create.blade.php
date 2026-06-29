<div class="max-w-xl mx-auto bg-white border rounded-xl shadow-sm p-6">

    <h2 class="text-lg font-semibold mb-4">
        Ajukan Jadwal Uji Tanah
    </h2>

    <form action="{{ route('pengajuan.store') }}"
          method="POST"
          class="space-y-4">

        @csrf

        {{-- Hidden input untuk menyimpan id re-test --}}
        <input type="hidden"
               name="retest_id"
               id="retest_id">

        {{-- Pilih Proyek --}}
        <div>
            <label class="block text-sm font-medium mb-1">
                Pilih Proyek
            </label>

            <select
                name="proyek_id"
                id="proyek_id"
                required
                class="w-full border rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400">

                <option value="">
                    -- Pilih Proyek --
                </option>

                {{-- Pengajuan Baru --}}
                @foreach($proyeks as $proyek)

                    <option
                        value="{{ $proyek->id }}"
                        data-retest=""
                        data-jenis="">

                        {{ $proyek->nama_proyek ?? 'Proyek ID: '.$proyek->id }}

                    </option>

                @endforeach


                {{-- Permintaan Re-Test --}}
                @if($retests->count() > 0)

                    <optgroup label="===== Permintaan Re-Test =====">

                        @foreach($retests as $retest)

                            <option
                                value="{{ $retest->pengajuan->proyek_id }}"
                                data-retest="{{ $retest->id }}"
                                data-jenis="{{ $retest->pengajuan->jenis_pengujian }}">

                                {{ $retest->pengajuan->proyek->nama_proyek }}
                                -
                                {{ $retest->pengajuan->jenis_pengujian }}
                                (Re-Test)

                            </option>

                        @endforeach

                    </optgroup>

                @endif

            </select>
        </div>


        {{-- Jenis Pengujian --}}
        <div>
            <label class="block text-sm font-medium mb-1">
                Jenis Pengujian
            </label>

            <select
                name="jenis_pengujian"
                id="jenis_pengujian"
                required
                class="w-full border rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400">

                <option value="">
                    -- Pilih Jenis --
                </option>

                <option value="Sondir">
                    Sondir
                </option>

                <option value="Boring">
                    Boring (SPT)
                </option>

            </select>
        </div>


        {{-- Tombol --}}
        <div class="pt-2">
            <button
                type="submit"
                class="w-full bg-blue-500 text-white py-2 rounded-lg hover:bg-blue-600 transition">

                Ajukan Jadwal

            </button>
        </div>

    </form>

</div>


<script>
    document.getElementById('proyek_id')
        .addEventListener('change', function () {

            let selected =
                this.options[this.selectedIndex];

            let retestId =
                selected.getAttribute('data-retest');

            let jenis =
                selected.getAttribute('data-jenis');

            // Simpan id re-test ke hidden input
            document.getElementById('retest_id').value =
                retestId ?? '';

            // Jika ini Re-Test, otomatis isi jenis pengujian
            if (jenis) {
                document.getElementById('jenis_pengujian').value =
                    jenis;
            }
        });
</script>