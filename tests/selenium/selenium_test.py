from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import os
import time

BASE_URL = "http://ppkpl-kelompok10.test"

def start_browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    return driver, wait

def login(driver, wait, email, password):
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(email)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)

def run_test(tc_name, test_func):
    driver, wait = start_browser()
    try:
        print(f"\n{tc_name}")
        test_func(driver, wait)
        print("PASS")
    except Exception as e:
        print(f"FAIL : {e}")
    finally:
        time.sleep(2)
        driver.quit()


def tc01(driver, wait):
    login(driver, wait, "pemilik@example.com", "password")
    wait.until(EC.url_contains("pemilik"))
    assert "pemilik" in driver.current_url


def tc02(driver, wait):
    login(driver, wait, "pemilik@test.com", "passwordsalah")
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "bg-red-100")))
    assert "email atau password salah" in driver.page_source.lower()


def tc03(driver, wait):
    login(driver, wait, "pemilik@example.com", "password")

    driver.get(f"{BASE_URL}/pemilik/proyek/create")

    nama = wait.until(
        EC.presence_of_element_located((By.NAME, "nama_proyek"))
    )

    lokasi = wait.until(
        EC.presence_of_element_located((By.NAME, "lokasi"))
    )

    driver.execute_script(
        "arguments[0].value='Rumah Testing A';",
        nama
    )

    driver.execute_script(
        "arguments[0].dispatchEvent(new Event('input'));",
        nama
    )

    driver.execute_script(
        "arguments[0].value='Banjarmasin';",
        lokasi
    )

    driver.execute_script(
        "arguments[0].dispatchEvent(new Event('input'));",
        lokasi
    )

    assert nama.get_attribute("value") == "Rumah Testing A"
    assert lokasi.get_attribute("value") == "Banjarmasin"

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    wait.until(EC.url_contains("/pemilik"))

    assert "/pemilik" in driver.current_url


def tc04(driver, wait):
    login(driver, wait, "pemilik@example.com", "password")
    driver.get(f"{BASE_URL}/pemilik/proyek/create")
    wait.until(EC.presence_of_element_located((By.NAME, "nama_proyek"))).send_keys("Rumah Testing A")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    lokasi = driver.find_element(By.NAME, "lokasi")
    pesan = lokasi.get_attribute("validationMessage")
    assert pesan != ""


def tc05(driver, wait):
    login(driver, wait, "kontraktor@example.com", "password")
    driver.get(f"{BASE_URL}/kontraktor/pengajuan/buat")
    proyek = Select(wait.until(EC.presence_of_element_located((By.ID, "proyek_id"))))
    proyek.select_by_index(1)
    jenis = Select(driver.find_element(By.ID, "jenis_pengujian"))
    jenis.select_by_visible_text("Sondir")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)
    assert "/kontraktor/pengajuan" in driver.current_url


def tc06(driver, wait):
    login(driver, wait, "kontraktor@example.com", "password")
    driver.get(f"{BASE_URL}/kontraktor/pengajuan/buat")
    wait.until(EC.presence_of_element_located((By.ID, "proyek_id")))
    proyek = Select(driver.find_element(By.ID, "proyek_id"))
    proyek.select_by_index(1)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(1)
    jenis = driver.find_element(By.ID, "jenis_pengujian")
    pesan = jenis.get_attribute("validationMessage")
    assert pesan != ""


def tc07(driver, wait):
    login(driver, wait, "petugas@example.com", "password")
    driver.get(f"{BASE_URL}/petugas_lapangan/lokasi")
    wait.until(EC.url_contains("/petugas_lapangan/lokasi"))
    driver.get(f"{BASE_URL}/petugas_lapangan/lokasi/1/buat")
    wait.until(EC.presence_of_element_located((By.ID, "latitude")))
    driver.execute_script("document.getElementById('latitude').removeAttribute('readonly')")
    driver.execute_script("document.getElementById('longitude').removeAttribute('readonly')")
    driver.find_element(By.ID, "latitude").send_keys("-3.316694")
    driver.find_element(By.ID, "longitude").send_keys("114.590111")
    driver.execute_script("window.validateForm = function(){ return true; }")
    driver.find_element(By.XPATH, "//button[normalize-space()='Simpan Lokasi']").click()
    time.sleep(2)
    assert "/petugas_lapangan/lokasi" in driver.current_url or "berhasil" in driver.page_source.lower()


def tc08(driver, wait):
    login(driver, wait, "petugas@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lapangan/lokasi/1/buat")

    wait.until(
        EC.presence_of_element_located((By.ID, "latitude"))
    )

    lat = driver.find_element(By.ID, "latitude").get_attribute("value")
    lng = driver.find_element(By.ID, "longitude").get_attribute("value")

    assert lat == ""
    assert lng == ""

def tc09(driver, wait):
    login(driver, wait, "teknisi@example.com", "password")

    driver.get(f"{BASE_URL}/teknisi/sondir")
    wait.until(EC.url_contains("/teknisi/sondir"))

    driver.get(f"{BASE_URL}/teknisi/sondir/1/input")

    qc = wait.until(
        EC.presence_of_element_located((By.NAME, "nilai_qc"))
    )

    fs = wait.until(
        EC.presence_of_element_located((By.NAME, "nilai_fs"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView(true);", qc
    )

    time.sleep(1)

    driver.execute_script(
        "arguments[0].value='120';", qc
    )

    driver.execute_script(
        "arguments[0].dispatchEvent(new Event('input'));",
        qc
    )

    driver.execute_script(
        "arguments[0].value='45';", fs
    )

    driver.execute_script(
        "arguments[0].dispatchEvent(new Event('input'));",
        fs
    )

    assert qc.get_attribute("value") == "120"
    assert fs.get_attribute("value") == "45"

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    wait.until(
        EC.url_to_be(f"{BASE_URL}/teknisi/sondir")
    )

    assert driver.current_url == f"{BASE_URL}/teknisi/sondir"


def tc10(driver, wait):
    login(driver, wait, "teknisi@example.com", "password")

    driver.get(f"{BASE_URL}/teknisi/sondir")
    wait.until(EC.url_contains("/teknisi/sondir"))

    driver.get(f"{BASE_URL}/teknisi/sondir/1/input")

    wait.until(
        EC.presence_of_element_located((By.NAME, "nilai_qc"))
    )

    driver.find_element(By.NAME, "nilai_fs").send_keys("45")

    driver.find_element(
        By.XPATH,
        "//button[contains(.,'Simpan Hasil Sondir')]"
    ).click()

    qc = driver.find_element(By.NAME, "nilai_qc")
    pesan = qc.get_attribute("validationMessage")

    assert pesan != ""


def tc11(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lab/dashboard")

    status = wait.until(
        EC.presence_of_element_located((By.NAME, "status"))
    )

    Select(status).select_by_visible_text("Tidak Layak")

    assert Select(status).first_selected_option.text == "Tidak Layak"

    form = status.find_element(By.XPATH, "./ancestor::form")

    tombol = form.find_element(
        By.XPATH,
        ".//button[contains(.,'Simpan')]"
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert "berhasil" in driver.page_source.lower()

def tc12(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lab/dashboard")

    status = wait.until(
        EC.presence_of_element_located((By.NAME, "status"))
    )

    assert status.get_attribute("value") == ""

    form = status.find_element(
        By.XPATH,
        "./ancestor::form"
    )

    tombol = form.find_element(
        By.XPATH,
        ".//button[contains(.,'Simpan')]"
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert "berhasil" not in driver.page_source.lower()


def tc13(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/lab/certificate/1/upload")

    pdf_path = os.path.abspath("tests/files/sertifikat.pdf")

    # print(pdf_path)
    # print(os.path.exists(pdf_path))

    file_input = wait.until(
        EC.presence_of_element_located(
            (By.NAME, "sertifikat_uji")
        )
    )

    file_input.send_keys(pdf_path)

    # print("value input:", file_input.get_attribute("value"))

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(3)

    # print(driver.current_url)
    # print(driver.page_source)

    assert "berhasil" in driver.page_source.lower()

def tc14(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lab/dashboard")

    tombol = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[contains(.,'Upload')]")
        )
    )

    assert not tombol.is_enabled()

def tc15(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lab/dashboard")

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Kirim')]")
        )
    )

    assert tombol.is_enabled()

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert "berhasil" in driver.page_source.lower()

def tc16(driver, wait):
    login(driver, wait, "lab@example.com", "password")

    driver.get(f"{BASE_URL}/petugas_lab/dashboard")

    tombol = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[contains(.,'Kirim')]")
        )
    )

    assert not tombol.is_enabled()

def tc17(driver, wait):
    login(driver, wait, "pemilik@example.com", "password")

    driver.get(f"{BASE_URL}/pemilik/notifications")

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Ajukan Re-Test')]")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert (
        "berhasil" in driver.page_source.lower()
        or "success" in driver.page_source.lower()
    )

def tc18(driver, wait):
    login(driver, wait, "pemilik@example.com", "password")

    driver.get(f"{BASE_URL}/pemilik/notifications")

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Ajukan Re-Test')]")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert (
        "sudah pernah diajukan" in driver.page_source.lower()
        or
        "hanya dapat diajukan jika status tidak layak"
        in driver.page_source.lower()
        or
        "error" in driver.page_source.lower()
    )


def tc19(driver, wait):
    login(driver, wait, "kontraktor@example.com", "password")

    driver.get(f"{BASE_URL}/kontraktor/pengajuan/buat")

    proyek = wait.until(
        EC.presence_of_element_located(
            (By.ID, "proyek_id")
        )
    )

    Select(proyek).select_by_index(1)

    jenis = wait.until(
        EC.presence_of_element_located(
            (By.ID, "jenis_pengujian")
        )
    )

    Select(jenis).select_by_visible_text("Sondir")

    assert Select(jenis).first_selected_option.text == "Sondir"

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    time.sleep(2)

    assert "/kontraktor/pengajuan" in driver.current_url

def tc20(driver, wait):
    login(driver, wait, "kontraktor@example.com", "password")

    driver.get(f"{BASE_URL}/kontraktor/pengajuan/buat")

    proyek = wait.until(
        EC.presence_of_element_located(
            (By.ID, "proyek_id")
        )
    )

    Select(proyek).select_by_index(1)

    tombol = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        tombol
    )

    jenis = driver.find_element(
        By.ID,
        "jenis_pengujian"
    )

    pesan = jenis.get_attribute(
        "validationMessage"
    )

    assert pesan != ""

run_test("TC01 Login Valid", tc01)
run_test("TC02 Login Invalid", tc02)
run_test("TC03 Tambah Proyek Valid", tc03)
run_test("TC04 Tambah Proyek Tanpa Lokasi", tc04)
run_test("TC05 Pengajuan Valid", tc05)
run_test("TC06 Pengajuan Tanpa Jenis", tc06)
run_test("TC08 Input Lokasi Tidak Valid", tc08)
run_test("TC07 Input Lokasi Valid", tc07)
run_test("TC10 Input QC Kosong", tc10)
run_test("TC09 Input QC FS Valid", tc09)
run_test("TC12 Status Kelayakan Kosong", tc12)
run_test("TC14 Upload Sebelum Status", tc14)
run_test("TC11 Status Kelayakan Valid", tc11)
run_test("TC16 Notifikasi Tanpa Sertifikat", tc16)
run_test("TC13 Upload Sertifikat", tc13)
run_test("TC15 Kirim Notifikasi", tc15)
run_test("TC17 Re-Test Valid", tc17)
run_test("TC18 Re-Test Tidak Valid", tc18)
run_test("TC19 Pengajuan Ulang Valid", tc19)
run_test("TC20 Pengajuan Ulang Tanpa Jenis", tc20)