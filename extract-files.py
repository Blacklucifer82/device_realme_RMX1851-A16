#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2025 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/realme/RMX1851',
    'hardware/qcom-caf/sdm845',
    'hardware/qcom-caf/wlan',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]


def lib_fixup_odm_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'odm' else None

def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'vendor.oplus.hardware.biometrics.fingerprint@2.1',
    ): lib_fixup_odm_suffix,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'libmmosal',
        'vendor.oppo.hardware.camera.oppoAlgoProcessService@1.0',
        'vendor.oppo.hardware.camera.oppoHalAssist@1.0',
        'vendor.qti.hardware.data.latency@1.0',
        'vendor.qti.hardware.fm@1.0',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
        'vendor.qti.latency@2.0',
    ): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'system_ext/bin/wfdservice': blob_fixup()
        .add_needed('libwfdservice_shim.so'),
    ('odm/lib64/mediadrm/libwvdrmengine.so', 'odm/lib64/libwvhidl.so'): blob_fixup()
        .add_needed('libcrypto_shim.so'),
    ('vendor/lib/hw/android.hardware.health@2.0-impl-2.1-qti.so', 'vendor/lib64/hw/android.hardware.health@2.0-impl-2.1-qti.so'): blob_fixup()
        .add_needed('libbase_shim.so'),
    'system_ext/lib/libwfdmmsrc_system.so': blob_fixup()
        .add_needed('libgui_shim.so'),
    'system_ext/lib/libwfdservice.so': blob_fixup()
        .add_needed('libaudioclient_shim.so')
        .replace_needed('android.media.audio.common.types-V3-cpp.so', 'android.media.audio.common.types-V4-cpp.so'),
    'system_ext/lib64/libwfdnative.so': blob_fixup()
        .add_needed('libinput_shim.so'),
    'vendor/etc/seccomp_policy/atfwd@2.0.policy': blob_fixup()
         .add_line_if_missing('gettid: 1'),
    'vendor/lib64/libarcsoft_relighting_pro_image.so': blob_fixup()
        .replace_needed('libstdc++.so', 'libstdc++_vendor.so'),
    'odm/etc/camera/oppo_camera_config.xml': blob_fixup()
        .binary_regex_replace(
            b'<VendorTag>feature.video.eis.support</VendorTag>\n    <Type>Byte</Type>\n    <Count>1</Count>\n    <Value>1</Value>',
            b'<VendorTag>feature.video.eis.support</VendorTag>\n    <Type>Byte</Type>\n    <Count>1</Count>\n    <Value>0</Value>',
        )
        .binary_regex_replace(
            b'<VendorTag>high.mfnr.picturesize</VendorTag>\n    <Type>Int32</Type>\n    <Count>2</Count>\n    <Value>4032*3008</Value>',
            b'<VendorTag>high.mfnr.picturesize</VendorTag>\n    <Type>Int32</Type>\n    <Count>2</Count>\n    <Value>4608*3456</Value>',
        )
        .binary_regex_replace(
            b'<VendorTag>supernight.picturesize</VendorTag>\n    <Type>Int32</Type>\n    <Count>6</Count>\n    <Value>4032*3024*4032*3024*4032*3024</Value>',
            b'<VendorTag>supernight.picturesize</VendorTag>\n    <Type>Int32</Type>\n    <Count>6</Count>\n    <Value>4656*3496*4656*3496*4656*3496</Value>',
        ),
    'vendor/lib64/hw/camera.qcom.so': blob_fixup()
        .add_needed('libcamera_metadata_shim.so')
        .sig_replace(
            '4b f5 75 f9 e0 83 02 91 60 01 3f d6 01 00 00 14 e8 2b 40 f9',
            '4b f5 75 f9 6b 00 00 b4 e0 83 02 91 60 01 3f d6 e8 2b 40 f9',
        )
        .sig_replace(
            'e9 75 f9 e0 83 05 91 20 01 3f d6 e8 6f 40 f9 e0 87 00 b9 e0 03 08 aa 5e fc ff 97 a0 10 00 35 01 00 00 14 e8 03 1f 2a',
            'e9 75 f9 e0 03 1f 2a 69 00 00 b4 e0 83 05 91 20 01 3f d6 e8 87 00 b9 e0 6f 40 f9 5d fc ff 97 80 10 00 35 e8 03 1f 2a',
        )
        .sig_replace(
            '09 ed 75 f9 e0 43 03 91 20 01 3f d6 01 00 00 14 01 00 00 14',
            '09 ed 75 f9 89 00 00 b4 e0 43 03 91 20 01 3f d6 01 00 00 14',
        )
        .sig_replace(
            '0a e5 75 f9 a0 63 00 d1 40 01 3f d6 01 00 00 14 e8 03 1f aa',
            '0a e5 75 f9 6a 00 00 b4 a0 63 00 d1 40 01 3f d6 e8 03 1f aa',
        ),
    'vendor/lib64/hw/com.qti.chi.override.so': blob_fixup()
        .sig_replace('e8 07 40 f9 00 55 54 b9 ff 43 00 91', 'e8 07 40 f9 e0 03 1f 2a ff 43 00 91')
        .sig_replace('e8 c3 40 f9 00 55 14 b9 01 00 00 14', 'e8 c3 40 f9 1f 55 14 b9 01 00 00 14'),
    'vendor/lib64/libOppoAPSMemMgr.so': blob_fixup()
        .remove_needed('libutils.so'),
    'vendor/lib64/camera/components/com.vidhance.node.eis.so': blob_fixup()
        .sig_replace('21 00 00 94 05 54 40 b9 a7 83 5b f8', '21 00 00 94 25 00 80 52 a7 83 5b f8'),
    'vendor/lib64/libVDBlurlessAPI_v2.so': blob_fixup()
        .clear_symbol_version('remote_handle64_close')
        .clear_symbol_version('remote_handle64_invoke')
        .clear_symbol_version('remote_handle64_open'),
    'vendor/lib64/libVDSuperPhotoAPI.so': blob_fixup()
        .clear_symbol_version('remote_handle_close')
        .clear_symbol_version('remote_handle_invoke')
        .clear_symbol_version('remote_handle_open'),
    ('vendor/lib64/libarcsoft_portrait_super_night_raw.so', 'vendor/lib64/libarcsoft_super_night_raw.so'): blob_fixup()
        .clear_symbol_version('remote_register_buf'),
    'vendor/lib64/libsnpe_dsp_domains_v2.so': blob_fixup()
        .clear_symbol_version('remote_handle64_close')
        .clear_symbol_version('remote_handle64_invoke')
        .clear_symbol_version('remote_handle64_open')
        .clear_symbol_version('remote_register_dma_handle'),
    ('vendor/lib/libhvx_proxy_stub.so', 'vendor/lib64/libhvx_proxy_stub.so'): blob_fixup()
        .clear_symbol_version('remote_handle64_close')
        .clear_symbol_version('remote_handle64_invoke')
        .clear_symbol_version('remote_handle64_open')
        .clear_symbol_version('remote_register_dma_handle')
        .clear_symbol_version('remote_register_dma_handle_attr'),
    'vendor/lib64/libvidhance.so': blob_fixup()
        .add_needed('libcomparetf2_shim.so')
        .sig_replace('08 0d 40 f9 00 01 3f d6 f3 bb 42 f9', '08 0d 40 f9 1f 20 03 d5 f3 bb 42 f9')
        .sig_replace('1f 05 00 71 e1 00 00 54 60 06 40 f9', '1f 05 00 71 07 00 00 14 60 06 40 f9')
        .sig_replace('e9 4f 00 f9 7a 00 00 b4 42 0f 40 f9', 'e9 4f 00 f9 03 00 00 14 42 0f 40 f9'),
    'vendor/bin/mm-pp-dpps': blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'RMX1851',
    'realme',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
