// Cấu hình link tải chính thức cho toàn bộ trang GitHub Pages (index, celebration, mascot).
// KHÔNG tự động redirect mặc định để Marketing URL hiển thị đầy đủ cả Apple App Store & Google Play
// (cùng QR code, Promotional Text, Description, Keywords trên mọi thiết bị desktop/iOS/Android).
// Chỉ redirect khi URL có tham số tường minh: ?go=ios, ?go=play, hoặc ?redirect=1 (trên mobile).
window.OLYMPUS_STORE = (function () {
  var ANDROID_PACKAGE = "com.ligerstudio.olympus.ludo";
  var PLAY_URL = "https://play.google.com/store/apps/details?id=" + ANDROID_PACKAGE;
  var IOS_APP_ID = "6846091777";
  var IOS_URL = IOS_APP_ID
    ? ("https://apps.apple.com/app/id" + IOS_APP_ID)
    : "https://apps.apple.com/search?term=Olympus%20Ludo";

  var ua = navigator.userAgent || "";
  var isIOS = /iPad|iPhone|iPod/i.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var isAndroid = /Android/i.test(ua);
  var isBot = /facebookexternalhit|Facebot|Twitterbot|Zalo|Slackbot|Discordbot|TelegramBot|WhatsApp|LinkedInBot|Googlebot|bingbot|Applebot/i.test(ua);
  var params = new URLSearchParams(window.location.search);
  var goParam = (params.get("go") || "").toLowerCase();
  var explicitRedirect = params.get("redirect") === "1" || goParam === "store" || goParam === "play" || goParam === "ios";

  if (!isBot && explicitRedirect) {
    if (goParam === "ios") {
      window.location.replace(IOS_URL);
    } else if (goParam === "play") {
      window.location.replace(PLAY_URL);
    } else if (isIOS && IOS_APP_ID) {
      window.location.replace(IOS_URL);
    } else if (isAndroid) {
      window.location.replace(PLAY_URL);
    }
    // Desktop stays on the landing page so users can choose Google Play or Apple App Store / scan QR.
  }

  return {
    androidPackage: ANDROID_PACKAGE,
    iosAppId: IOS_APP_ID,
    playUrl: PLAY_URL,
    iosUrl: IOS_URL,
    hasIosAppId: Boolean(IOS_APP_ID),
    isIOS: isIOS,
    isAndroid: isAndroid
  };
})();
