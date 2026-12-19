<div align="center">

<img src="theme/images/logo-wordmark.svg" width="252" alt="MytelPBX">

# مرکز تلفن و مرکز تماس فارسی، روی سرور خودتان

**Persian-first IP PBX and contact center on your own server**

[راهنمای تلفن تحت وب مای‌تل و تصاویر دسکتاپ و موبایل](docs/WEBPHONE.fa.md)

[![Release](https://img.shields.io/github/v/release/mytel-one/mytelPBX?style=for-the-badge&labelColor=%23061331&color=%230a67ff)](https://github.com/mytel-one/mytelPBX/releases/latest)
[![UI checks](https://img.shields.io/github/actions/workflow/status/mytel-one/mytelPBX/ui-checks.yml?style=for-the-badge&label=UI%20checks&labelColor=%23061331&color=%23168bff)](https://github.com/mytel-one/mytelPBX/actions/workflows/ui-checks.yml)
[![License](https://img.shields.io/badge/license-GPL--2.0-0a67ff?style=for-the-badge&labelColor=%23061331)](LICENSE)

[![Asterisk](https://img.shields.io/badge/Asterisk-20.12-ff9800?style=flat-square&labelColor=%23061331&link=https%3A%2F%2Fgithub.com%2Fmytel-one%2FmytelPBX%2Freleases%2Ftag%2Fv7.7.0-r9.7)](https://github.com/mytel-one/mytelPBX/releases/tag/v7.7.0-r9.7)
[![Rocky Linux](https://img.shields.io/badge/Rocky%20Linux-8.10-83c7ff?style=flat-square&labelColor=%23061331&link=https%3A%2F%2Frockylinux.org%2F)](https://rockylinux.org/)
[![MytelDesk](https://img.shields.io/badge/MytelDesk-1.3.0-ff9800?style=flat-square&labelColor=%23061331&link=https%3A%2F%2Fgithub.com%2Fmytel-one%2FMytelDesk)](https://github.com/mytel-one/MytelDesk)
[![mytel.one](https://img.shields.io/badge/mytel.one-0a67ff?style=flat-square&labelColor=%23061331&link=https%3A%2F%2Fmytel.one)](https://mytel.one)

**فارسی** · **[English](#english)**

</div>

<div align="center" dir="rtl">

[معرفی](#fa-about) · [امکانات](#fa-features) · [پیش‌نیازها](#fa-requirements) · [آموزش نصب](#fa-install) · [پس از نصب](#fa-after) · [عیب‌یابی](#fa-troubleshooting) · [محدودیت‌ها](#fa-limits)

</div>

<div align="center">

[About](#en-about) · [Features](#en-features) · [Requirements](#en-requirements) · [Install guide](#en-install) · [After install](#en-after) · [Troubleshooting](#en-troubleshooting) · [Known limits](#en-limits)

</div>

---

<div dir="rtl">

<a name="fa-about"></a>

## معرفی

مرکز تلفن و مرکز تماس **MytelPBX** نرم‌افزاری است و روی سرور خودتان نصب می‌شود. مدیریت آن با یک پنل فارسی راست‌چین انجام می‌شود، اپراتورها در میز کارِ مرورگری تماس می‌گیرند و پاسخ می‌دهند و تنظیمات کامل مرکز تلفن در یک کنسول فنی در دسترس است.

این محصول بر پایهٔ Issabel 5 و Asterisk 20 ساخته شده است. MytelDesk، تلفن مرورگری و میز کار اپراتور، همراه همان نصب راه می‌افتد. نصب با یک دستور روی سیستم‌عامل تازه انجام می‌شود.

> تصاویر این صفحه از یک نصب آزمایشی نسخهٔ ۷٫۷٫۰ بازبینی ۹٫۶ گرفته شده‌اند. نام‌ها، شماره‌ها و تماس‌ها دادهٔ نمونه‌اند.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/dashboard.webp" />
  <img src="docs/screenshots/panel/dashboard.webp" alt="نمای کلی مرکز تماس در پنل فارسی MytelPBX" />
</picture>

<a name="fa-features"></a>

## امکانات

### پنل مدیریت فارسی

پنل از نخستین ورود فارسی و راست‌چین است و فونت فارسی وزیرمتن، تقویم شمسی، حالت روشن و تاریک و چیدمان واکنش‌گرا دارد. صفحهٔ «نمای کلی مرکز تماس» وضعیت زندهٔ سامانهٔ تلفنی، سلامت منابع سرور و نمودار مصرف پردازنده و حافظه را نشان می‌دهد.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/panel/calendar.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/calendar.webp" />
          <img src="docs/screenshots/panel/calendar.webp" alt="تقویم شمسی در پنل" />
        </picture>
      </a>
      <br /><sub>برنامهٔ کاری با تقویم شمسی</sub>
    </td>
    <td align="center" width="50%">
      <a href="docs/screenshots/panel/mobile.webp"><img src="docs/screenshots/panel/mobile.webp" alt="نمایش پنل روی صفحهٔ موبایل" /></a>
      <br /><sub>چیدمان واکنش‌گرا روی موبایل</sub>
    </td>
  </tr>
</table>

منوی پنل این بخش‌ها را دارد:

- **سیستم:** داشبورد سیستم، میز کار، تنظیمات شبکه، کاربران و گروه‌ها، پشتیبان‌گیری، تاریخ و زمان، پوسته‌ها
- **برنامهٔ کاری:** تقویم و دفترچه تلفن
- **ارتباطات:** ایمیل و فکس مجازی
- **مرکز تلفن:** تنظیمات تلفنی، صندوق صوتی، مکالمات ضبط‌شده، تنظیمات دسته‌ای داخلی‌ها، پیکربندی QR، کنفرانس صوتی و ابزارها
- **گزارش‌ها و تحلیل:** ریز مکالمات، استفاده کانال‌ها، صورت حساب، گزارش‌های Asterisk، گزارش گرافیکی، گزارش داخلی‌ها و تماس‌های بی‌پاسخ
- **امنیت:** فایروال و قوانین آن، Fail2Ban، گزارش کاربران، رمزهای ضعیف و تنظیمات پیشرفته

<details>
<summary>بیشتر از پنل: کاربران، پشتیبان‌گیری، تنظیم گوشی‌ها و ابزارهای داخلی‌ها</summary>

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/users.webp"><img src="docs/screenshots/panel/users.webp" alt="کاربران پنل" /></a><br /><sub>کاربران</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/backup.webp"><img src="docs/screenshots/panel/backup.webp" alt="پشتیبان‌گیری" /></a><br /><sub>پشتیبان‌گیری و بازیابی</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/phone-setup.webp"><img src="docs/screenshots/panel/phone-setup.webp" alt="تنظیم گوشی‌ها" /></a><br /><sub>تنظیم گوشی‌ها</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/extensions-batch.webp"><img src="docs/screenshots/panel/extensions-batch.webp" alt="ایجاد دسته‌ای داخلی‌ها" /></a><br /><sub>ایجاد دسته‌ای داخلی‌ها با CSV</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/date-time.webp"><img src="docs/screenshots/panel/date-time.webp" alt="تاریخ و زمان" /></a><br /><sub>تاریخ و زمان</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/address-book.webp"><img src="docs/screenshots/panel/address-book.webp" alt="دفترچه تلفن" /></a><br /><sub>دفترچه تلفن</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/themes.webp"><img src="docs/screenshots/panel/themes.webp" alt="پوسته‌ها" /></a><br /><sub>پوسته‌ها</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/access-audit.webp"><img src="docs/screenshots/panel/access-audit.webp" alt="گزارش کاربران" /></a><br /><sub>گزارش دسترسی کاربران</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/fail2ban.webp"><img src="docs/screenshots/panel/fail2ban.webp" alt="Fail2Ban" /></a><br /><sub>Fail2Ban</sub></td>
  </tr>
</table>

</details>

### میز کار اپراتور: MytelDesk

میز کار یکپارچهٔ مرکز تماس در مرورگر: تلفن نرم‌افزاری، وضعیت زندهٔ داخلی‌ها و صف‌ها، تاریخ تماس‌ها، گزارش و ضبط. هر داخلی با شماره و گذرواژهٔ خودش وارد می‌شود و کاربران پنل با همان حساب پنل.

- **تلفن مرورگری:** تماس ورودی و خروجی، نگه‌داشتن، انتقال، بی‌صدا کردن و شماره‌گیر
- **داخلی مشترک:** تماس هم به مرورگر می‌رسد و هم به تلفن میزی یا اپلیکیشن موبایل که با همان شماره ثبت‌نام شده است
- **داشبورد و گزارش:** تماس‌های زنده، صف‌ها، نرخ پاسخ، زمان انتظار و روند هفتگی با خروجی CSV
- **سه نقش:** مدیر، سرپرست و اپراتور
- **تحلیل گفتار:** تشخیص گفتار و سکوت روی پردازندهٔ خودِ سرور و بدون سرویس بیرونی
- **اعلان تماس** با Web Push، حتی وقتی برگه در پس‌زمینه است
- **تم روشن و تیره** و شش زبان: فارسی، انگلیسی، عربی، اسپانیایی، پرتغالی و اوکراینی

<table>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/desk/dashboard.webp"><img src="docs/screenshots/desk/dashboard.webp" alt="داشبورد میز کار" /></a><br /><sub>داشبورد: صف‌ها و داخلی‌ها به‌صورت زنده</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/desk/analytics.webp"><img src="docs/screenshots/desk/analytics.webp" alt="تحلیل و گزارش میز کار" /></a><br /><sub>تحلیل و گزارش</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/desk/dialer.webp"><img src="docs/screenshots/desk/dialer.webp" alt="شماره‌گیر" /></a><br /><sub>شماره‌گیر و تلفن نرم‌افزاری</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/desk/incoming-call.webp"><img src="docs/screenshots/desk/incoming-call.webp" alt="تماس ورودی" /></a><br /><sub>اعلان تماس ورودی</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/desk/active-call.webp"><img src="docs/screenshots/desk/active-call.webp" alt="تماس در جریان" /></a><br /><sub>تماس در جریان</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/desk/extensions.webp"><img src="docs/screenshots/desk/extensions.webp" alt="داخلی‌ها" /></a><br /><sub>داخلی‌ها</sub></td>
  </tr>
</table>

<details>
<summary>بیشتر از میز کار: ورود، تنظیمات و حالت تیره</summary>

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/desk/login.webp"><img src="docs/screenshots/desk/login.webp" alt="ورود به میز کار" /></a><br /><sub>ورود با حساب پنل یا حساب میز کار</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/desk/settings.webp"><img src="docs/screenshots/desk/settings.webp" alt="تنظیمات میز کار" /></a><br /><sub>تنظیمات</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/desk/dark-mode.webp"><img src="docs/screenshots/desk/dark-mode.webp" alt="حالت تیرهٔ میز کار" /></a><br /><sub>حالت تیره</sub></td>
  </tr>
</table>

</details>

### داخلی‌ها، ترانک‌ها و مسیرهای تماس

تنظیمات مرکز تلفن در یک کنسول فنی چپ‌به‌راست انجام می‌شود که برچسب انگلیسی و زیرنویس فارسی دارد و با «Apply Config» ذخیره و اعمال می‌شود.

- **داخلی‌ها** با درایور PJSIP یا SIP
- **ترانک‌ها:** PJSIP، SIP، IAX2، ENUM و ترانک سفارشی
- **مسیرهای خروجی** با الگوهای شماره‌گیری و ترتیب ترانک‌ها، و **مسیرهای ورودی** بر پایهٔ شمارهٔ مقصد و شمارهٔ تماس‌گیرنده
- **منوی صوتی (IVR)** با گزینه‌های تک‌رقمی و مقصد در صورت بی‌پاسختی یا ورودی نادرست
- **صف‌ها** با اعضای ثابت و ضبط تماس، و **گروه زنگ**
- **کنفرانس صوتی، پیام صوتی، شرط زمانی و گروه زمانی، پارکینگ تماس، پیجر و اینترکام**
- **لیست سیاه، جست‌وجوی Caller ID، کنترل جریان تماس، تبدیل متن به گفتار، Follow Me، Callback و DISA**

<table>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/console/extension-edit.webp"><img src="docs/screenshots/console/extension-edit.webp" alt="ویرایش داخلی" /></a><br /><sub>داخلی: فهرست داخلی‌ها و فرم ویرایش</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/console/queue-edit.webp"><img src="docs/screenshots/console/queue-edit.webp" alt="ویرایش صف" /></a><br /><sub>صف</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/console/ivr-edit.webp"><img src="docs/screenshots/console/ivr-edit.webp" alt="ویرایش منوی صوتی" /></a><br /><sub>منوی صوتی با گزینه‌های ۰ تا ۳</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/console/outbound-edit.webp"><img src="docs/screenshots/console/outbound-edit.webp" alt="ویرایش مسیر خروجی" /></a><br /><sub>مسیر خروجی: الگوی شماره‌گیری و ترانک</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/console/trunk-edit.webp"><img src="docs/screenshots/console/trunk-edit.webp" alt="ویرایش ترانک" /></a><br /><sub>ترانک PJSIP</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/console/time-condition-edit.webp"><img src="docs/screenshots/console/time-condition-edit.webp" alt="ویرایش شرط زمانی" /></a><br /><sub>شرط زمانی: ساعات کاری و خارج از ساعت کاری</sub></td>
  </tr>
</table>

<details>
<summary>بیشتر از کنسول: مسیر ورودی، گروه زنگ، کنفرانس، پیام صوتی و بخش‌های دیگر</summary>

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/extensions.webp"><img src="docs/screenshots/console/extensions.webp" alt="داخلی‌ها" /></a><br /><sub>داخلی‌ها</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/queues.webp"><img src="docs/screenshots/console/queues.webp" alt="صف‌ها" /></a><br /><sub>صف‌ها</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/ivr.webp"><img src="docs/screenshots/console/ivr.webp" alt="منوی صوتی" /></a><br /><sub>منوی صوتی</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/inbound-edit.webp"><img src="docs/screenshots/console/inbound-edit.webp" alt="مسیر ورودی" /></a><br /><sub>مسیر ورودی</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/ring-group-edit.webp"><img src="docs/screenshots/console/ring-group-edit.webp" alt="گروه زنگ" /></a><br /><sub>گروه زنگ</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/conference-edit.webp"><img src="docs/screenshots/console/conference-edit.webp" alt="کنفرانس" /></a><br /><sub>کنفرانس صوتی</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/announcement-edit.webp"><img src="docs/screenshots/console/announcement-edit.webp" alt="پیام صوتی" /></a><br /><sub>پیام صوتی</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/voicemail.webp"><img src="docs/screenshots/console/voicemail.webp" alt="صندوق صوتی" /></a><br /><sub>صندوق صوتی</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/parking.webp"><img src="docs/screenshots/console/parking.webp" alt="پارکینگ تماس" /></a><br /><sub>پارکینگ تماس</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/feature-codes.webp"><img src="docs/screenshots/console/feature-codes.webp" alt="کدهای ویژه" /></a><br /><sub>کدهای ویژه</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/follow-me.webp"><img src="docs/screenshots/console/follow-me.webp" alt="Follow Me" /></a><br /><sub>Follow Me</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/time-groups.webp"><img src="docs/screenshots/console/time-groups.webp" alt="گروه‌های زمانی" /></a><br /><sub>گروه‌های زمانی</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/modules.webp"><img src="docs/screenshots/console/modules.webp" alt="مدیریت ماژول‌ها" /></a><br /><sub>مدیریت ماژول‌ها</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/asterisk-info.webp"><img src="docs/screenshots/console/asterisk-info.webp" alt="اطلاعات Asterisk" /></a><br /><sub>اطلاعات Asterisk</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/advanced.webp"><img src="docs/screenshots/console/advanced.webp" alt="تنظیمات پیشرفته" /></a><br /><sub>تنظیمات پیشرفتهٔ Asterisk</sub></td>
  </tr>
</table>

</details>

### گزارش‌ها و تحلیل

گزارش‌ها از روی ریز تماس‌ها ساخته می‌شوند. از ریز مکالمات و مکالمات ضبط‌شده می‌توان خروجی PDF، Excel و CSV گرفت.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/cdr.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/cdr.webp" />
          <img src="docs/screenshots/reports/cdr.webp" alt="ریز مکالمات" />
        </picture>
      </a>
      <br /><sub>ریز مکالمات با پخش ضبط هر تماس</sub>
    </td>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/extensions.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/extension-report.webp" />
          <img src="docs/screenshots/reports/extensions.webp" alt="گزارش داخلی‌ها" />
        </picture>
      </a>
      <br /><sub>گزارش داخلی‌ها</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/missed.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/missed.webp" />
          <img src="docs/screenshots/reports/missed.webp" alt="تماس‌های بی‌پاسخ" />
        </picture>
      </a>
      <br /><sub>تماس‌های بی‌پاسخ</sub>
    </td>
    <td align="center" width="50%"><a href="docs/screenshots/reports/channels.webp"><img src="docs/screenshots/reports/channels.webp" alt="استفاده کانال‌ها" /></a><br /><sub>استفاده کانال‌ها</sub></td>
  </tr>
</table>

گزارش‌های دیگر: صورت حساب و نرخ مقاصد، گزارش کارکرد و گزارش‌های Asterisk.

### ضبط تماس و صداها

تماس‌ها مطابق سیاست ضبطِ داخلی‌ها و مسیرها ضبط می‌شوند و در صفحهٔ «مکالمات ضبط‌شده» فهرست می‌شوند؛ برای هر تماس یک دکمهٔ پخش هست.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/recorded-calls.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/recorded-calls.webp" />
          <img src="docs/screenshots/reports/recorded-calls.webp" alt="مکالمات ضبط‌شده" />
        </picture>
      </a>
      <br /><sub>مکالمات ضبط‌شده</sub>
    </td>
    <td align="center" width="50%"><a href="docs/screenshots/console/call-recording.webp"><img src="docs/screenshots/console/call-recording.webp" alt="ضبط تماس" /></a><br /><sub>ضبط تماس در کنسول</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/console/system-recordings.webp"><img src="docs/screenshots/console/system-recordings.webp" alt="ضبط فایل صوتی" /></a><br /><sub>ضبط فایل صوتی: ضبط با مرورگر، با تلفن، بارگذاری فایل یا تبدیل متن به گفتار</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/console/music.webp"><img src="docs/screenshots/console/music.webp" alt="موسیقی انتظار" /></a><br /><sub>موسیقی انتظار</sub></td>
  </tr>
</table>

### امنیت و نگهداری

- **فایروال** و قوانین فایروال، **Fail2Ban** و فهرست IPهای مسدودشده
- **گزارش دسترسی کاربران** برای ردیابی ورود و خروج
- **بررسی رمزهای ضعیف**
- **پشتیبان‌گیری و بازیابی** و **کاربران و گروه‌ها** با مجوزهای هر گروه

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/access-audit.webp"><img src="docs/screenshots/panel/access-audit.webp" alt="گزارش کاربران" /></a><br /><sub>گزارش دسترسی کاربران</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/fail2ban.webp"><img src="docs/screenshots/panel/fail2ban.webp" alt="Fail2Ban" /></a><br /><sub>Fail2Ban: وضعیت زندان‌ها</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/weak-passwords.webp"><img src="docs/screenshots/panel/weak-passwords.webp" alt="رمزهای ضعیف" /></a><br /><sub>رمزهای ضعیف</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/backup.webp"><img src="docs/screenshots/panel/backup.webp" alt="پشتیبان‌گیری" /></a><br /><sub>پشتیبان‌گیری</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/users.webp"><img src="docs/screenshots/panel/users.webp" alt="کاربران" /></a><br /><sub>کاربران</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/asterisk-info.webp"><img src="docs/screenshots/console/asterisk-info.webp" alt="اطلاعات Asterisk" /></a><br /><sub>اطلاعات Asterisk</sub></td>
  </tr>
</table>

<a name="fa-requirements"></a>

## پیش‌نیازها

- **سرور تازه** با **Rocky Linux 8.10 Minimal** روی معماری **x86_64**. نصاب دقیقاً همین نسخه را می‌پذیرد.
- **دسترسی root** و یک **ترمینال تعاملی** (کنسول سرور یا SSH).
- **دسترسی اینترنت** از سرور به GitHub و مخازن بسته‌ها.
- **سروری که از قبل PBX روی آن نصب شده باشد پذیرفته نمی‌شود.** نصاب وجود داده‌های قبلی را بررسی می‌کند و در صورت دیدن آن‌ها متوقف می‌شود.

> **این را بدانید:** نصاب SELinux و firewalld را غیرفعال می‌کند. قواعد فایروال را متناسب با شبکهٔ خودتان و بیرون از این نصب آماده کنید.

آزمون‌های ثبت‌شدهٔ این نسخه روی یک ماشین مجازی با ۴ پردازندهٔ مجازی و ۶ گیگابایت حافظه انجام شده است؛ الزام سخت‌افزاری کمینه در مستندات تعریف نشده است.

<a name="fa-install"></a>

## آموزش نصب

### گام ۱: آماده‌سازی سرور

سیستم‌عامل **Rocky Linux 8.10 Minimal** را نصب کنید و مطمئن شوید سرور به اینترنت دسترسی دارد. ترمینال را به‌صورت تعاملی باز کنید؛ اجرای دستور در ابزارهای غیرتعاملی پذیرفته نمی‌شود.

### گام ۲: اجرای دستور نصب

این دستور را در ترمینال سرور اجرا کنید:

<div dir="ltr">

```bash
curl -fsSL -o install-mytellpbx.sh https://github.com/mytel-one/mytelPBX/releases/download/v7.7.0-r9.7/install-mytellpbx.sh && bash install-mytellpbx.sh
```

</div>

فایل ابتدا دریافت و سپس اجرا می‌شود. صحت فایل بسته پیش از اجرای نصاب اصلی بررسی می‌شود.

### گام ۳: تعیین گذرواژه‌ها

نصاب دو گذرواژه می‌پرسد و هرکدام را یک بار دیگر برای تأیید می‌گیرد:

1. گذرواژهٔ **root** پایگاه‌داده
2. گذرواژهٔ **admin** پنل وب

هنگام تایپ، گذرواژه‌ها دیده می‌شوند. حروف و ارقام ASCII و نویسه‌های <span dir="ltr">`. @ = _ ! -`</span> پذیرفته می‌شوند. اگر تأیید با گذرواژه یکی نباشد، نصاب دوباره می‌پرسد.

> **برای پنهان‌کردن گذرواژه‌ها هنگام تایپ** اسکریپت را این‌گونه اجرا کنید:

<div dir="ltr">

```bash
MYTEL_HIDE_PASSWORDS=1 bash install-mytellpbx.sh
```

</div>

### گام ۴: انتخاب درایور SIP

نصاب می‌پرسد درایور اصلی SIP کدام باشد. گزینهٔ پیش‌فرض **PJSIP** است و با زدن Enter پذیرفته می‌شود. اگر گوشی‌های شما به رابط قدیمی SIP نیاز دارند، گزینهٔ **SIP** را انتخاب کنید؛ میز کار برای داخلی‌های آن رابط هم تماس مرورگری فراهم می‌کند.

### گام ۵: انتظار برای نصب

نصب در نُه مرحلهٔ خودکار انجام می‌شود: دریافت و نصب بسته‌های لازم، نصب **Asterisk 20** و فهرست مسدودسازی Community Realtime Block List، اعمال گذرواژه‌ها و درایور انتخابی، نصب لایهٔ MytelPBX و **MytelDesk 1.3.0**، بررسی نهایی سلامت میز کار و راه‌اندازی مجدد خودکار سرور.

ترمینال هر ۳۰ ثانیه زمان سپری‌شده و وضعیت مراحل را نشان می‌دهد. در آزمون‌های ثبت‌شده، نصب با دستور منتشرشده حدود ۳۵ دقیقه طول کشید؛ این زمان به سرعت اینترنت و سرور بستگی دارد.

> **اگر مرحله‌ای خطا بدهد**، نصب و راه‌اندازی مجدد متوقف می‌شود و مسیر پوشهٔ خصوصی با گزارش خطا روی ترمینال چاپ می‌شود. بخش [عیب‌یابی](#fa-troubleshooting) را ببینید.

### گام ۶: ورود به پنل

پس از راه‌اندازی مجدد، نشانی زیر را در مرورگر باز کنید و با کاربر `admin` و گذرواژه‌ای که در گام ۳ وارد کردید وارد شوید:

<div dir="ltr">

```text
https://<server-ip>/
```

</div>

گواهی پیش‌فرض خودامضاست و مرورگر یک بار هشدار می‌دهد. برای استفادهٔ عملیاتی یک گواهی معتبر آماده کنید.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/panel/login.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/login.webp" />
          <img src="docs/screenshots/panel/login.webp" alt="صفحهٔ ورود MytelPBX" />
        </picture>
      </a>
      <br /><sub>صفحهٔ ورود؛ کلید روشن و تاریک در گوشهٔ بالای صفحه است</sub>
    </td>
    <td align="center" width="50%">
      <a href="docs/screenshots/desk/login.webp"><img src="docs/screenshots/desk/login.webp" alt="ورود به میز کار" /></a>
      <br /><sub>ورود به میز کار با حساب پنل</sub>
    </td>
  </tr>
</table>

<a name="fa-after"></a>

## پس از نصب

- **میز کار اپراتور** در `https://<server-ip>/MytellDesk/` است. گزینهٔ **حساب پنل** با حساب مجاز پنل وارد می‌شود.
- **مدیر مستقل میز کار** گذرواژهٔ اولیهٔ جداگانه‌ای دارد که فقط root می‌تواند بخواند:

<div dir="ltr">

```bash
cat /etc/myteldesk/initial-admin.txt
```

</div>

- **نشانی عمومی میز کار:** اگر می‌خواهید میز کار با یک دامنهٔ مشخص باز شود، نشانی آن را هنگام نصب بدهید. این گزینه گواهی صادر نمی‌کند و ترانک نمی‌سازد:

<div dir="ltr">

```bash
MYTELL_DESK_PUBLIC_URL=https://pbx.example.com bash install-mytellpbx.sh
```

</div>

### فهرست کار پس از نصب

1. **داخلی‌ها** را بسازید و گذرواژهٔ هرکدام را در اختیار کاربر آن بگذارید.
2. **ترانک** اپراتور و **مسیرهای ورودی و خروجی** را تنظیم کنید و «Apply Config» را بزنید.
3. **به کاربر مدیر یک داخلی بدهید** (سیستم ← کاربران ← ویرایش کاربر ← داخلی). گزارش‌ها بدون داخلی، یک هشدار انتخاب داخلی نشان می‌دهند.
4. **سیاست ضبط تماس** را روی داخلی‌ها یا مسیرها تنظیم کنید.
5. **قواعد فایروال** را متناسب با توپولوژی شبکهٔ خودتان آماده کنید و دسترسی‌ها را محدود کنید.
6. **گواهی TLS معتبر** را برای محیط مقصد آماده کنید.

### نکته‌های کنسول

- کنسول فنی چپ‌به‌راست است و برچسب انگلیسی با زیرنویس فارسی دارد.
- نام مسیر خروجی و نام ضبط سیستم فقط با حروف و ارقام لاتین، خط تیره و زیرخط پذیرفته می‌شود. برای شرح فارسی، از فیلدهای توضیح استفاده کنید؛ نام صف، منوی صوتی، پیام صوتی و شرط زمانی فارسی را می‌پذیرند.
- پس از هر تغییر در کنسول، دکمهٔ قرمز **Apply Config** را بزنید تا تغییر در Asterisk اعمال شود.

### پورت‌ها

| پورت | کاربرد |
| --- | --- |
| ۲۲ (TCP) | مدیریت با SSH |
| ۸۰ و ۴۴۳ (TCP) | پنل وب و میز کار |
| ۵۰۶۰ (TCP و UDP) و ۵۰۶۱ (TCP) | سیگنالینگ SIP |
| ۱۰۰۰۰ تا ۲۰۰۰۰ (UDP) | صوت RTP |

این فهرست برای برنامه‌ریزی شبکه است و نصاب خودش قاعده‌ای در فایروال نمی‌نویسد.

<a name="fa-troubleshooting"></a>

## عیب‌یابی

**بررسی سرویس‌ها**

<div dir="ltr">

```bash
systemctl status httpd mariadb asterisk myteldesk
myteldesk doctor
```

</div>

**گزارش نصب** در پوشهٔ خصوصی‌ای است که نصاب در ابتدای کار چاپ می‌کند:

<div dir="ltr">

```text
/var/tmp/mytelpbx-native.XXXXXXXX/netinstall.log
```

</div>

**بررسی مخازن پیش از نصب:** همین بررسی اولیهٔ نصاب را می‌توانید بدون شروع نصب اجرا کنید:

<div dir="ltr">

```bash
sudo bash install-mytellpbx.sh --check-repositories
```

</div>

**پیام `Existing PBX data found`:** نصاب روی سروری که از قبل داده‌های مرکز تلفن دارد اجرا نمی‌شود. این نصب برای سرور تازه است و روش ارتقای یک PBX عملیاتی نیست. برای عبور از این کنترل، داده‌های موجود را پاک نکنید.

**خطای هش یا ناهمخوانی فایل‌های دریافت‌شده:** فایل‌های دریافتی را نگه دارید و با فهرست `SHA256SUMS` انتشار مقایسه کنید.

**شکست میز کار در بررسی سلامت:** خروجی `myteldesk doctor` را ببینید. در حالت آنلاین، بستهٔ میز کار از انتشار قفل‌شدهٔ خودش گرفته می‌شود.

<a name="fa-limits"></a>

## محدودیت‌ها و نکات مهم

- **نصب تازه:** تنها مسیر پشتیبانی‌شده، نصب روی سیستم‌عامل تازه است. نصب مجدد روی سرور نصب‌شده رد می‌شود.
- **غیرفعال‌بودن SELinux و firewalld:** این دو بر پایهٔ رفتار نصاب ارائه‌شده غیرفعال می‌شوند.
- **نسخهٔ PHP:** نسخهٔ ۷٫۴ به‌کار می‌رود و پشتیبانی بالادستی از آن پایان یافته است.
- **گواهی خودامضا** نیاز به اعتماد صریح دارد.
- **شناسه‌های فنی** بسته‌ها، سرویس‌ها و پایگاه‌داده با نام‌های `issabel` برای سازگاری حفظ می‌شوند؛ برند قابل‌مشاهده MytelPBX و Mytel.one است.
- **پنل وب فارسی است و گزینهٔ تغییر زبان ندارد.** کنسول فنی برچسب انگلیسی با زیرنویس فارسی دارد و میز کار شش زبان دارد.
- **آزمون‌نشده در بازبینی ۹٫۶:** تماس واقعی از مرورگر، صدای دوطرفه، تماس روی ترانک و سخت‌افزار فیزیکی روی سرور آزمونِ این بازبینی آزمون نشد. پیش از استفادهٔ عملیاتی، این موارد را در محیط خودتان آزمایش کنید.
- **تصویر ISO** جداگانه ساخته می‌شود و در این مخزن منتشر نمی‌شود.

<a name="fa-license"></a>

## مجوز و اجزا

کد این مخزن تحت **GNU General Public License نسخهٔ ۲** منتشر شده است. MytelPBX بر پایهٔ [Issabel](https://www.issabel.org/) و [Asterisk](https://www.asterisk.org/) ساخته شده است؛ رابط کاربری از [Tabler](https://tabler.io/) و فونت آزاد [Vazirmatn](https://github.com/rastikerdar/vazirmatn) بهره می‌برد. فهرست کامل اجزا و مجوزها در [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) آمده است.

<a name="fa-docs"></a>

## مستندات

- [راهنمای نصب فارسی](docs/INSTALL.fa.md)
- [راهنمای میز کار و تحلیل گفتار](docs/MYTELDESK_INSTALL_FA.md)
- [گزارش بازبینی ۹٫۶ و نتایج آزمون‌ها](docs/releases/7.7.0/revision-9-6.md)
- [اطلاعیه‌های اجزای نرم‌افزاری](THIRD_PARTY_NOTICES.md)
- [مخزن MytelDesk](https://github.com/mytel-one/MytelDesk)

**وب‌سایت:** [mytel.one](https://mytel.one) · **انتشارها:** [Releases](https://github.com/mytel-one/mytelPBX/releases)

</div>

---

<div dir="ltr">

<a name="english"></a>
<a name="en-about"></a>

## About

**MytelPBX** is a software IP PBX and contact center that runs on your own server. It is managed through a Persian right-to-left panel, operators work in a browser desk, and every telephony setting lives in one technical console.

It is built on Issabel 5 and Asterisk 20. MytelDesk, the browser softphone and operator desk, is installed by the same installer. Installation is one command on a fresh operating system.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/dashboard.webp" />
  <img src="docs/screenshots/panel/dashboard.webp" alt="Call center overview in the MytelPBX panel" />
</picture>

> The screenshots on this page come from a test installation of 7.7.0 revision 9.6. Names, numbers and calls are sample data.

<a name="en-features"></a>

## Features

### Persian management panel

The panel is Persian and right-to-left from the first sign-in, with the Vazirmatn font, the Jalali calendar, light and dark themes and a responsive layout. Its overview page shows the live state of the telephony system, server resource health and resource usage charts.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/calendar.webp" />
  <img src="docs/screenshots/panel/calendar.webp" alt="Jalali calendar" width="49%" />
</picture>
<img src="docs/screenshots/panel/mobile.webp" alt="Panel on a phone screen" width="49%" />

The panel menu holds these sections:

- **System:** system dashboard, desk workspace, network settings, users and groups, backup, date and time, themes
- **Agenda:** calendar and address book
- **Communication:** email and virtual fax
- **Telephony:** telephony settings, voicemail, recorded calls, batch extension settings, QR configurations, audio conference and tools
- **Reports:** call detail records, channel usage, billing, Asterisk logs, graphic report, per-extension report and unanswered calls
- **Security:** firewall and rules, Fail2Ban, user access report, weak passwords and advanced settings

### Operator desk: MytelDesk

One web desk for the contact center: softphone, live extension and queue state, call history, reports and recordings. Every extension signs in with its own number and password, and panel users use their panel account.

- **Browser phone:** inbound and outbound calls, hold, transfer, mute and keypad
- **Shared extension:** a call reaches the browser and the desk phone or mobile app registered with the same number
- **Dashboard and reports:** live calls, queues, answer rate, wait time and weekly trend with CSV export
- **Three roles:** administrator, supervisor and operator
- **Speech analysis** on the server's own CPU, with no external service
- **Call notification** through Web Push, also in a background tab
- **Light and dark themes** and six languages: Persian, English, Arabic, Spanish, Portuguese and Ukrainian

<table>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/desk/dashboard.webp"><img src="docs/screenshots/desk/dashboard.webp" alt="Desk dashboard" /></a><br /><sub>Dashboard</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/desk/analytics.webp"><img src="docs/screenshots/desk/analytics.webp" alt="Desk analytics" /></a><br /><sub>Analytics</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/screenshots/desk/dialer.webp"><img src="docs/screenshots/desk/dialer.webp" alt="Desk dialer" /></a><br /><sub>Dialer</sub></td>
    <td align="center" width="50%"><a href="docs/screenshots/desk/incoming-call.webp"><img src="docs/screenshots/desk/incoming-call.webp" alt="Incoming call" /></a><br /><sub>Incoming call</sub></td>
  </tr>
</table>

### Extensions, trunks and call routes

Telephony is configured in a left-to-right technical console with English labels and Persian sub-labels; changes are saved and applied with **Apply Config**.

- **Extensions** on the PJSIP or SIP driver
- **Trunks:** PJSIP, SIP, IAX2, ENUM and custom trunks
- **Outbound routes** with dial patterns and trunk order, and **inbound routes** by DID and caller ID
- **IVR** menus with single-digit options and fallback destinations
- **Queues** with static members and call recording, and **ring groups**
- **Conferences, announcements, time conditions and time groups, call parking, paging and intercom**
- **Follow Me, callback, DISA, blacklist, Caller ID lookup, call flow control and text to speech**

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/extension-edit.webp"><img src="docs/screenshots/console/extension-edit.webp" alt="Extension" /></a><br /><sub>Extension</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/queue-edit.webp"><img src="docs/screenshots/console/queue-edit.webp" alt="Queue" /></a><br /><sub>Queue</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/ivr-edit.webp"><img src="docs/screenshots/console/ivr-edit.webp" alt="IVR" /></a><br /><sub>IVR</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/trunk-edit.webp"><img src="docs/screenshots/console/trunk-edit.webp" alt="Trunk" /></a><br /><sub>Trunk</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/outbound-edit.webp"><img src="docs/screenshots/console/outbound-edit.webp" alt="Outbound route" /></a><br /><sub>Outbound route</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/time-condition-edit.webp"><img src="docs/screenshots/console/time-condition-edit.webp" alt="Time condition" /></a><br /><sub>Time condition</sub></td>
  </tr>
</table>

### Reports and analysis

The reports are built from the call detail records. The call detail and recorded call pages export to PDF, Excel and CSV.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/cdr.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/cdr.webp" />
          <img src="docs/screenshots/reports/cdr.webp" alt="Call detail records" />
        </picture>
      </a>
      <br /><sub>Call detail records with the recording of each call</sub>
    </td>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/extensions.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/extension-report.webp" />
          <img src="docs/screenshots/reports/extensions.webp" alt="Per-extension report" />
        </picture>
      </a>
      <br /><sub>Per-extension report</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="docs/screenshots/reports/missed.webp">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/missed.webp" />
          <img src="docs/screenshots/reports/missed.webp" alt="Unanswered calls" />
        </picture>
      </a>
      <br /><sub>Unanswered calls</sub>
    </td>
    <td align="center" width="50%"><a href="docs/screenshots/reports/channels.webp"><img src="docs/screenshots/reports/channels.webp" alt="Channel usage" /></a><br /><sub>Channel usage</sub></td>
  </tr>
</table>

Further reports: billing and rates, usage and the Asterisk logs.

### Call recording

Calls are recorded by the recording policy of extensions and routes and are listed on the recorded calls page, with a play button for each call.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/recorded-calls.webp" />
  <img src="docs/screenshots/reports/recorded-calls.webp" alt="Recorded calls" />
</picture>

### Security and maintenance

- **Firewall** and firewall rules, **Fail2Ban** and the list of banned IPs
- **User access report** for tracing sign-ins
- **Weak password detection**
- **Backup and restore**, and **users and groups** with per-group permissions

<details>
<summary>More screenshots: console, panel tools and security</summary>

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/extensions.webp"><img src="docs/screenshots/console/extensions.webp" alt="Extensions" /></a><br /><sub>Extensions</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/queues.webp"><img src="docs/screenshots/console/queues.webp" alt="Queues" /></a><br /><sub>Queues</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/ivr.webp"><img src="docs/screenshots/console/ivr.webp" alt="IVR" /></a><br /><sub>IVR</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/inbound-edit.webp"><img src="docs/screenshots/console/inbound-edit.webp" alt="Inbound route" /></a><br /><sub>Inbound route</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/ring-group-edit.webp"><img src="docs/screenshots/console/ring-group-edit.webp" alt="Ring group" /></a><br /><sub>Ring group</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/conference-edit.webp"><img src="docs/screenshots/console/conference-edit.webp" alt="Conference" /></a><br /><sub>Conference</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/announcement-edit.webp"><img src="docs/screenshots/console/announcement-edit.webp" alt="Announcement" /></a><br /><sub>Announcement</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/voicemail.webp"><img src="docs/screenshots/console/voicemail.webp" alt="Voicemail" /></a><br /><sub>Voicemail</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/console/feature-codes.webp"><img src="docs/screenshots/console/feature-codes.webp" alt="Feature codes" /></a><br /><sub>Feature codes</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/console/call-recording.webp"><img src="docs/screenshots/console/call-recording.webp" alt="Call recording" /></a><br /><sub>Call recording</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/reports/channels.webp"><img src="docs/screenshots/reports/channels.webp" alt="Channel usage" /></a><br /><sub>Channel usage</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/reports/recorded-calls.webp"><img src="docs/screenshots/reports/recorded-calls.webp" alt="Recorded calls" /></a><br /><sub>Recorded calls</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/screenshots/panel/access-audit.webp"><img src="docs/screenshots/panel/access-audit.webp" alt="User access report" /></a><br /><sub>User access report</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/backup.webp"><img src="docs/screenshots/panel/backup.webp" alt="Backup" /></a><br /><sub>Backup and restore</sub></td>
    <td align="center" width="33%"><a href="docs/screenshots/panel/users.webp"><img src="docs/screenshots/panel/users.webp" alt="Users" /></a><br /><sub>Users</sub></td>
  </tr>
</table>

</details>

<a name="en-requirements"></a>

## Requirements

- A **fresh server** with **Rocky Linux 8.10 Minimal** on **x86_64**. The installer accepts exactly this version.
- **root** access and an **interactive terminal** (the server console or SSH).
- **Internet access** from the server to GitHub and the package repositories.
- **A server that already has a PBX is refused.** The installer checks for existing data and stops when it finds any.

> **Note:** the installer disables SELinux and firewalld. Prepare firewall rules for your own network outside this installation.

The recorded tests of this revision ran on a virtual machine with 4 virtual CPUs and 6 GiB of memory. The documentation does not define a minimum hardware requirement.

<a name="en-install"></a>

## Install guide

### Step 1: prepare the server

Install Rocky Linux 8.10 Minimal and make sure the server reaches the Internet. Open an interactive terminal; the command is refused by non-interactive tools.

### Step 2: run the installer

```bash
curl -fsSL -o install-mytellpbx.sh https://github.com/mytel-one/mytelPBX/releases/download/v7.7.0-r9.7/install-mytellpbx.sh && bash install-mytellpbx.sh
```

The script is downloaded to a file first and then run. The bundle is checked before the native installer starts.

### Step 3: set the passwords

The installer asks for two passwords and a confirmation of each:

1. The **root** password of the database
2. The **admin** password of the web panel

Passwords are visible while you type them. ASCII letters and digits and the characters `. @ = _ ! -` are accepted. If the confirmation differs, the installer asks again.

> **To hide the passwords while typing**, run the script like this:

```bash
MYTEL_HIDE_PASSWORDS=1 bash install-mytellpbx.sh
```

### Step 4: choose the SIP driver

The installer asks which driver owns the primary SIP port. **PJSIP** is the default and Enter accepts it. Choose **SIP** if your phones need the legacy interface; the desk gives its extensions browser calls as well.

### Step 5: wait for the installation

The installation runs in nine automatic stages: downloading and installing the required packages, installing **Asterisk 20** and the Community Realtime Block List, applying the passwords and the selected driver, installing the MytelPBX layer and **MytelDesk 1.3.0**, the final Desk health check and an automatic reboot.

The terminal shows the elapsed time and the stage every 30 seconds. In the recorded tests the published command took about 35 minutes; the time depends on the network and the server.

> **If a stage fails**, the installation and the reboot stop, and the path of the private folder with the log is printed. See [Troubleshooting](#en-troubleshooting).

### Step 6: sign in

After the reboot, open the address below and sign in as `admin` with the password from step 3:

```text
https://<server-ip>/
```

The default certificate is self-signed, so the browser warns once. Prepare a valid certificate for operational use.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark/login.webp" />
  <img src="docs/screenshots/panel/login.webp" alt="MytelPBX sign-in page" width="49%" />
</picture>
<img src="docs/screenshots/desk/login.webp" alt="Operator desk sign-in" width="49%" />

<a name="en-after"></a>

## After install

- **The operator desk** is at `https://<server-ip>/MytellDesk/`. The **panel account** option signs in with an authorized panel account.
- **The independent Desk administrator** has its own initial password that only root can read:

```bash
cat /etc/myteldesk/initial-admin.txt
```

- **Public Desk address:** to serve the desk under a fixed name, pass it at installation. The option issues no certificate and creates no trunk:

```bash
MYTELL_DESK_PUBLIC_URL=https://pbx.example.com bash install-mytellpbx.sh
```

### Checklist

1. Create the **extensions** and hand each password to its user.
2. Configure a **trunk** and the **inbound and outbound routes**, then press **Apply Config**.
3. **Give the admin user an extension** (System, Users, edit user, extension). Without one, the report pages show a "pick an extension" notice.
4. Set the **call recording policy** on extensions or routes.
5. Prepare **firewall rules** for your network topology and restrict access.
6. Prepare a **valid TLS certificate** for the target environment.

### Console notes

- The technical console is left-to-right, with English labels and Persian sub-labels.
- Outbound route names and system recording names accept ASCII letters, digits, `-` and `_` only. Use the description fields for Persian text; queue, IVR, announcement and time condition names accept Persian.
- After each change in the console, press the red **Apply Config** button.

### Ports

| Port | Use |
| --- | --- |
| 22 (TCP) | SSH administration |
| 80 and 443 (TCP) | Web panel and desk |
| 5060 (TCP and UDP) and 5061 (TCP) | SIP signaling |
| 10000 to 20000 (UDP) | RTP audio |

This list is for network planning; the installer writes no firewall rules itself.

<a name="en-troubleshooting"></a>

## Troubleshooting

**Check the services**

```bash
systemctl status httpd mariadb asterisk myteldesk
myteldesk doctor
```

**Installation log:** in the private folder that the installer prints at the start:

```text
/var/tmp/mytelpbx-native.XXXXXXXX/netinstall.log
```

**Check the repositories before installing**

```bash
sudo bash install-mytellpbx.sh --check-repositories
```

**`Existing PBX data found`:** the installer refuses to run on a server that already holds telephony data. This installation is for a fresh server and is not an upgrade path for a running PBX. Do not delete existing data to get past this check.

**Hash or file mismatch:** keep the downloaded files and compare them with the `SHA256SUMS` list of the release.

**Desk health check fails:** read the output of `myteldesk doctor`. Online setup takes the Desk package from its own pinned release.

<a name="en-limits"></a>

## Known limits

- **Fresh installs only:** installation on a freshly installed operating system is the only supported path. A rerun on an installed server is refused.
- **SELinux and firewalld** are disabled by the base installer.
- **PHP 7.4** is used; its upstream support has ended.
- **The self-signed certificate** needs explicit trust.
- **Technical identifiers** of packages, services and the database keep their `issabel` names for compatibility; the visible brand is MytelPBX and Mytel.one.
- **The web panel is Persian only** and has no language selector. The technical console has English labels with Persian sub-labels, and the desk has six languages.
- **Not verified in revision 9.6:** a real browser call, two-way audio, calls over a trunk and physical hardware were not exercised on the test server of this revision. Test them in your own environment before operational use.
- **The ISO image** is built separately and is not published in this repository.

## License

The code in this repository is released under the **GNU General Public License version 2**. MytelPBX is built on [Issabel](https://www.issabel.org/) and [Asterisk](https://www.asterisk.org/); its interface uses [Tabler](https://tabler.io/) and the [Vazirmatn](https://github.com/rastikerdar/vazirmatn) font. The full list of components and licenses is in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Documentation

- [Installation guide (English)](docs/INSTALL.en.md) · [راهنمای نصب فارسی](docs/INSTALL.fa.md)
- [Desk and speech analysis guide (Persian)](docs/MYTELDESK_INSTALL_FA.md)
- [Revision 9.6 record and test results](docs/releases/7.7.0/revision-9-6.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [MytelDesk repository](https://github.com/mytel-one/MytelDesk)

**Website:** [mytel.one](https://mytel.one) · **Releases:** [Releases](https://github.com/mytel-one/mytelPBX/releases)

</div>
