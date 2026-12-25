/*
 * AGT theme loader (AGT Web Application Specification, UI-2).
 * Copy this file unmodified to public/theme.js and load it as the first script in the <head> of index.html and
 * admin.html, without async, defer or type="module":
 *   <script src="/theme.js" data-settings-key="agt_<app_snake>_settings"></script>
 * Before the first paint it reads `theme` from the app's settings object in localStorage and sets data-theme on
 * <html> to "auto", "dark" or "light", so the page never flashes the other theme. It reads nothing else and sends
 * nothing. Source: agtdarkshadow04/agt_webapp_specification, assets/js/theme.js.
 */
(function () {
  var theme = 'auto';
  try {
    var script = document.currentScript;
    var key = script && script.getAttribute('data-settings-key');
    var settings = key ? JSON.parse(window.localStorage.getItem(key) || 'null') : null;
    if (settings && (settings.theme === 'dark' || settings.theme === 'light')) {
      theme = settings.theme;
    }
  } catch (error) {
    // Storage blocked or invalid JSON: keep the automatic theme (FE-3).
  }
  document.documentElement.setAttribute('data-theme', theme);
})();
