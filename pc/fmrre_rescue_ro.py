"""Romanian for FMRRE PC rescue. Keys are the exact English messages; "{}" stands for a part that changes
(it is translated too when it is a known message), "{w}" for one word. Used by fmrre_rescue.T()."""

RO = {
    "the phone in Download mode didn't answer": "telefonul din modul Download nu a răspuns",
    "this is not a Samsung in Download mode (answer {})": "acesta nu e un Samsung în modul Download (răspuns {})",
    "(dry run: nothing written)": "(simulare: nu s-a scris nimic)",
    "(this recovery has no sha256sum / md5sum: the copy can't be checked before writing)":
        "(acest recovery nu are sha256sum / md5sum: copia nu poate fi verificată înainte de scriere)",
    "still wrong ({}) - putting the previous recovery back": "tot greșit ({}) - pun la loc recovery-ul de dinainte",
    "the check after writing failed ({}) - writing once more": "verificarea de după scriere a eșuat ({}) - mai scriu o dată",
    "written and checked: {}": "scris și verificat: {}",
    "4. Writing it from the recovery that runs now (what its own Install Image does)":
        "4. Îl scriu din recovery-ul care rulează acum (ce face și Install Image al lui)",
    "Copying the image to the phone failed: {}": "Copierea imaginii pe telefon a eșuat: {}",
    "Done: the phone restarts into FMRRE. The previous recovery is kept in {}":
        "Gata: telefonul repornește în FMRRE. Recovery-ul de dinainte e păstrat în {}",
    "FMRRE ({} MB) doesn't fit the recovery partition ({} MB)": "FMRRE ({} MB) nu încape în partiția recovery ({} MB)",
    "The copy on the phone is damaged (checksum differs) - nothing was written. Try another USB cable or port.":
        "Copia de pe telefon e deteriorată (suma de control diferă) - nu s-a scris nimic. Încearcă alt cablu sau alt port USB.",
    "The previous recovery is kept in {} (to go back: python pc\\odin.py flash <its .tar.md5>)":
        "Recovery-ul de dinainte e păstrat în {} (ca să revii: python pc\\odin.py flash <fișierul lui .tar.md5>)",
    "Write FMRRE to the RECOVERY partition and restart into it?": "Scriu FMRRE în partiția RECOVERY și repornesc în el?",
    "Writing FMRRE failed ({}). The previous recovery was {}. Nothing else on the phone was touched.":
        "Scrierea FMRRE a eșuat ({}). Recovery-ul de dinainte a fost {}. Nimic altceva de pe telefon nu a fost atins.",
    "put back": "pus la loc",
    "{}\nRestart Download mode (hold Volume Down + Power about 7 s until the screen goes off, then at once Volume Down + "
    "Bixby + Power, then Volume Up) and flash the image that was made:\n   python pc\\odin.py flash \"{}\"":
        "{}\nRepornește modul Download (ține Volum jos + Pornire vreo 7 s până se stinge ecranul, apoi imediat Volum jos + "
        "Bixby + Pornire, apoi Volum sus) și scrie imaginea făcută:\n   python pc\\odin.py flash \"{}\"",
    "waiting for Download mode...": "aștept modul Download...",
    "No phone in Download mode showed up. Samsung's USB driver installed? Odin closed? Then start Download mode by hand and "
    "run this again with the phone in Download mode and --base the image it made: {}":
        "Niciun telefon nu a apărut în modul Download. E instalat driverul USB Samsung? E închis Odin? Apoi pornește modul "
        "Download de mână și rulează din nou, cu telefonul în modul Download și --base imaginea făcută: {}",
    "(dry run: nothing flashed)": "(simulare: nu s-a scris nimic)",
    "Phone off: hold Volume Down + Bixby + Power (since 2019: Volume Up + Down with the cable), then Volume Up.":
        "Cu telefonul oprit: ține Volum jos + Bixby + Pornire (de la 2019: Volum sus + jos cu cablul), apoi Volum sus.",
    "Couldn't read the phone's recovery partition over adb (needs a custom recovery - TWRP or FMRRE - running on the phone). "
    "Or give the stock firmware: install-samsung --base AP_....tar.md5":
        "Partiția recovery nu a putut fi citită prin adb (trebuie să ruleze un recovery modificat - TWRP sau FMRRE). "
        "Sau dă firmware-ul original: install-samsung --base AP_....tar.md5",
    "Flashing failed: {}\nThe phone still has its previous recovery unless the screen says otherwise. Odin with {} does the same job.":
        "Scrierea a eșuat: {}\nTelefonul are încă recovery-ul de dinainte, dacă ecranul nu spune altceva. Odin cu {} face același lucru.",
    "Heimdall failed - see above": "Heimdall a eșuat - vezi mai sus",
    "No FMRRE binary at {} - compile it (python pc/fmrre_build.py) or use the installer kit":
        "Nu există programul FMRRE la {} - compilează-l (python pc/fmrre_build.py) sau folosește kitul de instalare",
    "The image couldn't be made (see above)": "Imaginea nu a putut fi făcută (vezi mai sus)",
    "The phone is already in Download mode, so its recovery can't be read. Start it in recovery (TWRP), or give the stock "
    "firmware: install-samsung --base AP_....tar.md5":
        "Telefonul e deja în modul Download, deci recovery-ul lui nu poate fi citit. Pornește-l în recovery (TWRP) sau dă "
        "firmware-ul original: install-samsung --base AP_....tar.md5",
    "Samsung Download mode": "modul Download Samsung",
    "Build + install FMRRE": "Compilează + instalează FMRRE",
    "Restart the phone in Download mode and flash FMRRE to RECOVERY?": "Repornești telefonul în modul Download și instalezi FMRRE în RECOVERY?",
    "Is the phone showing 'Downloading...' (and OEM LOCK: OFF)?": "Telefonul arată 'Downloading...' (și OEM LOCK: OFF)?",
    "1. Compiling FMRRE ({}) from {}": "1. Compilez FMRRE ({}) din {}",
    "1. FMRRE: {}": "1. Programul FMRRE: {}",
    "2. Reading the phone's current recovery": "2. Citesc recovery-ul actual al telefonului",
    "2. Base: {}": "2. Baza: {}",
    "3. Making the FMRRE image": "3. Fac imaginea FMRRE",
    "4. Download mode": "4. Modul Download",
    "5. Flashing": "5. Scriu pe telefon",
    # ---- modes, status
    "not found": "negăsit",
    "Android is running (adb)": "Android pornit (adb)",
    "recovery, waiting for 'adb sideload'": "recovery, așteaptă 'adb sideload'",
    "Android rescue mode (adb)": "modul de salvare Android (adb)",
    "connected - but USB debugging isn't allowed for this computer yet":
        "conectat - dar depanarea USB nu este încă permisă pentru acest calculator",
    "connected - but adb sees it as offline": "conectat - dar adb îl vede offline",
    "fastbootd (userspace fastboot)": "fastbootd (fastboot din Android)",
    "Samsung Download mode (Heimdall)": "modul Download Samsung (Heimdall)",
    "Phone": "Telefon", "Mode": "Mod", "Serial": "Serie", "Slot": "Slot", "Note": "Notă", "serial": "serie", "slot": "slot",
    "Unknown phone": "Telefon necunoscut",
    "not FMRRE (stock or another recovery)": "nu este FMRRE (original sau alt recovery)",
    "UNLOCKED": "DEBLOCAT", "LOCKED": "BLOCAT", "CHECK THE SCREEN": "VERIFICĂ ECRANUL", "UNKNOWN": "NECUNOSCUT",
    "unbootable": "nu pornește", "booted fine": "a pornit bine", "never booted fully": "nu a pornit niciodată complet",
    "{w} tries left": "{} încercări rămase", "{w} try left": "{} încercare rămasă",
    "this bootloader doesn't report it": "acest bootloader nu raportează asta",
    "Download mode doesn't tell the computer - it is on the phone's screen":
        "modul Download nu îi spune calculatorului - e pe ecranul telefonului",
    "the phone reports no lock state": "telefonul nu raportează starea de blocare",
    "{w} phones in fastboot - using {w} (choose one with --serial)": "{} telefoane în fastboot - se folosește {} (alege unul cu --serial)",
    "{w} phones on adb - using {w} (choose one with --serial)": "{} telefoane pe adb - se folosește {} (alege unul cu --serial)",
    "Samsung Knox warranty bit: tripped (0x1)": "Bitul de garanție Knox Samsung: declanșat (0x1)",

    # ---- bootloader lock
    "Repairs from this computer are possible.": "Reparațiile de pe acest calculator sunt posibile.",
    "OEM unlocking is already allowed in Developer options. {}": "Deblocarea OEM este deja permisă în Opțiuni dezvoltator. {}",
    "OEM unlocking is OFF in Developer options. {}": "Deblocarea OEM este OPRITĂ în Opțiuni dezvoltator. {}",
    "Can't ask the phone in this mode.": "Telefonul nu poate fi întrebat în acest mod.",
    "The phone doesn't report it ({}). If you know it is unlocked, pass --unlocked.":
        "Telefonul nu raportează asta ({}). Dacă știi că e deblocat, folosește --unlocked.",
    "Samsung Download mode doesn't tell the computer. On the phone's screen: 'OEM LOCK: OFF (U)' (or just OFF) means unlocked, "
    "'ON (L)' means locked. 'KG STATE: Prenormal' (or 'RMM STATE: Prenormal') refuses custom images until the phone has been "
    "online for a while. Checked? Tick the box (or pass --unlocked).":
        "Modul Download Samsung nu îi spune calculatorului. Pe ecranul telefonului: 'OEM LOCK: OFF (U)' (sau doar OFF) înseamnă "
        "deblocat, 'ON (L)' înseamnă blocat. 'KG STATE: Prenormal' (sau 'RMM STATE: Prenormal') refuză imaginile modificate până "
        "când telefonul a stat o vreme online. Ai verificat? Bifează căsuța (sau folosește --unlocked).",
    # unlock help, per maker
    "Settings > About phone: tap Build number 7 times. Developer options: turn on OEM unlocking. Then 'adb reboot bootloader' and "
    "'fastboot flashing unlock' (confirm with the volume keys).":
        "Setări > Despre telefon: atinge de 7 ori Numărul versiunii. Opțiuni dezvoltator: activează Deblocarea OEM. Apoi "
        "'adb reboot bootloader' și 'fastboot flashing unlock' (confirmă cu tastele de volum).",
    "Developer options: turn on OEM unlocking (if it is missing, this model or region can't be unlocked - e.g. US models). Power "
    "off, hold Volume Up + Volume Down and plug in the cable, then long-press Volume Up to unlock. This trips the Knox warranty "
    "bit for good.":
        "Opțiuni dezvoltator: activează Deblocarea OEM (dacă lipsește, modelul sau regiunea nu se poate debloca - de ex. modelele "
        "din SUA). Oprește telefonul, ține Volum Sus + Volum Jos și conectează cablul, apoi apasă lung Volum Sus pentru deblocare. "
        "Bitul de garanție Knox se declanșează definitiv.",
    "Developer options: turn on OEM unlocking and add your Mi account under Mi Unlock status, then use Xiaomi's official Mi "
    "Unlock tool on Windows (there is a waiting period; HyperOS phones need approval in the Xiaomi Community app first).":
        "Opțiuni dezvoltator: activează Deblocarea OEM și adaugă contul Mi la Mi Unlock status, apoi folosește unealta oficială "
        "Mi Unlock pe Windows (există o perioadă de așteptare; telefoanele cu HyperOS au nevoie întâi de aprobare în aplicația "
        "Xiaomi Community).",
    "Developer options: turn on OEM unlocking, then 'fastboot flashing unlock' (older models: 'fastboot oem unlock').":
        "Opțiuni dezvoltator: activează Deblocarea OEM, apoi 'fastboot flashing unlock' (modelele mai vechi: 'fastboot oem unlock').",
    "Developer options: turn on OEM unlocking, then 'fastboot flashing unlock'.":
        "Opțiuni dezvoltator: activează Deblocarea OEM, apoi 'fastboot flashing unlock'.",
    "Get an unlock code from Motorola's bootloader unlock website with the output of 'fastboot oem get_unlock_data', then "
    "'fastboot oem unlock <code>'.":
        "Cere un cod de deblocare pe site-ul Motorola de deblocare a bootloader-ului, cu rezultatul comenzii 'fastboot oem "
        "get_unlock_data', apoi 'fastboot oem unlock <cod>'.",
    "Get an unlock code from Sony's developer website (it needs the IMEI), then 'fastboot oem unlock 0x<code>'.":
        "Cere un cod de deblocare pe site-ul Sony pentru dezvoltatori (are nevoie de IMEI), apoi 'fastboot oem unlock 0x<cod>'.",
    "Huawei stopped giving out unlock codes in 2018: most Huawei phones can't be unlocked.":
        "Huawei nu mai dă coduri de deblocare din 2018: majoritatea telefoanelor Huawei nu pot fi deblocate.",
    "Honor doesn't give out unlock codes: most Honor phones can't be unlocked.":
        "Honor nu dă coduri de deblocare: majoritatea telefoanelor Honor nu pot fi deblocate.",
    "Only with the official Deep Testing app, on some models and regions.":
        "Doar cu aplicația oficială Deep Testing, pe unele modele și în unele regiuni.",
    "Developer options: turn on OEM unlocking, then 'fastboot flashing unlock' (some makers: 'fastboot oem unlock'). Check the "
    "maker's website - some need an unlock code.":
        "Opțiuni dezvoltator: activează Deblocarea OEM, apoi 'fastboot flashing unlock' (la unii producători: 'fastboot oem "
        "unlock'). Verifică site-ul producătorului - unii cer un cod de deblocare.",
    # official restore tools
    "Google's Pixel Update and Software Repair tool (pixelrepair.withgoogle.com) reinstalls the official software on a locked "
    "Pixel; the stock recovery's 'Apply update from ADB' with a full OTA from developers.google.com works too.":
        "Unealta Google Pixel Update and Software Repair (pixelrepair.withgoogle.com) reinstalează software-ul oficial pe un "
        "Pixel blocat; merge și 'Apply update from ADB' din recovery-ul original, cu un OTA complet de pe developers.google.com.",
    "Smart Switch on a computer (Emergency Software Recovery), or Odin with the official firmware (BL, AP, CP, CSC) - official "
    "firmware flashes on a locked phone.":
        "Smart Switch pe calculator (Emergency Software Recovery) sau Odin cu firmware-ul oficial (BL, AP, CP, CSC) - firmware-ul "
        "oficial se instalează și pe un telefon blocat.",
    "A Xiaomi service center, or Mi Flash with an unlocked bootloader; the stock recovery can sideload the official package.":
        "Un service Xiaomi sau Mi Flash cu bootloader deblocat; recovery-ul original poate instala pachetul oficial prin sideload.",
    "Motorola's Software Fix (Rescue and Smart Assistant) on a computer.":
        "Software Fix de la Motorola (Rescue and Smart Assistant) pe calculator.",
    "The maker's official repair tool, or the stock recovery: 'Apply update from ADB' and then 'adb sideload <official full "
    "OTA>.zip' reinstalls the system on a locked phone, keeping data where possible.":
        "Unealta oficială de reparare a producătorului, sau recovery-ul original: 'Apply update from ADB' și apoi 'adb sideload "
        "<OTA oficial complet>.zip' reinstalează sistemul pe un telefon blocat, păstrând datele când se poate.",

    # ---- connecting
    "No phone found. {}": "Niciun telefon găsit. {}",
    "Plug it in with a USB cable that carries data, then put it in one of these modes:\n"
    "  - bootloader / fastboot (most phones): power off, then hold Volume Down + Power\n"
    "  - Samsung Download mode: power off, hold Volume Up + Volume Down and plug the cable in, then press Volume Up\n"
    "  - Android or a recovery with USB debugging on (adb)\n"
    "A bootlooping phone: hold the key combination while it restarts.\n"
    "Windows needs the phone's USB driver (Google USB driver for fastboot / adb, Samsung USB driver for Download mode).":
        "Conectează-l cu un cablu USB de date, apoi pune-l într-unul din aceste moduri:\n"
        "  - bootloader / fastboot (majoritatea telefoanelor): oprește-l, apoi ține Volum Jos + Pornire\n"
        "  - modul Download Samsung: oprește-l, ține Volum Sus + Volum Jos și conectează cablul, apoi apasă Volum Sus\n"
        "  - Android sau un recovery cu depanarea USB activă (adb)\n"
        "Un telefon în bootloop: ține combinația de taste în timp ce repornește.\n"
        "Pe Windows e nevoie de driverul USB al telefonului (Google USB driver pentru fastboot / adb, driverul USB Samsung pentru "
        "modul Download).",
    "{}\nMissing on this computer: {} - {}": "{}\nLipsește de pe acest calculator: {} - {}",
    "install Android platform-tools: https://developer.android.com/tools/releases/platform-tools (unzipping it next to this "
    "script works too)":
        "instalează Android platform-tools: https://developer.android.com/tools/releases/platform-tools (merge și dezarhivat "
        "lângă acest script)",
    "install Heimdall (Linux: sudo apt install heimdall-flash, macOS: brew install heimdall), or use Odin on Windows":
        "instalează Heimdall (Linux: sudo apt install heimdall-flash, macOS: brew install heimdall) sau folosește Odin pe Windows",
    "{w} is not installed - {}": "{} nu este instalat - {}",

    # ---- OEM-unlock diagnosis (check-unlock)
    "can the bootloader be unlocked, and if not now, why (your own phone)":
        "dacă bootloader-ul se poate debloca, iar dacă nu acum, de ce (telefonul tău)",
    "Can I unlock?": "Pot debloca?",
    "Connect the phone to read the unlock state": "Conectează telefonul ca să se citească starea de deblocare",
    "Plug it in with Android running (USB debugging on) or in the bootloader, so the tool can read the OEM-unlock state. In "
    "Samsung Download mode the state is only on the phone's screen.":
        "Conectează-l cu Android pornit (depanare USB activată) sau în bootloader, ca unealta să poată citi starea de deblocare "
        "OEM. În modul Download Samsung starea e doar pe ecranul telefonului.",
    "The bootloader is unlocked": "Bootloader-ul este deblocat",
    "The bootloader is already unlocked - FMRRE and other images can be flashed.":
        "Bootloader-ul este deja deblocat - FMRRE și alte imagini pot fi instalate.",
    "Samsung Knox is already tripped, as unlocking does.":
        "Knox Samsung este deja declanșat, așa cum face deblocarea.",
    "This model's bootloader can't be unlocked": "Bootloader-ul acestui model nu se poate debloca",
    "The model number {} is a {} unit (suffix {}), with the bootloader locked for good.":
        "Numărul de model {} este o unitate {} (sufix {}), cu bootloader-ul blocat definitiv.",
    "The OEM-unlock toggle never appears, and there is no legitimate way around it - this tool won't bypass it.":
        "Comutatorul de deblocare OEM nu apare niciodată și nu există o cale legitimă de a-l ocoli - unealta asta nu îl ocolește.",
    "You can still reinstall the official firmware (Smart Switch Emergency Recovery, or Odin with BL/AP/CP/CSC), and the stock "
    "recovery can 'Apply update from ADB' with an official OTA.":
        "Poți reinstala firmware-ul oficial (Smart Switch Emergency Recovery sau Odin cu BL/AP/CP/CSC), iar recovery-ul original "
        "poate 'Apply update from ADB' cu un OTA oficial.",
    "OEM unlocking is allowed - you can unlock now": "Deblocarea OEM este permisă - poți debloca acum",
    "'fastboot flashing unlock' (some makers: 'fastboot oem unlock') unlocks it. It ERASES the phone.":
        "'fastboot flashing unlock' (la unii producători: 'fastboot oem unlock') îl deblochează. ȘTERGE telefonul.",
    "OEM unlocking is turned OFF": "Deblocarea OEM este OPRITĂ",
    "The bootloader reports unlocking is not allowed. Boot Android, turn ON 'OEM unlocking' in Developer options, then try again.":
        "Bootloader-ul raportează că deblocarea nu e permisă. Pornește Android, activează 'Deblocare OEM' în Opțiuni dezvoltator, "
        "apoi încearcă din nou.",
    "This bootloader doesn't report the unlock state": "Acest bootloader nu raportează starea de deblocare",
    "Boot Android and check Developer options > OEM unlocking.":
        "Pornește Android și verifică Opțiuni dezvoltator > Deblocare OEM.",
    "Samsung Download mode: check the screen": "Modul Download Samsung: verifică ecranul",
    "Download mode shows the state on the phone's screen, not to the computer. Read these lines:":
        "Modul Download arată starea pe ecranul telefonului, nu calculatorului. Citește aceste linii:",
    "OEM LOCK: OFF (U) -> unlockable or unlocked; ON (L) -> locked.":
        "  OEM LOCK: OFF (U) -> deblocabil sau deblocat; ON (L) -> blocat.",
    "KG STATE / RMM STATE: Checking or Prenormal -> Knox Guard / RMM hasn't released it yet (be online and signed in, wait the "
    "period); Normal or Removed -> clear; a KG lock -> a carrier or finance lock is holding it.":
        "  KG STATE / RMM STATE: Checking sau Prenormal -> Knox Guard / RMM nu a eliberat încă (fii online și autentificat, "
        "așteaptă perioada); Normal sau Removed -> liber; o blocare KG -> o blocare de operator sau de finanțare îl ține.",
    "Carrier: a carrier name here means a carrier or MDM lock may apply.":
        "  Carrier: un nume de operator aici înseamnă că poate exista o blocare de operator sau MDM.",
    "Model {} is the {} version, unlockable once the toggle is released.":
        "Modelul {} este versiunea {}, deblocabil odată ce comutatorul este eliberat.",
    "Model {} is a {} unit - permanently locked, no custom flashing.":
        "Modelul {} este o unitate {} - blocat permanent, fără instalări personalizate.",
    "OEM unlocking is allowed - you can unlock": "Deblocarea OEM este permisă - poți debloca",
    "Developer options > OEM unlocking is already ON.": "Opțiuni dezvoltator > Deblocare OEM este deja PORNITĂ.",
    "Samsung: the OEM-unlock toggle is hidden by VaultKeeper":
        "Samsung: comutatorul de deblocare OEM este ascuns de VaultKeeper",
    "On Samsung the 'OEM unlocking' switch only appears once VaultKeeper is satisfied the phone is yours:":
        "La Samsung comutatorul 'Deblocare OEM' apare doar după ce VaultKeeper se convinge că telefonul e al tău:",
    "1. Sign into a Google account AND a Samsung account, with a screen lock set.":
        "  1. Autentifică-te cu un cont Google ȘI un cont Samsung, cu blocare de ecran setată.",
    "2. Connect to Wi-Fi or mobile data and stay online a while - it checks a Samsung server.":
        "  2. Conectează-te la Wi-Fi sau date mobile și stai online o vreme - verifică un server Samsung.",
    "3. Wait the ~7-day (168 h) period since setup or the last factory reset, then re-open Developer options.":
        "  3. Așteaptă perioada de ~7 zile (168 h) de la configurare sau ultima resetare din fabrică, apoi redeschide Opțiuni dezvoltator.",
    "Jumping the clock forward is patched and defeats the anti-theft wait, so don't rely on it.":
        "Mutarea ceasului înainte este reparată și ocolește așteptarea anti-furt, deci nu te baza pe ea.",
    "Your model {} is the {} version, which is unlockable - so the toggle is only hidden, not gone.":
        "Modelul tău {} este versiunea {}, care este deblocabilă - deci comutatorul e doar ascuns, nu dispărut.",
    "Check your exact model number: if it ends in U, U1, W or N (US / Canada / Korea) it can't be unlocked at all.":
        "Verifică numărul exact de model: dacă se termină în U, U1, W sau N (SUA / Canada / Coreea) nu se poate debloca deloc.",
    "Once the switch is on: power off, hold Volume Up + Volume Down, plug in the cable, then long-press Volume Up to unlock (this "
    "ERASES the phone and trips Knox for good).":
        "Odată ce comutatorul e pornit: oprește telefonul, ține Volum Sus + Volum Jos, conectează cablul, apoi apasă lung Volum Sus "
        "pentru deblocare (asta ȘTERGE telefonul și declanșează Knox definitiv).",
    "OEM unlocking is OFF in Developer options": "Deblocarea OEM este OPRITĂ în Opțiuni dezvoltator",
    "Settings > Developer options > turn ON 'OEM unlocking' (enable Developer options first: tap Build number 7x).":
        "Setări > Opțiuni dezvoltator > activează 'Deblocare OEM' (întâi activează Opțiuni dezvoltator: apasă Build number de 7 ori).",
    "Turn on OEM unlocking to unlock the bootloader": "Activează Deblocarea OEM ca să deblochezi bootloader-ul",
    "Settings > About phone > tap Build number 7x, then Developer options > OEM unlocking.":
        "Setări > Despre telefon > apasă Build number de 7 ori, apoi Opțiuni dezvoltator > Deblocare OEM.",
    # region names (translated inside the model lines above)
    "US carrier": "operator SUA", "US unlocked": "deblocat SUA", "Canada": "Canada", "South Korea": "Coreea de Sud",
    "international / Europe": "internațional / Europa", "China": "China", "global": "global",
    "Latin America / Asia": "America Latină / Asia", "Japan carrier": "operator Japonia",

    # ---- findings
    "No phone found": "Niciun telefon găsit",
    "USB debugging isn't allowed for this computer": "Depanarea USB nu este permisă pentru acest calculator",
    "Unlock the phone's screen and tap Allow on 'Allow USB debugging?' (tick 'Always allow'). No prompt? Developer options > "
    "Revoke USB debugging authorizations, then plug in again.":
        "Deblochează ecranul telefonului și atinge Permite la 'Permiți depanarea USB?' (bifează 'Permite întotdeauna'). Nu apare? "
        "Opțiuni dezvoltator > Revocă autorizările pentru depanarea USB, apoi conectează-l din nou.",
    "adb sees the phone as offline": "adb vede telefonul offline",
    "Unplug and plug in again (another cable or port helps), or restart adb: 'adb kill-server'.":
        "Deconectează-l și conectează-l din nou (ajută alt cablu sau alt port) sau repornește adb: 'adb kill-server'.",
    "The bootloader is locked": "Bootloader-ul este blocat",
    "Slot {w} {}; slot {w} booted fine before": "Slotul {} {}; slotul {} a pornit bine înainte",
    "is marked unbootable": "este marcat că nu pornește",
    "has no boot attempts left": "nu mai are încercări de pornire",
    "never finished booting": "nu a terminat niciodată pornirea",
    "Switching to slot {w} goes back to the system that worked - often the one before an update.":
        "Trecerea pe slotul {} întoarce sistemul care mergea - de obicei cel de dinaintea unei actualizări.",
    "Both slots are marked unbootable": "Ambele sloturi sunt marcate că nu pornesc",
    "Start FMRRE from this computer to look closer, or reinstall the firmware.":
        "Pornește FMRRE de pe acest calculator ca să vezi mai bine, sau reinstalează firmware-ul.",
    "A system update is still being merged": "O actualizare de sistem încă se aplică (merge)",
    "Don't flash or wipe anything until Android finishes it. If it can't start to finish it, the maker's official firmware tool "
    "is the safe way.":
        "Nu instala și nu șterge nimic până nu termină Android. Dacă nu poate porni ca s-o termine, unealta oficială de firmware "
        "a producătorului este calea sigură.",
    "A system update is installed but not finished": "O actualizare de sistem este instalată, dar neterminată",
    "If the bootloop began with this update, cancelling it (and starting the other slot) goes back to the previous version. "
    "fastbootd also refuses to flash system partitions until it is cancelled.":
        "Dacă bootloop-ul a început cu această actualizare, anularea ei (și pornirea celuilalt slot) revine la versiunea "
        "anterioară. fastbootd refuză să instaleze partițiile de sistem până nu este anulată.",
    "The battery is low": "Bateria este descărcată",
    "Charge it for half an hour before flashing anything.": "Încarcă-l o jumătate de oră înainte să instalezi ceva.",
    "FMRRE can be started from this computer": "FMRRE poate fi pornit de pe acest calculator",
    "'fastboot boot' runs it from RAM - nothing is written - and its Auto repair checks the logs, boot images, vbmeta, both "
    "slots and /data from the inside.":
        "'fastboot boot' îl rulează din RAM - nu se scrie nimic - iar Repararea automată verifică din interior jurnalele, "
        "imaginile de boot, vbmeta, ambele sloturi și /data.",
    "This image can't be started with fastboot boot": "Această imagine nu poate fi pornită cu fastboot boot",
    "{} isn't a boot/recovery image (vendor_boot images can only be flashed).":
        "{} nu este o imagine boot/recovery (imaginile vendor_boot pot fi doar instalate).",
    "For the most thorough check: an FMRRE image for this phone": "Pentru cea mai temeinică verificare: o imagine FMRRE pentru acest telefon",
    "With --recovery fmrre-recovery.img (built from this phone's own recovery or boot image) it is started from RAM and Auto "
    "repair looks at the phone from the inside. Without one: the recovery installed on the phone is tried.":
        "Cu --recovery fmrre-recovery.img (făcută din imaginea recovery sau boot a acestui telefon) pornește din RAM și "
        "Repararea automată verifică telefonul din interior. Fără ea: se încearcă recovery-ul instalat pe telefon.",
    "Samsung Download mode": "Modul Download Samsung",
    "Install FMRRE to recovery (vbmeta disabled where the phone has one) and let its Auto repair fix the phone, or flash "
    "the stock boot / vbmeta / recovery from your firmware's AP file to undo a bad change.":
        "Instalează FMRRE în recovery (cu vbmeta oprit unde telefonul are unul) și lasă Repararea automată să repare telefonul, sau "
        "instalează boot / vbmeta / recovery originale din fișierul AP al firmware-ului ca să anulezi o modificare greșită.",
    "Android starts": "Android pornește",
    "When it misbehaves: the tool can reboot to recovery and run FMRRE's Auto repair (when FMRRE is the installed recovery).":
        "Când nu merge bine: unealta poate reporni în recovery și rula Repararea automată din FMRRE (când FMRRE este "
        "recovery-ul instalat).",
    "Problems: {}": "Probleme: {}", "Planned fixes: {}": "Reparații planificate: {}", "Nothing to repair.": "Nimic de reparat.",
    "FMRRE Auto repair": "Reparare automată FMRRE",
    "A recovery other than FMRRE is running": "Rulează un alt recovery decât FMRRE",
    "A stock recovery can reinstall the official system without unlocking: 'Apply update from ADB', then 'adb sideload "
    "<official OTA>.zip'. To use FMRRE: reboot to the bootloader and start it from here.":
        "Un recovery original poate reinstala sistemul oficial fără deblocare: 'Apply update from ADB', apoi 'adb sideload "
        "<OTA oficial>.zip'. Pentru FMRRE: repornește în bootloader și pornește-l de aici.",
    "Waiting for adb sideload": "Se așteaptă adb sideload",
    "'adb sideload <rom-or-ota>.zip' installs it; cancel sideload on the phone to get back.":
        "'adb sideload <rom-sau-ota>.zip' îl instalează; anulează sideload pe telefon ca să revii.",

    # ---- repairs: questions, refusals, progress
    "{} yes (--yes)": "{} da (--yes)",
    "waiting for the phone ({w})...": "se așteaptă telefonul ({})...",
    "Not {}: the bootloader is LOCKED.\n{}": "Nu se face {}: bootloader-ul este BLOCAT.\n{}",
    "Not {}: the phone doesn't say whether its bootloader is unlocked.\n{}":
        "Nu se face {}: telefonul nu spune dacă bootloader-ul este deblocat.\n{}",
    "switching slots": "schimbarea slotului", "cancelling the update": "anularea actualizării", "changing vbmeta": "modificarea vbmeta",
    "flashing": "instalarea", "wiping": "ștergerea", "starting FMRRE": "pornirea FMRRE", "installing FMRRE": "instalarea FMRRE",
    "repairing": "repararea",
    "This needs the phone in {} mode - it is in: {}.": "Pentru asta telefonul trebuie să fie în modul {} - acum este în: {}.",
    "or": "sau",
    "A system update is still being merged: flashing or wiping now could leave the phone unable to start.":
        "O actualizare de sistem încă se aplică: o instalare sau o ștergere acum ar putea lăsa telefonul fără să mai pornească.",
    "Can't get to the bootloader from {} - power off, then hold Volume Down + Power.":
        "Nu se poate ajunge în bootloader din {} - oprește telefonul, apoi ține Volum Jos + Pornire.",
    "The phone didn't come back in the bootloader. Hold Volume Down + Power, then try again.":
        "Telefonul nu a revenit în bootloader. Ține Volum Jos + Pornire, apoi încearcă din nou.",
    "This phone has no A/B slots.": "Acest telefon nu are sloturi A/B.",
    "Make slot {w} active (the other system, can be switched back)?": "Activezi slotul {} (celălalt sistem, se poate schimba înapoi)?",
    "Cancel the pending system update?": "Anulezi actualizarea de sistem în așteptare?",
    "Flash vbmeta with verification disabled ({})?": "Instalezi vbmeta cu verificarea oprită ({})?",
    "both slots": "ambele sloturi",
    "No such file: {}": "Fișierul nu există: {}",
    "Flash {} to {w} with Heimdall?": "Instalezi {} în {} cu Heimdall?",
    "Flash {} to {w}?": "Instalezi {} în {}?",
    "Factory reset: ERASES apps, settings, photos and every file on the phone's internal storage.":
        "Resetare din fabrică: ȘTERGE aplicațiile, setările, fotografiile și toate fișierele din memoria internă a telefonului.",
    "Type {w} to continue:": "Tastează {} ca să continui:",
    "Not wiped (ERASE wasn't typed).": "Nu s-a șters (nu s-a tastat ERASE).",
    "fastboot can't reboot to {w}": "fastboot nu poate reporni în {}",
    "Download mode: hold Volume Down + Power for 7 seconds to restart (add Volume Up right after the screen goes black for "
    "recovery).":
        "Modul Download: ține Volum Jos + Pornire 7 secunde ca să repornească (adaugă Volum Sus imediat ce ecranul se "
        "înnegrește, pentru recovery).",
    "{} can't be started with 'fastboot boot' ({}).": "{} nu poate fi pornit cu 'fastboot boot' ({}).",
    "a vendor_boot image": "o imagine vendor_boot", "not a boot/recovery image": "nu este o imagine boot/recovery",
    "Start FMRRE from this computer (fastboot boot - nothing is written)?":
        "Pornești FMRRE de pe acest calculator (fastboot boot - nu se scrie nimic)?",
    "The bootloader refused to start the image. On some phones 'fastboot boot' is disabled - flash it instead (scripts/install.sh "
    "--permanent).":
        "Bootloader-ul a refuzat să pornească imaginea. Pe unele telefoane 'fastboot boot' este dezactivat - instaleaz-o în "
        "schimb (scripts/install.sh --permanent).",
    "FMRRE didn't show up on adb. If its screen is on the phone, check the cable / USB driver.":
        "FMRRE nu a apărut pe adb. Dacă ecranul lui este pe telefon, verifică cablul / driverul USB.",
    "A recovery started, but it isn't FMRRE.": "A pornit un recovery, dar nu este FMRRE.",
    "FMRRE is running.": "FMRRE rulează.",
    "(dry run: FMRRE would now check the phone and repair it)": "(simulare: acum FMRRE ar verifica telefonul și l-ar repara)",
    "The running recovery isn't FMRRE.": "Recovery-ul care rulează nu este FMRRE.",
    "FMRRE Auto repair - what it found:": "Reparare automată FMRRE - ce a găsit:",
    "Auto repair may Format Data if it finds that it is needed - that ERASES the phone.":
        "Repararea automată poate formata Data dacă găsește că e nevoie - asta ȘTERGE telefonul.",
    "Not allowing Format Data (ERASE wasn't typed).": "Formatarea Data nu este permisă (nu s-a tastat ERASE).",
    "Nothing for Auto repair to fix. Details: 'fmrre_rescue.py logs' saves the phone's logs.":
        "Nimic de reparat pentru Repararea automată. Detalii: 'fmrre_rescue.py logs' salvează jurnalele telefonului.",
    "Run these repairs on the phone and restart it?": "Rulezi aceste reparații pe telefon și îl repornești?",
    "Run these repairs on the phone?": "Rulezi aceste reparații pe telefon?",
    "Samsung needs a recovery.img: build it from your firmware's AP file with python pc/fmrre_mkrecovery.py "
    "AP_....tar.md5 (Windows, Linux, macOS).":
        "Samsung are nevoie de un recovery.img: fă-l din fișierul AP al firmware-ului cu python pc/fmrre_mkrecovery.py "
        "AP_....tar.md5 (Windows, Linux, macOS).",
    "Flash FMRRE to RECOVERY? (No AVB footer: this phone has no vbmeta to disable.)":
        "Instalezi FMRRE în RECOVERY? (Fără semnătură AVB: telefonul nu are vbmeta de oprit.)",
    "Flash FMRRE to RECOVERY and a vbmeta with verification disabled to VBMETA?":
        "Instalezi FMRRE în RECOVERY și un vbmeta cu verificarea oprită în VBMETA?",
    "Heimdall failed - see above. (Odin on Windows: scripts/install.sh --odin-only builds the AP package.)":
        "Heimdall a eșuat - vezi mai sus. (Odin pe Windows: scripts/install.sh --odin-only face pachetul AP.)",
    "Flashed. Now start STRAIGHT into recovery, or stock Android replaces FMRRE on its first boot:\n"
    "   1. hold Volume Down + Power until the screen goes black\n"
    "   2. at once switch to Volume Up + Power (+ Bixby on older models) and hold until FMRRE appears":
        "Instalat. Acum pornește DIRECT în recovery, altfel Android-ul original înlocuiește FMRRE la prima pornire:\n"
        "   1. ține Volum Jos + Pornire până se înnegrește ecranul\n"
        "   2. treci imediat la Volum Sus + Pornire (+ Bixby pe modelele vechi) și ține până apare FMRRE",
    "{} has none of: {}": "{} nu conține niciuna dintre: {}",
    "Flash the stock {} from {}?": "Instalezi {} originale din {}?",
    "No logs to save in this mode ({}).": "Nu sunt jurnale de salvat în acest mod ({}).",
    "Saved: {}": "Salvat: {}",
    "The phone is waiting in {} - cancel it on the phone first.": "Telefonul așteaptă în {} - anulează întâi pe telefon.",
    "Restart to recovery and run FMRRE's Auto repair there?": "Repornești în recovery și rulezi acolo Repararea automată FMRRE?",
    "adb couldn't restart the phone.": "adb nu a putut reporni telefonul.",
    "This recovery isn't FMRRE. Give an FMRRE image (--recovery fmrre-recovery.img) to start it from this computer, or use "
    "this recovery's 'Apply update from ADB' with the official firmware.":
        "Acest recovery nu este FMRRE. Dă o imagine FMRRE (--recovery fmrre-recovery.img) ca să-l pornești de pe acest "
        "calculator, sau folosește 'Apply update from ADB' din acest recovery cu firmware-ul oficial.",
    "Waiting for FMRRE (start it with the key combination above)...":
        "Se așteaptă FMRRE (pornește-l cu combinația de taste de mai sus)...",
    "In Download mode the tool can:\n"
    "  - install FMRRE and let it repair the phone:   fix --recovery fmrre-recovery.img\n"
    "    (build the image from the stock recovery.img in your firmware: scripts/install.sh --build-from recovery.img)\n"
    "  - flash the stock boot / vbmeta / recovery from your firmware, undoing root or a bad flash:\n"
    "                                                    fix --ap AP_<model>_....tar.md5\n"
    "  The whole firmware (BL, AP, CP, CSC) is best flashed with Odin or Smart Switch.":
        "În modul Download unealta poate:\n"
        "  - instala FMRRE și să-l lase să repare telefonul:   fix --recovery fmrre-recovery.img\n"
        "    (fă imaginea din recovery.img original din firmware: scripts/install.sh --build-from recovery.img)\n"
        "  - instala boot / vbmeta / recovery originale din firmware, anulând root-ul sau o instalare greșită:\n"
        "                                                    fix --ap AP_<model>_....tar.md5\n"
        "  Firmware-ul întreg (BL, AP, CP, CSC) se instalează cel mai bine cu Odin sau Smart Switch.",
    "Slot {w} {}, slot {w} booted fine before: going back to slot {w}.": "Slotul {} {}, slotul {} a pornit bine înainte: se revine la slotul {}.",
    "Done. If it still doesn't start, run fix again: the next step is starting FMRRE to repair from the inside.":
        "Gata. Dacă tot nu pornește, rulează din nou fix: pasul următor este pornirea FMRRE ca să repare din interior.",
    "Try starting the recovery installed on the phone (FMRRE, if it is installed)?":
        "Încerci să pornești recovery-ul instalat pe telefon (FMRRE, dacă este instalat)?",
    "The installed recovery isn't FMRRE. Give an FMRRE image (--recovery fmrre-recovery.img) to start it from this "
    "computer, or use the stock recovery's 'Apply update from ADB' with the official firmware.":
        "Recovery-ul instalat nu este FMRRE. Dă o imagine FMRRE (--recovery fmrre-recovery.img) ca să-l pornești de pe "
        "acest calculator, sau folosește 'Apply update from ADB' din recovery-ul original cu firmware-ul oficial.",
    "The phone's recovery didn't start (or this bootloader can't 'reboot recovery'). Give an FMRRE image: fix --recovery "
    "fmrre-recovery.img":
        "Recovery-ul telefonului nu a pornit (sau acest bootloader nu poate face 'reboot recovery'). Dă o imagine FMRRE: fix "
        "--recovery fmrre-recovery.img",
    "Nothing is clearly broken as far as the bootloader can tell. Give an FMRRE image (--recovery) so it can look inside, or "
    "choose a repair: switch-slot, disable-vbmeta, cancel-update, flash, factory, wipe-data.":
        "Din ce vede bootloader-ul, nimic nu este clar stricat. Dă o imagine FMRRE (--recovery) ca să se uite în interior, "
        "sau alege o reparație: switch-slot, disable-vbmeta, cancel-update, flash, factory, wipe-data.",
    "not a vbmeta image (no AVB0 header)": "nu este o imagine vbmeta (lipsește antetul AVB0)",
    "{} in {} is damaged ({}) - download the firmware again.": "{} din {} este deteriorat ({}) - descarcă din nou firmware-ul.",
    "{} is damaged: its MD5 doesn't match - download the firmware again.": "{} este deteriorat: MD5-ul nu se potrivește - descarcă din nou firmware-ul.",
    "checking the MD5 of {} ({} MB)...": "se verifică MD5-ul pentru {} ({} MB)...",
    "Unexpected error - nothing more was done. Please report it with the details below:":
        "Eroare neașteptată - nu s-a mai făcut nimic. Te rog raporteaz-o, cu detaliile de mai jos:",
    "{} is not a firmware tar: {}": "{} nu este un tar de firmware: {}",
    "{} doesn't look like a {w} image (header {}) - not flashing it": "{} nu pare o imagine {} (antet {}) - nu se instalează",
    "unpacking {} ({} MB)": "se despachetează {} ({} MB)",
    "{} is not a factory image zip: {}": "{} nu este un zip cu imagine de fabrică: {}",
    "{} has no image-*.zip inside: not a factory image (flash an OTA zip with adb sideload instead).":
        "{} nu conține image-*.zip: nu este o imagine de fabrică (un zip OTA se instalează cu adb sideload).",
    "This factory image is for {}, but the phone is {}: not flashing it (the wrong bootloader can make a phone unusable).":
        "Această imagine de fabrică este pentru {}, dar telefonul este {}: nu se instalează (un bootloader greșit poate face "
        "telefonul inutilizabil).",
    "(the image doesn't name its phone - check it is the one for {})": "(imaginea nu își numește telefonul - verifică dacă e cea pentru {})",
    "this phone": "acest telefon",
    "Reinstall and factory reset: ERASES apps, settings, photos and every file on the phone's internal storage.":
        "Reinstalare și resetare din fabrică: ȘTERGE aplicațiile, setările, fotografiile și toate fișierele din memoria internă.",
    "Reinstall the official firmware from {} and ERASE the phone?": "Reinstalezi firmware-ul oficial din {} și ȘTERGI telefonul?",
    "Reinstall the official firmware from {} (apps and files are kept)?": "Reinstalezi firmware-ul oficial din {} (aplicațiile și fișierele rămân)?",
    "Flashing the {w} failed - see above. Don't restart the phone: try again, or use the maker's official tool.":
        "Instalarea {} a eșuat - vezi mai sus. Nu reporni telefonul: încearcă din nou sau folosește unealta oficială a producătorului.",
    "The phone didn't come back in the bootloader after flashing the {w}.": "Telefonul nu a revenit în bootloader după instalarea {}.",
    "unpacking {}": "se despachetează {}",
    "reinstalling the firmware": "reinstalarea firmware-ului",
    "Factory image zip for this phone": "Zip-ul cu imaginea de fabrică pentru acest telefon",
    "Reinstall firmware...": "Reinstalează firmware...",
    "{} is not a zip - an OTA or ROM for sideload is a .zip file.": "{} nu este un zip - un OTA sau un ROM pentru sideload este un fișier .zip.",
    "{} has neither payload.bin nor an update-binary: it isn't an OTA or a flashable zip.":
        "{} nu are nici payload.bin, nici update-binary: nu este un OTA sau un zip instalabil.",
    "This OTA is for {}, but the phone is {} - the recovery would refuse it.": "Acest OTA este pentru {}, dar telefonul este {} - recovery-ul l-ar refuza.",
    "On the phone: choose 'Apply update from ADB' in the recovery that starts now (volume keys to move, power to select).":
        "Pe telefon: alege 'Apply update from ADB' în recovery-ul care pornește acum (tastele de volum ca să te miști, pornire ca să alegi).",
    "Can't start sideload from {}. Start the recovery, then choose 'Apply update from ADB'.":
        "Nu se poate porni sideload din {}. Pornește recovery-ul, apoi alege 'Apply update from ADB'.",
    "The phone isn't waiting for adb sideload. In its recovery choose 'Apply update from ADB' (FMRRE: Install > Sideload), then run this again.":
        "Telefonul nu așteaptă adb sideload. În recovery alege 'Apply update from ADB' (FMRRE: Instalare > Sideload), apoi rulează din nou.",
    "Install {} with adb sideload?": "Instalezi {} cu adb sideload?",
    "Install {} with adb sideload? (On a locked phone only the maker's signed OTA is accepted.)":
        "Instalezi {} cu adb sideload? (Pe un telefon blocat se acceptă doar OTA-ul semnat de producător.)",
    "The phone is waiting for adb sideload: give the OTA or ROM zip - fix --ota <file>.zip (or: sideload <file>.zip).":
        "Telefonul așteaptă adb sideload: dă zip-ul OTA sau ROM - fix --ota <fișier>.zip (sau: sideload <fișier>.zip).",
    "Nothing can be flashed while the bootloader is locked. To unlock (it ERASES the phone): {} Without unlocking: {} This tool can do the sideload: sideload <official full OTA>.zip":
        "Nu se poate instala nimic cât timp bootloader-ul este blocat. Deblocare (ȘTERGE telefonul): {} Fără deblocare: {} "
        "Unealta poate face sideload-ul: sideload <OTA oficial complet>.zip",
    "OTA or ROM zip": "Zip OTA sau ROM", "Sideload OTA...": "Instalează OTA (sideload)...",
    "(if nothing happens: on the phone, in the recovery, choose 'Apply update from ADB')":
        "(dacă nu se întâmplă nimic: pe telefon, în recovery, alege 'Apply update from ADB')",
    "==> done": "==> gata", "==> not done": "==> nu s-a făcut", "cancelled": "anulat",

    # ---- window
    "Looking for a phone...": "Se caută un telefon...", "Plug the phone in": "Conectează telefonul",
    "Bootloader: {}": "Bootloader: {}",
    "I checked on the phone: the bootloader is unlocked (Samsung: OEM LOCK: OFF)":
        "Am verificat pe telefon: bootloader-ul este deblocat (Samsung: OEM LOCK: OFF)",
    "What was found": "Ce s-a găsit", "FMRRE image:": "Imagine FMRRE:", "Browse...": "Alege...",
    "Samsung AP file:": "Fișier AP Samsung:", "Fix it for me": "Repară-l în locul meu", "Start FMRRE": "Pornește FMRRE",
    "Auto repair (FMRRE)": "Reparare automată (FMRRE)", "Other slot": "Celălalt slot", "Disable vbmeta": "Dezactivează vbmeta",
    "Cancel update": "Anulează actualizarea", "Flash image...": "Instalează imagine...", "Wipe data...": "Șterge datele...",
    "Samsung:": "Samsung:", "Install FMRRE": "Instalează FMRRE",
    "Stock boot / vbmeta / recovery from AP": "boot / vbmeta / recovery originale din AP", "Restart to:": "Repornire în:",
    "System": "Sistem", "Save logs...": "Salvează jurnalele...", "Refresh": "Reîmprospătează",
    "FMRRE image for this phone": "Imagine FMRRE pentru acest telefon", "Samsung firmware AP file": "Fișierul AP al firmware-ului Samsung",
    "Flash an image": "Instalează o imagine",
    "Partition (boot, init_boot, vendor_boot, recovery, vbmeta, dtbo...):": "Partiția (boot, init_boot, vendor_boot, recovery, vbmeta, dtbo...):",
    "Image for {}": "Imagine pentru {}", "Save the phone's logs to": "Salvează jurnalele telefonului în",
    "FMRRE PC rescue {} - tools: {}": "FMRRE PC rescue {} - unelte: {}",
}
