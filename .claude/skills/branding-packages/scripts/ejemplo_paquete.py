"""Configuración de ejemplo, la de antibot. Se copia y se cambian los datos.

    python ejemplo_paquete.py <carpeta-del-repositorio>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plantilla_paquete as kit

SALIDA = sys.argv[1] if len(sys.argv) > 1 else "."
PAQ = "abitechdev/antibot-laravel"
REPO = "abitech-dev/abitech-antibot-laravel"

kit.diagrama(
    SALIDA,
    "Cómo valida AntiBot un formulario",
    "El formulario envía el token, AntiBot lo verifica con el proveedor y la solicitud sigue al "
    "controlador o se rechaza con 422 o 403.",
    (0, 112, 960, 296),
    [
        (40, 152, 180, 96, "Formulario", "token del widget", "fuente"),
        (320, 136, 240, 128, "AntiBot", PAQ, "foco"),
        (680, 136, 240, 128, "Proveedor", "Turnstile o reCAPTCHA", "externo"),
        (340, 320, 200, 64, "Tu controlador", "solo si pasa", "fuente"),
    ],
    [
        (220, 176, 320, 176, "acento"),
        (320, 224, 220, 224, "punteada"),
        (560, 176, 680, 176, "linea"),
        (680, 224, 560, 224, "punteada"),
        (440, 264, 440, 320, "acento"),
    ],
    [(270, 162, "TOKEN"), (270, 210, "422 O 403"), (620, 162, "VERIFICA"), (620, 210, "RESULTADO")],
)
kit.iconos(SALIDA, {"proveedores": "shield-lock", "formas": "stack-2", "accion": "tag",
                    "pruebas": "test-pipe", "mensajes": "file-text", "versiones": "cube"})


def insignias(ci, ci_label, lar_alt, lar_txt, lic_alt, lic_label, ver_alt):
    return [
        f'<a href="https://packagist.org/packages/{PAQ}"><img alt="{ver_alt}" src="https://img.shields.io/packagist/v/{PAQ}?style=flat&color=1c6ccc&label=packagist"></a>',
        f'<a href="https://github.com/{REPO}/actions/workflows/ci.yml"><img alt="{ci}" src="https://img.shields.io/github/actions/workflow/status/{REPO}/ci.yml?branch=main&style=flat&label={ci_label}"></a>',
        f'<img alt="{lar_alt}" src="https://img.shields.io/badge/laravel-{lar_txt}-ff2d20?style=flat&logo=laravel&logoColor=white">',
        f'<a href="LICENSE"><img alt="{lic_alt}" src="https://img.shields.io/badge/{lic_label}-MIT-2ea043?style=flat"></a>',
    ]


REGLA = """```php
use Abitech\\AntiBot\\Rules\\AntiBotRule;

$request->validate([
    'email' => ['required', 'email'],
    'cf-turnstile-response' => ['required', new AntiBotRule()],
]);
```"""

COMPAT = "| Laravel | PHP |\n| --- | --- |\n| 13 | 8.3 |\n| 12 | 8.2 |\n| 11 | 8.2 |\n| 10 | 8.1 |\n| 9 | 8.0 |\n| 8 | 7.3 |"

ES = {
    "logo_alt": "AntiBot para Laravel", "titulo": "AntiBot Laravel",
    "desc": "Protege los formularios de Laravel contra bots con Turnstile o reCAPTCHA desde una sola regla de validación",
    "insignias": insignias("Integración continua", "integraci%C3%B3n%20continua", "Laravel 8 a 13", "8%20a%2013",
                           "Licencia MIT", "licencia", "Versión en Packagist"),
    "nav": '<a href="#inicio-rápido">Inicio rápido</a> &nbsp;|&nbsp;\n  <a href="#uso">Uso</a> &nbsp;|&nbsp;\n  <a href="#documentación">Documentación</a> &nbsp;|&nbsp;\n  <a href="README.en.md">English</a>',
    "diag_alt": "El formulario envía el token, AntiBot lo verifica con el proveedor y la solicitud sigue al controlador o se rechaza con 422 o 403",
    "intro": "Los formularios públicos, como el registro, el inicio de sesión o el de\ncontacto, reciben envíos de bots. AntiBot valida en el servidor el token de\nCloudflare Turnstile o Google reCAPTCHA, y cambiar de proveedor es cambiar una\nvariable de entorno.",
    "h_que": "Qué resuelve",
    "tarjetas": [
        ("proveedores", "Proveedores", "Una regla, tres proveedores", "Turnstile, reCAPTCHA v2 y v3 se validan igual, con `new AntiBotRule()`."),
        ("formas", "Formas de uso", "Regla, middleware o fachada", "Se usa donde encaja mejor, sin repetir código en cada formulario."),
        ("accion", "Acción y puntaje", "Acción y puntaje", "Comprueba la acción del token y el puntaje mínimo de reCAPTCHA v3."),
        ("pruebas", "Pruebas", "Fácil de probar", "`ANTIBOT_ENABLED=false` apaga la verificación en local y en las pruebas."),
        ("mensajes", "Mensajes", "Mensajes en español", "Los errores llegan traducidos y sus textos se pueden publicar para cambiarlos."),
        ("versiones", "Versiones", "De Laravel 8 a 13", "La integración continua prueba cada versión con su PHP mínimo."),
    ],
    "h_inicio": "Inicio rápido",
    "inicio": f"```bash\ncomposer require {PAQ}\n```\n\n```env\nANTIBOT_DEFAULT=turnstile\nTURNSTILE_SECRET=tu-clave-secreta\n```\n\n{REGLA}\n\nSi el token no es válido, Laravel devuelve el error de validación como con\ncualquier otra regla.",
    "h_uso": "Uso",
    "uso": "| Proveedor | `ANTIBOT_DEFAULT` | Comprueba |\n| --- | --- | --- |\n| Cloudflare Turnstile | `turnstile` | Token y acción |\n| reCAPTCHA v2 | `recaptcha_v2` | Token |\n| reCAPTCHA v3 | `recaptcha_v3` | Token, acción y puntaje |\n\nEl middleware protege una ruta completa y responde 403 si el token no es\nválido:\n\n```php\nRoute::post('/contacto', ContactoController::class)->middleware('antibot');\n```\n\nLa fachada deja decidir en el código, también con una acción esperada:\n\n```php\n$resultado = AntiBot::verify($token, $request->ip(), 'login');\n```",
    "h_compat": "Compatibilidad",
    "compat": COMPAT,
    "h_docs": "Documentación",
    "docs": "| Quiero… | Documento |\n| --- | --- |\n| Instalarlo paso a paso | [1-installation.md](docs/1-installation.md) |\n| Ver todas las variables | [2-configuration.md](docs/2-configuration.md) |\n| Usar la regla, el middleware o la fachada | [3-usage.md](docs/3-usage.md) |\n| Exigir acciones o cambiar de proveedor | [4-advanced.md](docs/4-advanced.md) |\n| Saber por qué se publica así | [ADR 0001](docs/decisiones/0001-ramas-y-publicacion.md) |\n| Ver los cambios por versión | [CHANGELOG.md](CHANGELOG.md) |",
    "h_contrib": "Contribuir",
    "contrib": "Los pasos y lo que revisa la integración continua están en\n[CONTRIBUTING.md](CONTRIBUTING.md). Para reportar una vulnerabilidad, sigue\n[SECURITY.md](SECURITY.md).",
    "h_lic": "Licencia",
    "lic": "Copyright © 2026 ABItech Perú. Licencia MIT, cuyo texto figura en\n[LICENSE](LICENSE).",
}

EN = dict(ES)
EN.update({
    "logo_alt": "AntiBot for Laravel",
    "desc": "Protects Laravel forms from bots with Turnstile or reCAPTCHA through a single validation rule",
    "insignias": insignias("Continuous integration", "continuous%20integration", "Laravel 8 to 13", "8%20to%2013",
                           "MIT license", "license", "Packagist version"),
    "nav": '<a href="#quick-start">Quick start</a> &nbsp;|&nbsp;\n  <a href="#usage">Usage</a> &nbsp;|&nbsp;\n  <a href="#documentation">Documentation</a> &nbsp;|&nbsp;\n  <a href="README.md">Español</a>',
    "diag_alt": "The form sends the token, AntiBot verifies it with the provider and the request reaches the controller or is rejected with 422 or 403",
    "intro": "Public forms, such as sign-up, login or contact, receive bot submissions.\nAntiBot validates the Cloudflare Turnstile or Google reCAPTCHA token on the\nserver, and switching providers means changing one environment variable.",
    "h_que": "What it does",
    "tarjetas": [
        ("proveedores", "Providers", "One rule, three providers", "Turnstile, reCAPTCHA v2 and v3 are validated the same way, with `new AntiBotRule()`."),
        ("formas", "Ways to use it", "Rule, middleware or facade", "Use it where it fits best, without repeating code in every form."),
        ("accion", "Action and score", "Action and score", "Checks the token action and the minimum reCAPTCHA v3 score."),
        ("pruebas", "Tests", "Easy to test", "`ANTIBOT_ENABLED=false` turns verification off locally and in tests."),
        ("mensajes", "Messages", "Translated messages", "Errors come translated and their texts can be published to change them."),
        ("versiones", "Versions", "Laravel 8 to 13", "Continuous integration tests every version with its minimum PHP."),
    ],
    "h_inicio": "Quick start",
    "inicio": f"```bash\ncomposer require {PAQ}\n```\n\n```env\nANTIBOT_DEFAULT=turnstile\nTURNSTILE_SECRET=your-secret-key\n```\n\n{REGLA}\n\nIf the token is not valid, Laravel returns the validation error like any other\nrule.",
    "h_uso": "Usage",
    "uso": "| Provider | `ANTIBOT_DEFAULT` | Checks |\n| --- | --- | --- |\n| Cloudflare Turnstile | `turnstile` | Token and action |\n| reCAPTCHA v2 | `recaptcha_v2` | Token |\n| reCAPTCHA v3 | `recaptcha_v3` | Token, action and score |\n\nThe middleware protects a whole route and answers 403 if the token is not\nvalid:\n\n```php\nRoute::post('/contact', ContactController::class)->middleware('antibot');\n```\n\nThe facade lets the code decide, also with an expected action:\n\n```php\n$result = AntiBot::verify($token, $request->ip(), 'login');\n```",
    "h_compat": "Compatibility",
    "h_docs": "Documentation",
    "docs": "| I want to… | Document (Spanish) |\n| --- | --- |\n| Install it step by step | [1-installation.md](docs/1-installation.md) |\n| See every variable | [2-configuration.md](docs/2-configuration.md) |\n| Use the rule, middleware or facade | [3-usage.md](docs/3-usage.md) |\n| Require actions or switch providers | [4-advanced.md](docs/4-advanced.md) |\n| Know why it is released this way | [ADR 0001](docs/decisiones/0001-ramas-y-publicacion.md) (Spanish) |\n| See changes by version | [CHANGELOG.md](CHANGELOG.md) |",
    "h_contrib": "Contributing",
    "contrib": "The steps and what continuous integration checks are in\n[CONTRIBUTING.md](CONTRIBUTING.md). To report a vulnerability, follow\n[SECURITY.md](SECURITY.md).",
    "h_lic": "License",
    "lic": "Copyright © 2026 ABItech Perú. MIT license, see [LICENSE](LICENSE).",
})

kit.escribir(SALIDA, "README.md", kit.readme(ES, repositorio=REPO))
kit.escribir(SALIDA, "README.en.md", kit.readme(EN, repositorio=REPO))
print("listo")
