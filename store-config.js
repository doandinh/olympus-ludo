// Cấu hình link tải chính thức cho toàn bộ trang GitHub Pages (index, celebration, mascot).
// Sau khi tạo app trên App Store Connect, chỉ cần điền numeric App Store ID vào IOS_APP_ID bên dưới (VD: "6740000000").
window.OLYMPUS_STORE = (function () {
  var ANDROID_PACKAGE = "com.ligerstudio.olympus.ludo";
  var PLAY_URL = "https://play.google.com/store/apps/details?id=" + ANDROID_PACKAGE;
  var IOS_APP_ID = "6846091777";
  var IOS_URL = IOS_APP_ID
    ? ("https://apps.apple.com/app/id" + IOS_APP_ID)
    : "https://apps.apple.com/search?term=Olympus%20Ludo";

  var ua = navigator.userAgent || "";
  var isIOS = /iPad|iPhone|iPod/i.test(ua);
  var isBot = /facebookexternalhit|Facebot|Twitterbot|Zalo|Slackbot|Discordbot|TelegramBot|WhatsApp|LinkedInBot|Googlebot|bingbot/i.test(ua);
  var params = new URLSearchParams(window.location.search);
  var stayPreview = params.get("preview") === "1" || params.get("noredirect") === "1";

  var autoTarget = (isIOS && IOS_APP_ID) ? IOS_URL : PLAY_URL;

  if (!isBot && !stayPreview) {
    window.location.replace(autoTarget);
  }

  return {
    playUrl: PLAY_URL,
    iosUrl: IOS_URL,
    hasIosAppId: Boolean(IOS_APP_ID),
    isIOS: isIOS
  };
})();
