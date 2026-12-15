# SZLHOLDINGS/evidence-studio

## Resumen

Evidence Studio es un repositorio de código y documentación publicado por SZLHOLDINGS en Hugging Face, no un modelo de inteligencia artificial. Se trata de un espejo (mirror) de un repositorio de GitHub que implementa un "merge sink" canónico para paquetes holográficos y de recibos (receipts), con un ledger de escritura única y verificación de ancestros mediante hashes SHA-256. El proyecto se describe a sí mismo como "código y documentación, no contiene pesos de modelo".

El componente técnico principal es un servicio HTTP con una API de paquetes (`GET /api/packets`), un ledger público (`GET /api/ledger`) y un endpoint de escritura (`POST /api/merge`) protegido por token Bearer. El servicio está pensado para desplegarse como Space de Docker con hardware `cpu-basic` y puerto 7860. No hay arquitectura de red neuronal, parámetros, contexto ni capacidades de inferencia asociadas.

Su relevancia es limitada para el público objetivo de esta ficha (desarrolladores e investigadores que evalúan modelos): se incluye aquí porque aparece indexado en Hugging Face con etiquetas de modelo, pero su contenido no corresponde a un modelo entrenado. Cualquier uso como modelo de lenguaje, visión o agente sería un error de categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código y documentación; servicio HTTP en Python/Docker) |
| Parámetros totales | No disponible (no contiene pesos de modelo) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (sin pesos; el repositorio contiene código y documentación) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. El repositorio implementa un servicio HTTP con las siguientes piezas: un fichero `space/server.py` que contiene la lista de candidatos a fuente de paquetes y su clase; un fichero `space/hub_spaces.json` generado por `scripts/refresh_hub_spaces.py` a partir del inventario público publicado en `https://a11oy.net/public-inventory.json`; y un ledger en memoria con encadenamiento por `prev_hash` en SHA-256 canónico en minúsculas. El script de refresco valida esquema, organización, número de Spaces y `content_sha256`, y con `--check` devuelve código 1 si el fichero comprometido ya no coincide con el inventario en vivo.

El endpoint `POST /api/merge` exige `Authorization: Bearer` con un token de al menos 32 bytes sin espacios configurado en `EVIDENCE_STUDIO_WRITE_TOKEN`, `Content-Type: application/json`, un único `Content-Length` válido, cuerpo de como máximo 16 KiB y un objeto JSON con campos de tipo string `packet`, `evidence` y `prev_hash` cuando se suministre. Se rechazan claves JSON duplicadas y `Transfer-Encoding: chunked`. Las lecturas del cuerpo tienen un timeout de socket de cinco segundos. El ledger es local al proceso y se pierde al reiniciar; el bloqueo es también local al proceso y no coordina múltiples procesos ni ofrece almacenamiento duradero.

## Capacidades

- Servicio HTTP con endpoints públicos de solo lectura: `GET /api/packets`, `GET /api/ledger` y `/healthz`.
- Endpoint de escritura `POST /api/merge` reservado a un backend de confianza, autenticado mediante token Bearer.
- Verificación de ancestros del ledger mediante `prev_hash` en SHA-256 hexadecimal canónico en minúsculas; un `prev_hash` no vacío debe coincidir exactamente con la cabeza del ledger y se rechaza cualquier espacio en blanco.
- Selección automática de ancestro cuando `prev_hash` falta o es cadena vacía.
- Fallo cerrado (fail-closed) para paquetes desconocidos y para todos los paquetes si el fichero de inventario falta o es inválido.
- Informe de observación de fuentes mediante `sources_observed_at` en `/healthz`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Registro de recibos de integración en un pipeline interno: un backend de confianza envía un paquete conocido a `POST /api/merge` con el `prev_hash` de la cabeza actual del ledger y obtiene un recibo sin firma; es adecuado porque el servicio serializa las escrituras aceptadas sobre la cabeza autoritativa.
- Auditoría de trazabilidad de paquetes: consultar `GET /api/ledger` para verificar la cadena de hashes de escrituras aceptadas; útil en entornos donde el ledger público es aceptable y no se envían datos confidenciales.
- Control de fuentes de paquetes: mantener `space/hub_spaces.json` sincronizado con el inventario público mediante `python scripts/refresh_hub_spaces.py`, y usar `--check` en un job de CI para detectar divergencias sin realizar peticiones de red desde CI.
- Catálogo de solo lectura para una interfaz web: la página pública actúa como catálogo; seleccionar un paquete no crea recibo, lo que evita escrituras accidentales desde el navegador.
- Verificación de liveness en orquestadores: `/healthz` informa de liveness y de `sources_observed_at`, aunque no informa de la configuración del escritor ni de readiness extremo a extremo.
- Pruebas de integración de autenticación: validar que un backend sin token recibe 401 sin lectura del cuerpo y sin apendizado al ledger, y que una configuración ausente o inválida devuelve 503.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: el propio repositorio declara `suggested_hardware: cpu-basic` y `app_port: 7860` para su despliegue como Space de Docker.
- VRAM estimada para inferencia: no aplica (no hay inferencia de modelo).
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina capaz de ejecutar un contenedor Docker con Python; no se especifican mínimos de CPU ni de memoria en la documentación disponible.
- Opciones de despliegue: Space de Docker en Hugging Face, o contenedor Docker propio detrás de un proxy inverso adecuado; la documentación advierte explícitamente de que las cotas de entrada no constituyen un limitador de tasa de producción ni una defensa completa contra denegación de servicio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje ni de visión, por lo que no existen alternativas comparables en la misma categoría de modelo. Como referencia de categoría, podría compararse con otros repositorios de código espejo en Hugging Face, pero la información proporcionada no incluye ninguno.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni ofrece inferencia; etiquetarlo o usarlo como modelo de IA es un error de categoría.
- El ledger es público y legible: no deben enviarse evidencias confidenciales.
- El ledger es local al proceso y se pierde al reiniciar; no hay almacenamiento duradero.
- El bloqueo de concurrencia es local al proceso y no coordina múltiples procesos.
- El recibo devuelto es "UNSIGNED-honest": el servicio no verifica el contenido de la evidencia ni convierte un hash sin firma en una firma.
- El ámbito no clínico no está establecido: el estado clínico figura como UNKNOWN.
- El inventario público no observa Spaces privados (`private_assets: NOT_OBSERVED`), por lo que candidatos privados fallan en cerrado hasta que el inventario los liste.
- La autenticación solo autentica al llamante; no autoriza el contenido ni aporta readiness extremo a extremo (`/healthz` informa de liveness).
- Las cotas de entrada (16 KiB, timeout de socket de cinco segundos, rechazo de chunked y de claves duplicadas) no sustituyen a un limitador de tasa ni a una defensa completa contra denegación de servicio; se recomienda desplegar detrás de un proxy inverso.
- El propio Space independiente `evidence-studio` está ausente del Hub según la documentación, y la fuente no afirma que esté en ejecución.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se han identificado restricciones adicionales en la información disponible.
- El repositorio de Hugging Face es una instantánea tomada el 2026-12-14 y puede estar desactualizado respecto al repositorio de GitHub, que se declara como fuente de verdad.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/evidence-studio
- Repositorio GitHub: https://github.com/szl-holdings/evidence-studio
- Commit espejado: https://github.com/szl-holdings/evidence-studio/commit/e7ac22d4997a425ea69dc6198d5a3b95591534e5
- Organización GitHub: https://github.com/szl-holdings
- Producto: https://a-11-oy.com
- Proof: https://a11oy.net
- Inventario público de Spaces: https://a11oy.net/public-inventory.json
