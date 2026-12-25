/*
 * AGT theme loader (AGT Web Application Specification, UI-2).
 * Copy this file unmodified to public/theme.js and load it as the first script in the <head>, without async, defer
 * or type="module". In index.html and admin.html it reads `theme` from the app's settings object in localStorage:
 *   <script src="/theme.js" data-settings-key="agt_<app_snake>_settings"></script>
 * In embed.html (EMB-1) it reads the `theme` query option instead and never touches storage; data-theme-map maps
 * an app's own values to a theme, as space-separated value=theme pairs:
 *   <script src="/theme.js" data-query-option="theme" data-theme-map="transparent=dark"></script>
 * Before the first paint it sets data-theme on <html> to "auto", "dark" or "light", so the page never flashes the
 * other theme. It reads nothing else and sends nothing. Source: agtdarkshadow04/agt_webapp_specification,
 * assets/js/theme.js.
 */
(function () {
  var themes = { auto: 'auto', dark: 'dark', light: 'light' };
  var theme = 'auto';
  try {
    var script = document.currentScript;
    var option = script && script.getAttribute('data-query-option');
    var key = script && script.getAttribute('data-settings-key');
    var value = null;
    if (option) {
      value = new URLSearchParams(window.location.search).get(option);
      var pairs = (script.getAttribute('data-theme-map') || '').split(/\s+/);
      for (var i = 0; i < pairs.length; i += 1) {
        var pair = pairs[i].split('=');
        if (pair.length === 2 && pair[0] === value && themes.hasOwnProperty(pair[1])) {
          value = pair[1];
        }
      }
    } else if (key) {
      var settings = JSON.parse(window.localStorage.getItem(key) || 'null');
      value = settings && settings.theme;
    }
    if (typeof value === 'string' && themes.hasOwnProperty(value)) {
      theme = themes[value];
    }
  } catch (error) {
    // Storage blocked or invalid JSON: keep the automatic theme (FE-3).
  }
  document.documentElement.setAttribute('data-theme', theme);
})();
