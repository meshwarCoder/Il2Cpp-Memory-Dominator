const CONFIG = {
    moduleName: "libil2cpp.so",
    setupMethodOffset: ptr('__FUNC_INIT_STUB__'),
    offsets: {
        autoPlay: '__PTR_CORE_FLAG__',
        currentScale: '__PTR_TIME_SCALE__',
        elapsedTime: '__PTR_SYNC_CLOCK__',
        currentLoop: '__PTR_PHASE_VAR__'
    },
    sysOffsets: {
        sys1: ptr('__PTR_SYS_STATUS_1__'),
        sys2: ptr('__PTR_SYS_STATUS_2__'),
        sys3: ptr('__PTR_SYS_STATUS_3__'),
        sys4: ptr('__PTR_SYS_STATUS_4__'),
        sys5: ptr('__PTR_SYS_STATUS_5__'),
        sys6: ptr('__PTR_SYS_STATUS_6__'),
        sys7: ptr('__PTR_SYS_STATUS_7__'),
        sys8: ptr('__PTR_SYS_STATUS_8__')
    }
};

let engineCorePtr = null;
let isRadarActive = false;

function installUltimateVIP(il2cppBase) {
    try {
        // Root-Level IAP & VIP Subscriptions
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys1), { onLeave: function (retval) { retval.replace(1); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys2), { onLeave: function (retval) { retval.replace(1); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys3), { onLeave: function (retval) { retval.replace(1); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys4), { onLeave: function (retval) { retval.replace(0); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys5), { onLeave: function (retval) { retval.replace(1); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys6), { onLeave: function (retval) { retval.replace(1); } });
        Interceptor.attach(il2cppBase.add(CONFIG.sysOffsets.sys7), { onLeave: function (retval) { retval.replace(0); } });

        // Direct Interstitial Ad Suppressor
        Interceptor.replace(il2cppBase.add(CONFIG.sysOffsets.sys8), new NativeCallback(function () {
            return ptr(0);
        }, 'pointer', ['pointer', 'pointer', 'pointer']));
    } catch (e) { }
}

function enableGodMode() {
    if (engineCorePtr !== null && !engineCorePtr.isNull()) {
        try { engineCorePtr.add(CONFIG.offsets.autoPlay).writeU8(1); } catch (e) { }
    }
}

function startRadar() {
    if (isRadarActive) return;
    isRadarActive = true;
    setInterval(function () {
        if (engineCorePtr !== null && !engineCorePtr.isNull()) {
            try {
                enableGodMode();
                send({
                    type: "pulse",
                    loop: engineCorePtr.add(CONFIG.offsets.currentLoop).readInt(),
                    scale: engineCorePtr.add(CONFIG.offsets.currentScale).readFloat(),
                    time: engineCorePtr.add(CONFIG.offsets.elapsedTime).readFloat()
                });
            } catch (e) { }
        }
    }, 50);
}

function waitForModule() {
    const il2cppModule = Process.findModuleByName(CONFIG.moduleName);
    if (il2cppModule === null) {
        setTimeout(waitForModule, 1000);
        return;
    }

    // Inject Root-Level VIP & Ad Suppression
    installUltimateVIP(il2cppModule.base);

    Interceptor.attach(il2cppModule.base.add(CONFIG.setupMethodOffset), {
        onEnter: function (args) {
            engineCorePtr = args[0];
            enableGodMode();
            if (!args[1].isNull()) {
                let listPtr = args[1].add(0x28).readPointer();
                if (!listPtr.isNull()) {
                    let size = listPtr.add(0x18).readInt();
                    let itemsArrayPtr = listPtr.add(0x10).readPointer();
                    let beatmap = [];
                    for (let i = 0; i < size; i++) {
                        let notePtr = itemsArrayPtr.add(0x20 + (i * 8)).readPointer();
                        if (!notePtr.isNull()) { beatmap.push({ id: i }); }
                    }
                    send({ type: "beatmap", data: beatmap });
                    startRadar();
                }
            }
        }
    });
}
waitForModule();
