# puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot

## Resumen

`puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot` es un paquete de despliegue empaquetado por el usuario puggykk que sirve el modelo base `Qwen/Qwen4-35B-A3B-FP8` sobre dos chips NPU RNGD de FuriosaAI en un mismo host, mediante `fbxk`, un servidor HTTP compatible con la API de OpenAI con soporte de streaming. El paquete fija una configuración de motor de petición única (B=1), un solo slot y un límite de contexto de 98.304 tokens (prompt + max_tokens).

Se trata de un MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, cuantizado en FP8 en el modelo base, y redistribuido aquí en un contenedor propio (`.fbxk`) con caché de compilación específica del SDK de FuriosaAI. El repositorio ocupa 112,2 GB y el archivo de paquete 56,1 GB; en el primer uso el servidor descarga además 22,8 GB de ficheros originales del modelo base.

Su relevancia es acotada pero clara: documenta un caso real de inferencia de un MoE FP8 de 35B sobre aceleradores NPU no-GPU con un perfil de contexto largo certificado (98K PASS), incluyendo verificación criptográfica de cada miembro del paquete y degradación controlada del límite de contexto (98.304 → 65.536 → 4.608) si falla la certificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; inferencia en tensor-parallel sobre 2 chips RNGD (`set_multi_chip(2)`) |
| Parametros totales | 35B (según el nombre del modelo base: Qwen4-35B-A3B-FP8) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 98.304 tokens (prompt + max_tokens); configuración fija en el paquete |
| Tipos de cuantizacion | FP8 (modelo base `Qwen/Qwen4-35B-A3B-FP8`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 para `fbxk` y el código del motor; la caché de programas compilados (`cache/`) es salida del SDK de FuriosaAI y NO es Apache-2.0; el SDK no se incluye y está bajo licencia propietaria de FuriosaAI |
| Formato de pesos | Paquete `.fbxk` (contenedor propio) + descarga de ficheros originales del modelo base en `HF_HOME`; `fbxk-qwen4-2chip-c98w5-98k-1.1.fbxk`, 56.097.438.898 bytes, sha256 `75daf664e5b735028c6b0f622989687c5aab5b4a4ffa4ef08a66a0963527f428` |

## Arquitectura y entrenamiento

El autor del paquete no publica detalles de entrenamiento: este repositorio es un artefacto de empaquetado y despliegue, no un entrenamiento nuevo. El modelo subyacente es un MoE de 35B con 3B activos en formato FP8, tomado del repositorio `Qwen/Qwen4-35B-A3B-FP8` en una revisión fijada (config, generation config, tokenizer y shards de tabla n-gram).

Al empaquetar, el modelo se ha convertido para el motor de FuriosaAI y compilado en una caché de programas específica del SDK. La configuración del motor está fijada: motor de petición única (`--engine b1 --slots 1 --ensure`), perfil `b1-98k`, con un calentamiento previo de 9 prompts sintéticos (todos los buckets de prefill y decode denso y disperso). No hay ruta de recompilación en tiempo de ejecución: si la caché no acierta, el servidor detiene el arranque con código de retorno 2. El límite de contexto se decide al arrancar comparando el sha256 de la tabla del motor, el código de kernels, el fichero de capacidad y el de palancas contra el veredicto de certificación `ref/cert_verdict.json`.

## Capacidades

- Generación de texto con servidor HTTP estilo OpenAI y streaming.
- Razonamiento, código y matemáticas heredados del modelo base Qwen4-35B-A3B-FP8 (no documentados en este repositorio).
- Contexto largo verificado: un prompt de 98.303 tokens con `max_tokens` 1 devuelve 200, y un token adicional devuelve 400.
- Petición única: exactamente un slot, por lo que no hay concurrencia en este paquete.
- Endpoint `GET /health`, que devuelve 503 solo si el motor ha fallado o está parando.
- Herramienta `fbxk` con subcomandos `verify` (comprobación sha256 de cada miembro contra el manifiesto) y `extract`.
- No se documentan tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue en infraestructura NPU: servir un MoE de 35B FP8 en un host con dos chips FuriosaAI RNGD cuando no se quiere depender de GPU NVIDIA, usando el servidor compatible con OpenAI incluido en el paquete.
- Procesamiento de documentos muy largos en una sola pasada: el límite de 98.304 tokens permite ingerir contratos, informes o expedientes completos sin troceado, siempre que se acepte una petición cada vez.
- Resúmenes y extracción de información sobre corpus extensos: un único slot con contexto de 98K es adecuado para trabajos por lotes secuenciales donde la latencia por petición es tolerables.
- Evaluación de rendimiento de la NPU: el paquete es un artefacto reproducible (sha256 por miembro, perfil `b1-98k`, caché de compilación fija) útil para comparar hardware, firmware o versiones de SDK bajo condiciones constantes.
- Servicio interno de baja concurrencia: un asistente de generación de texto para un equipo reducido, donde el límite de una petición simultánea no es cuello de botella.
- Integración en pipelines de CI/CD: descarga, verificación (`fbxk verify`) y extracción (`fbxk extract`) automatizables, con arranque determinista y fallo temprano (rc 2) si la caché no encaja, lo que permite detectar entornos mal configurados antes de exponer el puerto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta datos operativos: arranque de 102 s con este fichero y 112 s con la versión 1.0 en el servidor de compilación, verificación de 68 s y extracción de 107 s. Tampoco se han medido latencia ni throughput de generación.

## Requisitos de hardware

- Dos chips FuriosaAI RNGD en el mismo host. Un solo chip no está soportado ni planificado: el motor ejecuta tensor-parallel sobre dos chips.
- SDK de FuriosaAI y paquetes Python en las versiones exactas del manifiesto: `furiosa-torch 2026.6.0b0`, `furiosa-kernels 2026.6.0b0`, `furiosa-tcl 2026.6.0b0`, `torch 2.14.1+cpu`, `transformers 5.26.0`. Cualquier discrepancia es un error de instalación.
- Entorno de referencia: Python 3.12.16; firmware RNGD de la certificación `2026.4.0, 93d67f3` en ambos chips (comprobado a mano). Versiones de driver y sistema operativo: no registradas.
- Disco: unos 82 GB libres (56,1 GB del paquete extraído + 22,8 GB de ficheros originales + 3 GB de margen); el manifiesto declara `requires_host` 79 GB. Espacio adicional si se conserva el fichero `.fbxk` descargado.
- Red en el primer uso: descarga de 22,8 GB (20 ficheros) desde `Qwen/Qwen4-35B-A3B-FP8` a `HF_HOME`; es necesario `HF_HUB_OFFLINE=0` en ese primer arranque.
- VRAM/VRAM equivalente para GPU: no disponible (no se ejecuta en GPU).
- Opciones de despliegue: únicamente `fbxk serve --package <DIR>` dentro del paquete extraído; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Concurrencia | Licencia |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-FP8, fbxk RNGD 2 chips 98K) | 35B totales / 3B activos | 98.304 | 2 chips RNGD | 1 slot | Apache-2.0 (fbxk y motor); caché y SDK con licencia FuriosaAI |
| `puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k` | 35B totales / 3B activos | 32.768 | 2 chips RNGD | 4 slots | Apache-2.0 (fbxk y motor); caché y SDK con licencia FuriosaAI |
| `Qwen/Qwen4-35B-A3B-FP8` (modelo base) | 35B totales / 3B activos | no disponible | no definido en esta ficha | no definido en esta ficha | Apache-2.0 |

La diferencia entre los dos paquetes de puggykk es un intercambio directo: 98K de contexto con un slot frente a 32K con hasta cuatro peticiones concurrentes.

## Limitaciones y advertencias

- Un solo slot: no hay concurrencia; una petición bloquea la siguiente.
- El límite de contexto no se puede ampliar: si la certificación de 98K no pasa, el servidor baja a 65.536; ante cualquier campo ausente o distinto, cae a 4.608.
- El firmware o SDK no forman parte de la comparación de certificación al arrancar, y no se ha probado si la caché de compilación acierta en hosts con distinto driver, firmware o sistema operativo. Un fallo de caché impide el arranque.
- El SDK de FuriosaAI no está incluido y está bajo licencia propietaria; la caché compilada (`cache/`) tampoco es Apache-2.0 aunque el campo `license` del repositorio sea apache-2.0.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en esta información.
- Idiomas soportados: no disponibles.
- Fiabilidad del pipelined de descarga: la descarga en primer uso solo se probó con el paquete de 32K, no con este.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en producción ni de soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paquete alternativo de 32K y 4 slots: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
