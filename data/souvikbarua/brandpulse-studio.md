# SouvikBarua/brandpulse-studio

## Resumen

BrandPulse Studio no es un modelo de lenguaje, sino una aplicación web independiente ("standalone AI Employer Branding Engine") empaquetada como Space de Docker en Hugging Face. Desarrollada por el usuario SouvikBarua, su objetivo es automatizar la creación de contenido de marca empleadora: carruseles de LinkedIn en PDF, publicaciones de hitos de personal, transformación de fotos de eventos en historias con marca, calendarios editoriales de 30 días, reescritura de mensajes para programas de embajadores y un copiloto de reseñas para Glassdoor y AmbitionBox.

La aplicación no incluye pesos ni arquitectura de red neuronal propia: se apoya en APIs externas de terceros (Groq, Cloudflare, Gemini, Mistral, OpenRouter) cuyas claves se configuran como secretos de entorno. El repositorio no publica parámetros, contexto, tipos de cuantización ni licencia, y el pipeline de Hugging Face figura como no disponible. Su relevancia es operativa más que técnica: ofrece un despliegue Docker con puerto 7860 pensado para ejecutarse a coste cero en Hugging Face Spaces o en un servicio web de Render, separado del límite de 750 horas mensuales de este último.

Los datos disponibles sobre el artefacto son mínimos (0 descargas, 0 likes, sin etiquetas de idioma ni licencia declarada), por lo que esta ficha documenta la aplicación tal como la describe su model card y marca explícitamente como no disponible todo lo que el autor no especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación web (SDK Docker, puerto 7860); no es un modelo neuronal propio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de las APIs externas configuradas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no publica pesos; se distribuye como imagen Docker) |

## Arquitectura y entrenamiento

BrandPulse Studio se distribuye como aplicación Docker con `app_port: 7860`, configurada mediante metadatos de Space (`sdk: docker`). No se describe ninguna arquitectura de modelo, dataset de entrenamiento, proceso de RLHF/DPO ni innovación técnica de inferencia: la aplicación actúa como capa de orquestación que invoca proveedores externos de IA generativa (Groq, Cloudflare, Gemini y, opcionalmente, Mistral y OpenRouter) y servicios de publicación como LinkedIn y Microsoft Teams.

La configuración se realiza exclusivamente mediante secretos de entorno: `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`, `APP_BASE_URL`, `SESSION_SECRET`, `GROQ_API_KEY`, `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN` y `GEMINI_API_KEY`, con `MISTRAL_API_KEY` y `OPENROUTER_API_KEY` como opcionales. Para la integración con LinkedIn es necesario registrar la URL de callback `https://<your-live-url>/auth/linkedin/callback` en la pestaña Auth de LinkedIn Developers. No se detalla el framework web, la base de datos ni el mecanismo de sesión más allá del uso de `SESSION_SECRET`.

## Capacidades

- Generación de carruseles de LinkedIn en PDF con 4 a 7 diapositivas y publicación directa como documento en LinkedIn.
- Fábrica de publicaciones de reconocimiento de personas e hitos: bienvenidas, aniversarios, promociones, premios y despedidas, con envío a Microsoft Teams.
- Transformación de fotos de eventos en historias mediante visión artificial y enmarcado de fotografía con marca.
- Generación de calendarios de marca empleadora de 30 días con un plan de 12 publicaciones y exportación a CSV de Excel.
- Programa de embajadores de empleados con reescritura en tres voces, enlaces de equipo compartibles y función "Rewrite in My Voice".
- Copiloto de reseñas para Glassdoor y AmbitionBox.
- Integración con APIs externas de IA generativa (Groq, Cloudflare, Gemini, Mistral, OpenRouter) para las tareas de generación de texto y visión.

## Casos de uso

- Gestión de comunicación interna de marca empleadora: el módulo de hitos permite generar automáticamente publicaciones de bienvenida, aniversario, promoción, premio y despedida a partir de eventos de personal, y distribuirlas por Microsoft Teams, reduciendo el trabajo manual del equipo de RR. HH.
- Reclutamiento y employer branding en LinkedIn: el constructor de carruseles produce PDF de 4 a 7 diapositivas y los publica directamente como documento en LinkedIn, lo que sirve para campañas de captación de talento sin salir de la aplicación.
- Comunicación de eventos corporativos: el módulo de foto-a-historia usa visión artificial para convertir fotografías de eventos en piezas con marca, útil para ferias de empleo, jornadas de puertas abiertas o celebraciones internas.
- Planificación editorial mensual: el calendario de 30 días con 12 publicaciones y exportación a CSV permite al equipo de comunicación programar contenido en herramientas externas o revisarlo en hoja de cálculo.
- Programas de embajadores y advocacy: la función de reescritura en tres voces y "Rewrite in My Voice" facilita que empleados adapten mensajes corporativos a su tono personal y los compartan mediante enlaces de equipo.
- Gestión de reputación en portales de empleo: el copiloto de reseñas asiste en la redacción de respuestas a valoraciones en Glassdoor y AmbitionBox, un caso frecuente en equipos de RR. HH sin dedicación exclusiva.
- Despliegue de bajo coste en entornos de pruebas: al ejecutarse como Space Docker en el puerto 7860 o como servicio web de Render, permite validar el flujo completo de publicación sin infraestructura propia, siempre que se aporten las claves de API de los proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la aplicación no ejecuta pesos propios y delega la inferencia en APIs externas.
- GPU recomendadas: no disponible; no se requiere GPU local para el contenedor.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: Hugging Face Spaces con SDK Docker (puerto 7860) o servicio web dedicado en Render; el autor indica que el despliegue en Spaces queda separado del límite de 750 horas mensuales de Render.
- Latencia y throughput estimados: no disponible; dependen de los proveedores externos configurados (Groq, Cloudflare, Gemini, Mistral, OpenRouter) y de las llamadas a las APIs de LinkedIn y Microsoft Teams.
- Requisitos de configuración: secretos de entorno para LinkedIn, sesión y al menos un proveedor de IA; registro de la URL de callback de LinkedIn.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o aplicaciones comparables de la misma categoría, y el artefacto no publica parámetros, contexto ni licencia que permitan una comparación técnica con alternativas.

## Limitaciones y advertencias

- El repositorio no declara licencia, por lo que no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- No publica pesos, arquitectura ni datos de entrenamiento: el rendimiento real depende íntegramente de los proveedores de IA externos configurados y de sus límites de cuota.
- Requiere credenciales de terceros (LinkedIn, Groq, Cloudflare, Gemini y, opcionalmente, Mistral y OpenRouter); la exposición de estas claves y del `SESSION_SECRET` debe gestionarse con cuidado en el entorno de despliegue.
- La integración con LinkedIn exige registrar una URL de callback concreta; un cambio de dominio o de URL del Space rompe la autenticación hasta actualizar la configuración.
- El envío a Microsoft Teams y la publicación en LinkedIn dependen de permisos y políticas de esas plataformas, que pueden cambiar y afectar al funcionamiento.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática más allá de lo que ofrezcan los modelos subyacentes de cada proveedor.
- El proyecto registra 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues públicos que permitan evaluar su madurez.
- La model card incluye emojis y metadatos de Space que no aportan información técnica verificable sobre el comportamiento del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/SouvikBarua/brandpulse-studio
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
