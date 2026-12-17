#define LOG_TAG "android.hardware.usb-service.RMX1851"

#include <aidl/android/hardware/usb/BnUsb.h>
#include <aidl/android/hardware/usb/IUsbCallback.h>
#include <android/binder_manager.h>
#include <android/binder_process.h>
#include <log/log.h>
#include <mutex>

namespace aidl::android::hardware::usb {

using ::ndk::ScopedAStatus;

struct Usb : public BnUsb {
    ScopedAStatus enableContaminantPresenceDetection(
            const std::string& in_portName, bool /*in_enable*/, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            std::vector<PortStatus> status;
            buildPortStatus(status);
            mCallback->notifyContaminantEnabledStatus(in_portName, false, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus enableUsbData(
            const std::string& in_portName, bool in_enable, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            mCallback->notifyEnableUsbDataStatus(in_portName, in_enable, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus enableUsbDataWhileDocked(
            const std::string& in_portName, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            mCallback->notifyEnableUsbDataWhileDockedStatus(in_portName, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus queryPortStatus(int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            std::vector<PortStatus> status;
            buildPortStatus(status);
            mCallback->notifyPortStatusChange(status, Status::SUCCESS);
            (void)in_transactionId;
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus setCallback(const std::shared_ptr<IUsbCallback>& in_callback) override {
        std::lock_guard<std::mutex> lock(mLock);
        mCallback = in_callback;
        if (mCallback) {
            std::vector<PortStatus> status;
            buildPortStatus(status);
            mCallback->notifyPortStatusChange(status, Status::SUCCESS);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus switchRole(
            const std::string& in_portName, const PortRole& in_role, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            mCallback->notifyRoleSwitchStatus(in_portName, in_role, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus limitPowerTransfer(
            const std::string& in_portName, bool in_limit, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            mCallback->notifyLimitPowerTransferStatus(in_portName, in_limit, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

    ScopedAStatus resetUsbPort(
            const std::string& in_portName, int64_t in_transactionId) override {
        std::lock_guard<std::mutex> lock(mLock);
        if (mCallback) {
            mCallback->notifyResetUsbPortStatus(in_portName, Status::NOT_SUPPORTED, in_transactionId);
        }
        return ScopedAStatus::ok();
    }

private:
    static void buildPortStatus(std::vector<PortStatus>& status) {
        PortStatus port{};
        port.portName = "port0";
        port.currentPowerRole = PortPowerRole::SINK;
        port.currentDataRole = PortDataRole::DEVICE;
        port.currentMode = PortMode::UFP;
        port.canChangeMode = false;
        port.canChangeDataRole = false;
        port.canChangePowerRole = false;
        port.supportedModes = {PortMode::UFP};
        port.usbDataStatus = {UsbDataStatus::ENABLED};
        port.contaminantProtectionStatus = ContaminantProtectionStatus::NONE;
        port.contaminantDetectionStatus = ContaminantDetectionStatus::NOT_SUPPORTED;
        port.supportsEnableContaminantPresenceDetection = false;
        port.supportsEnableContaminantPresenceProtection = false;
        port.powerTransferLimited = false;
        status.push_back(std::move(port));
    }

    std::shared_ptr<IUsbCallback> mCallback;
    std::mutex mLock;
};

}  // namespace aidl::android::hardware::usb

int main() {
    ABinderProcess_setThreadPoolMaxThreadCount(0);
    std::shared_ptr<aidl::android::hardware::usb::Usb> service =
            ndk::SharedRefBase::make<aidl::android::hardware::usb::Usb>();
    const std::string instance = std::string(aidl::android::hardware::usb::Usb::descriptor) + "/default";
    binder_status_t status = AServiceManager_addService(service->asBinder().get(), instance.c_str());
    if (status != STATUS_OK) {
        ALOGE("Failed to register %s: %d", instance.c_str(), status);
        return 1;
    }
    ABinderProcess_joinThreadPool();
    return 0;
}
