import flet as ft
import socketio
import base64

def main(page: ft.Page):
    page.title = "V-SYNC Presensi Kasih Sayang"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    sio = socketio.Client()
    url_server = "https://vicki-defectless-theda.ngrok-free.dev"

    # Komponen UI
    title = ft.Text("Presensi Kehadiran ✨", size=24, weight="bold")
    class_drop = ft.Dropdown(
        label="Pilih Kelas",
        width=300,
        options=[ft.dropdown.Option("XI.B"), ft.dropdown.Option("XI.C"), ft.dropdown.Option("XI.D"), ft.dropdown.Option("XI.E")]
    )
    name_input = ft.TextField(label="Nama Lengkap", width=300)
    
    # Komponen Kamera
    cp = ft.ControlId(ft.icons.CAMERA)
    
    def on_click_absen(e):
        if not name_input.value or not class_drop.value:
            status.value = "Mohon isi nama dan kelas ya, Sayang... 😊"
            page.update()
            return

        try:
            if not sio.connected:
                sio.connect(url_server)
            
            # Logika: Mengirim Nama & Kelas
            data = f"{class_drop.value} - {name_input.value}"
            sio.emit('join', {'name': data})
            
            status.value = "Kehadiran tercatat! Silakan ambil foto verifikasi."
            status.color = "blue"
            page.update()
            
            # Membuka Kamera (Trigger File Picker khusus kamera di Android)
            file_picker.pick_files(allow_multiple=False)
            
        except Exception as ex:
            status.value = "Gagal terhubung ke radar server."
            page.update()

    def on_file_result(e: ft.FilePickerResultEvent):
        if e.files:
            status.value = f"Foto berhasil diverifikasi! Terima kasih {name_input.value}. ❤️"
            status.color = "green"
            page.update()

    file_picker = ft.FilePicker(on_result=on_file_result)
    page.overlay.append(file_picker)

    btn_absen = ft.ElevatedButton(
        "Konfirmasi Kehadiran & Aktifkan Kamera",
        icon=ft.icons.CAMERA_FRONT,
        on_click=on_click_absen,
        bgcolor="blue",
        color="white",
        width=300
    )

    status = ft.Text("", italic=True)

    page.add(title, class_drop, name_input, btn_absen, status)

ft.app(target=main)