# Earfox — Privacy Policy / 隐私政策

> Technical claims in this policy are verified against the app manifest (2026-12-17).

---

## English

**Earfox — private voice recording and on-device transcription.**
Policy effective date: December 17, 2026 · App version: 0.2.0

### The short version

Earfox has **no network permission**. The app is physically incapable of sending your recordings, transcriptions, or any other content to us or to anyone else. We do not have a server for Earfox, we do not have accounts, and we do not collect analytics.

### What we collect

**Nothing.** Earfox does not collect, transmit, sell, or share any personal data, usage data, or content.

This is enforceable and checkable, not just a promise: the app's Android manifest does not declare the `INTERNET` permission, and it explicitly removes the `ACCESS_NETWORK_STATE` permission that one of our libraries would otherwise add. You can verify this yourself on your phone (app info → permissions) or by inspecting the installed package.

### Where your data lives

All content stays on your device, in the app's private storage:

- Recordings (Opus-encoded audio) and their transcriptions are stored only on your phone.
- Speech recognition runs entirely on your device using an on-device model bundled with the app.
- Android's built-in backup and device-to-device transfer are **disabled** for Earfox (`allowBackup=false`), so your data is not silently copied elsewhere by the system.
- **The only way your content leaves your phone is if you choose it**: Settings → "Export all data" creates a ZIP file (audio + Markdown + metadata) that is saved wherever you select through Android's file picker. That file is yours; we never see it.
- **Moving to a new phone**: export with the above on the old phone, then on the new phone use Settings → "Import from a Zip" to choose that file. Import restores the recordings, their audio, text and per-segment timestamps. It never overwrites or deletes what is already on the device — recordings you already have are skipped.

### Permissions we request, and why

| Permission | Why |
|---|---|
| Microphone (`RECORD_AUDIO`) | Recording. Core function. |
| Post notifications (`POST_NOTIFICATIONS`) | To show that a recording is in progress, and to tell you when a recording hit the free limit. Android 13+. |
| Foreground service (+ microphone type) | So recording continues while the screen is off or the app is in the background. |
| Google Play Billing (`com.android.vending.BILLING`) | Communication with the Google Play app for the one-time purchase and "restore purchase". This is an on-device inter-process channel to Play, not network access for Earfox. |

No camera, no contacts, no location, no file-system-wide access, no advertising identifier.

### Purchases

Purchases (a one-time unlock, and "restore purchase") are handled **entirely by Google Play**. Google's payment information never reaches us: we only receive a purchase-state boolean from Play ("this Google account owns the unlock") so the app can remove the recording-length limit. We do not see your name, address, card, or receipt.

### Children

Earfox does not collect data of any kind, including children's. It is not directed at children, and it contains no chat, no user-generated content sharing, and no advertising.

### Your rights

Because we never receive any data about you, there is nothing for us to access, correct, export, or delete. Deleting the app removes everything it stores on your device. Under GDPR and CCPA/CPRA: we are not a controller or service provider for any personal data, since no personal data reaches us.

### Changes

If we ever add any network capability or data collection, this policy will be updated **before** that version ships, and the change will be stated plainly at the top.

### Contact

ryz5323801@gmail.com
Developer: <developer name as it appears on Google Play>

---

## 中文

**Earfox —— 私密录音与本机转写。**
政策生效日：<日期> · 应用版本：0.1.0

### 一句话版本

Earfox **没有网络权限**。这个 app 在技术上就无法把你的录音、转写文字或任何内容发送给我们或任何第三方。我们没有为 Earfox 建服务器，没有账号体系，也不做任何统计。

### 我们收集什么

**什么都不收集。** Earfox 不收集、不传输、不出售、不共享任何个人数据、使用数据或内容。

这不是承诺，是你可以自己核查的：app 的 Android 清单里没有声明 `INTERNET` 权限，并且**主动移除**了某个第三方库本会带入的 `ACCESS_NETWORK_STATE` 权限。你可以在手机上（应用信息 → 权限）自行核对。

### 你的数据在哪里

全部内容只存在于你的设备本机私有存储中：

- 录音（Opus 编码音频）与其转写文字只保存在你的手机上。
- 语音识别完全在设备本机完成，模型随 app 一起安装。
- Android 的系统备份与换机迁移对 Earfox **已关闭**（`allowBackup=false`），系统不会把你的数据悄悄复制到别处。
- **内容离开你的手机只有一种方式：你自己选择**。设置页「导出全部数据」会生成一个 zip（音频 + Markdown + 元数据），保存位置由你通过系统文件选择器指定。这个文件属于你，我们永远看不到。
- **换手机**：旧手机按上面导出，新手机在设置页「从 zip 导入」选中那个文件即可。导入会还原录音、音频、文字与每段的时间戳；**不会覆盖或删除**这台手机上已有的内容，已存在的条目会被跳过。

### 我们申请的权限与原因

| 权限 | 原因 |
|---|---|
| 麦克风 | 录音，核心功能。 |
| 通知 | 让你看到"正在录音"，以及录满免费版时长上限时告诉你。Android 13 起需要。 |
| 前台服务（含麦克风类型） | 熄屏或切到后台时录音不中断。 |
| Google Play 计费 | 一次性买断与「恢复购买」需要与 Google Play 通信。这是与 Play 应用之间的本机进程间通道，**不是**给 Earfox 的网络访问能力。 |

不要相机、不要通讯录、不要位置、不要全盘文件访问、不要广告标识符。

### 购买

购买（一次性解锁）与「恢复购买」由 **Google Play 全程处理**。Google 的支付信息不会到达我们：我们只从 Play 收到一个购买状态（"这个 Google 账号已买断"），用来解除录音时长限制。我们看不到你的姓名、地址、卡片或账单。

### 儿童

Earfox 不收集任何数据，包括儿童的数据。它不面向儿童，也没有聊天、内容分享或广告。

### 你的权利

因为我们从不接收关于你的任何数据，所以没有可供我们访问、更正、导出或删除的内容。卸载 app 即清除它在本机保存的全部内容。

### 变更

如果将来我们增加任何联网能力或数据收集，本政策会在该版本发布**之前**更新，并在开头明确说明。

### 联系

<上架前替换为真实邮箱别名>

---

## Play Data Safety 对应申报（照此填表）

| 问题 | 申报 |
|---|---|
| 是否收集或分享用户数据 | **否（No data collected or shared）** |
| 理由 | 无 INTERNET 权限、无账号、无统计/崩溃 SDK、无广告；已在 manifest 与代码层面逐条核实 |
| 数据是否可从上设备删除 | 是（卸载即清除；另提供用户主动导出） |
| 是否加密传输 | 不适用（不传输） |

⚠️ 一致性提醒：Data Safety 表与政策文案必须与实际 APK 一致。本仓库有构建门禁（J1/J2）保证 `INTERNET` 永不出现——**若将来引入任何联网能力，必须先改政策、再改代码，且要重填 Data Safety**。
