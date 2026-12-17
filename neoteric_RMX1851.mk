#
# Copyright (C) 2021-2024 The LineageOS Project
#               2024 Paranoid Android
#
# SPDX-License-Identifier: Apache-2.0
#

$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from RMX1851 device
$(call inherit-product, $(LOCAL_PATH)/device.mk)

# Inherit Neoteric-OS common
TARGET_BOOT_ANIMATION_RES := 1080
TARGET_USES_BLUR := true
$(call inherit-product, vendor/neoteric/target/product/neoteric-target.mk)

PRODUCT_BRAND := realme
PRODUCT_DEVICE := RMX1851
PRODUCT_MANUFACTURER := realme
PRODUCT_MODEL := RMX1851
PRODUCT_NAME := neoteric_RMX1851

PRODUCT_GMS_CLIENTID_BASE := android-oppo

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="RMX1851-user 11 RKQ1.201217.002 1623376276806 release-keys" \
    BuildFingerprint=realme/RMX1851/RMX1851:11/RKQ1.201217.002/1623376276806:user/release-keys \
    DeviceName=RMX1851 \
    DeviceProduct=RMX1851 \
    SystemDevice=RMX1851 \
    SystemName=RMX1851

# Early ADB for bringup debugging
PRODUCT_DEFAULT_PROPERTY_OVERRIDES += \
    ro.adb.secure=0 \
    ro.debuggable=1 \
    persist.sys.usb.config=mtp,adb

PRODUCT_SOURCE_ROOT_DIRS += -vendor/qcom/common/vendor -vendor/nxp/opensource
