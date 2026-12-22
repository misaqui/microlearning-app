{{flutter_js}}
{{flutter_build_config}}

(function () {
  'use strict';
  var startup = window.__microlearningStartup;
  // Service-worker access can throw synchronously on restricted Safari modes.
  // Cleanup is optional and must never prevent the Flutter engine from loading.
  try {
    if ('serviceWorker' in navigator && navigator.serviceWorker.getRegistrations) {
      navigator.serviceWorker.getRegistrations()
        .then(function (registrations) {
          registrations.forEach(function (registration) {
            try {
              if (new URL(registration.scope).origin === window.location.origin) {
                registration.unregister().catch(function () {});
              }
            } catch (_) {
              // Invalid registrations must not prevent startup.
            }
          });
        })
        .catch(function () {});
    }
  } catch (_) {
    // Continue loading even when browser privacy settings block access.
  }
  try {
    _flutter.loader.load({
      onEntrypointLoaded: async function (engineInitializer) {
        try {
          startup.stage('Iniciando la aplicación…');
          var appRunner = await engineInitializer.initializeEngine();
          startup.stage('Abriendo tus lecturas…');
          await appRunner.runApp();
          startup.stage('Esperando a que se muestre la aplicación…');
        } catch (_) {
          startup.fail();
        }
      }
    });
  } catch (_) {
    startup.fail();
  }
}());
