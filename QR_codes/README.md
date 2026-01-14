# QR CODES DOCUMENTATION

## Overview
This folder contains QR code images for all 20 valid Shangri-La Citizen Codes (SCCs).

## Files
- **qrDataCSV.csv**: CSV file mapping QR codes to SCC values
- **images/**: Folder containing 20 QR code PNG images (image_0.png to image_19.png)

## QR Code to SCC Mapping

| QR Image | SCC Code | Status |
|----------|----------|--------|
| image_0.png | 1AZN0FXJVM | ✅ Active |
| image_1.png | JOV50TOSYR | ✅ Active |
| image_2.png | SDUBJ5IOYB | ✅ Active |
| image_3.png | YFUVLYBQZR | ✅ Active |
| image_4.png | IGBQET8OOY | ✅ Active |
| image_5.png | R2ZHBUYO2V | ✅ Active |
| image_6.png | Z9HOC1LF4X | ✅ Active |
| image_7.png | 9IJKHGHJK4 | ✅ Active |
| image_8.png | N5J53QK9FO | ✅ Active |
| image_9.png | ZDN06T01V9 | ✅ Active |
| image_10.png | 4XRDN9O4AW | ✅ Active |
| image_11.png | 921664ML8D | ✅ Active |
| image_12.png | A546AKU16A | ✅ Active |
| image_13.png | V0GB2G690L | ✅ Active |
| image_14.png | 12EOU5RGVX | ✅ Active |
| image_15.png | 0IXYCAH8UW | ✅ Active |
| image_16.png | GKJ3K1YBGE | ✅ Active |
| image_17.png | 46HJV9KH1F | ✅ Active |
| image_18.png | S6K3AV3IVR | ✅ Active |
| image_19.png | IKKSZYJTSH | ✅ Active |

## Integration with Project

### Location in Project
QR code images have been copied to:
```
mslr_project/static/qr_codes/
```

### Usage in Registration Form
The registration form (`register.html`) includes an HTML5 QR code scanner that can:
1. Activate the device camera
2. Scan any of the above QR codes
3. Automatically fill the SCC field with the scanned code

### Testing QR Code Scanner
1. Navigate to registration page: http://127.0.0.1:8000/register/
2. Click "Scan QR Code" button
3. Allow camera access
4. Point camera at any QR code image (can be displayed on another device or printed)
5. SCC field will auto-populate with the scanned code

### Sample QR Code Display (Optional)
For testing purposes, you can display sample QR codes on the registration page. Example:

```html
<div class="qr-samples mt-3">
    <h5>Sample QR Codes for Testing:</h5>
    <div class="row">
        <div class="col-md-3">
            <img src="{% static 'qr_codes/image_0.png' %}" class="img-fluid" alt="QR: 1AZN0FXJVM">
            <p class="text-center small">1AZN0FXJVM</p>
        </div>
        <div class="col-md-3">
            <img src="{% static 'qr_codes/image_1.png' %}" class="img-fluid" alt="QR: JOV50TOSYR">
            <p class="text-center small">JOV50TOSYR</p>
        </div>
        <!-- More samples... -->
    </div>
</div>
```

## QR Code Generation Details
- **Format**: PNG image
- **Size**: Optimized for mobile scanning
- **Encoding**: Standard QR code encoding
- **Content**: Plain text SCC codes

## Verification
All 20 QR codes have been verified to encode their corresponding SCC values correctly.

## Security Notes
- QR codes are provided by client (Shangri-La Council)
- Each QR code represents a unique SCC
- SCCs can only be used once for voter registration
- QR scanning is a bonus feature - manual entry still available

---

**Last Updated**: January 14, 2026
**Source**: Client-provided QR_codes folder
**Status**: ✅ Integrated into project
