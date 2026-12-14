# Parvez113/otp-work-hub-src

## Resumen

`Parvez113/otp-work-hub-src` no es un modelo de inteligencia artificial, sino un repositorio de código fuente publicado en Hugging Face bajo la etiqueta de licencia MIT. Su contenido es una plataforma web completa de recepción de SMS OTP (One-Time Password) con paneles de administración y de usuario, sistema de API REST, verificación por correo electrónico y dos asistentes de IA integrados como funcionalidad de la propia aplicación.

El repositorio se presenta con el SDK `static` de Hugging Face Spaces, lo que indica que está pensado para desplegarse como aplicación web y no como pesos de un modelo. La model card describe el stack técnico (Next.js 16, TypeScript, Prisma con SQLite, Tailwind CSS y shadcn/ui) y menciona de forma genérica el uso de `z-ai-web-dev-sdk` para los asistentes de IA, sin especificar qué modelo subyacente se emplea ni aportar pesos, arquitectura o datos de entrenamiento.

La relevancia de esta ficha es, por tanto, documentar con rigor que el artefacto no cumple los criterios de un modelo de IA evaluable: no hay parámetros, no hay contexto, no hay benchmarks ni información de entrenamiento. Cualquier uso en producción debería tratarse como una auditoría de software, no como una evaluación de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una aplicación web Next.js, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código fuente y un archivo `otp-work-hub.zip`) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de modelo ni sobre entrenamiento. El repositorio contiene el código de una aplicación web con las siguientes piezas declaradas en la model card: frontend en Next.js 16 con TypeScript, Tailwind CSS y shadcn/ui; persistencia mediante Prisma ORM sobre SQLite; autenticación con Bearer token y cabecera `X-API-Key`; verificación por correo con Gmail SMTP; y una capa de asistentes de IA que delega en `z-ai-web-dev-sdk`.

No se documenta qué modelo sirve a esos asistentes, ni si se ejecuta en local o en remoto, ni qué versión, tamaño o contexto tiene. Tampoco se describen datos de entrenamiento, ajuste fino, RLHF o DPO, porque no existe un proceso de entrenamiento asociado al repositorio.

## Capacidades

Las capacidades descritas pertenecen a la aplicación, no a un modelo:

- Panel de administración con 11 pestañas (analíticas, pool de rangos, pool de números, paneles, entre otras).
- Panel de usuario con 9 pestañas (dashboard, obtención de número, consola en vivo, monedero, claves API, entre otras).
- Asistente de IA para administración, con conocimiento acotado al panel.
- Asistente de IA para usuario en modo estricto, limitado a los datos de la propia cuenta.
- Sistema de API de reinicio para desarrolladores con hasta 5 claves, regeneración y revocación, y límite de 240 peticiones por hora por clave.
- Verificación de correo electrónico mediante Gmail SMTP.
- Cuatro paneles SMS preconfigurados (Bolt, Core, Kazi, Sniper).
- API REST con autenticación Bearer y `X-API-Key`.
- Borrado masivo en el pool de números y botón de prueba de proveedor.
- Binarios OpenSSL incluidos (1.1.x, 3.0.x y ARM).
- Base de datos pre-sembrada con administrador, cuatro paneles y usuarios de demostración.

## Casos de uso

- Despliegue de una plataforma de recepción de SMS OTP en un VPS: la model card incluye un script `vps-autodeploy.sh` para Ubuntu/Debian que automatiza la instalación en un servidor de bajo coste, adecuado para pruebas internas.
- Ejecución local en Android mediante Termux: el script `termux-setup.sh` permite levantar la aplicación en un teléfono y acceder en `http://localhost:3000`, útil para desarrollo sin infraestructura.
- Despliegue en hosting compartido con cPanel: el archivo `otp-work-hub.zip` se sube y se configura como aplicación Node.js con punto de entrada `app.js`.
- Gestión de pools de números y rangos desde el panel de administración: las 11 pestañas permiten administrar inventario de números, precios OTP y saldos de usuarios.
- Automatización de flujos de verificación mediante la API REST: las claves con `X-API-Key` y el límite de 240 peticiones por hora permiten integrar la recepción de OTP en pipelines propios.
- Asistencia operativa interna con los asistentes de IA: el asistente de administración consulta conocimiento del panel y el de usuario responde solo con datos de la cuenta, lo que reduce la exposición de información entre cuentas.
- Auditoría de seguridad de software: al ser código fuente con licencia MIT, puede revisarse para evaluar prácticas de autenticación, manejo de secretos y exposición de credenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo que inferir).
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: Termux en Android, VPS Ubuntu/Debian con `vps-autodeploy.sh`, o cPanel con aplicación Node.js (punto de entrada `app.js`).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,1 GB según los metadatos de Hugging Face.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existe una categoría de modelos comparables. Como referencia de software, podría compararse con otras aplicaciones de recepción de SMS OTP, pero no se dispone de datos de rendimiento ni de métricas objetivas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, arquitectura, contexto ni benchmarks que evaluar.
- La model card publica credenciales de administrador por defecto (correo y contraseña en texto plano). Deben rotarse antes de cualquier despliegue y no deben reutilizarse.
- La aplicación gestiona números de teléfono y códigos OTP, datos sensibles; el uso en producción exige revisar el cumplimiento legal aplicable y la política de los proveedores SMS.
- Los asistentes de IA dependen de `z-ai-web-dev-sdk`, cuyo modelo subyacente no se especifica; no es posible evaluar su precisión, sesgos ni riesgo de alucinación.
- La licencia MIT permite uso comercial, pero no exime de responsabilidad sobre el tratamiento de datos personales.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción ni mantenimiento verificable.
- La fecha de creación indicada (2026) y el resto de metadatos deben contrastarse antes de confiar en la integridad del artefacto.
- No se declaran idiomas soportados ni pipeline; la documentación está en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Parvez113/otp-work-hub-src
- Script de instalación en Termux: https://huggingface.co/Parvez113/otp-work-hub-src/resolve/main/termux-setup.sh
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
