# puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato FXB_EX que sirve el modelo Qwen/Qwen4-35B-A3B-FP8 sobre dos chips NPU FuriosaAI RNGD en un mismo host, mediante el servidor HTTP fbxk compatible con la API de OpenAI. El paquete, identificado como `c98w5-98k-1.0` y con un fichero de 56,1 GB, fija una ventana de contexto de 98.304 tokens y una única ranura de ejecución (una petición simultánea, motor B=1).

El modelo base es Qwen4-35B-A3B-FP8, un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, cuantizado en FP8. El interés de este paquete es que permite ejecutar ese modelo en hardware NPU específico de FuriosaAI con un perfil de contexto largo certificado (16K, 32K, 64K y 98K en estado PASS), algo poco habitual en despliegues sobre aceleradores no GPU.

La relevancia es limitada para el público general: requiere exactamente dos chips RNGD, versiones muy concretas del SDK propietario de FuriosaAI y un proceso de verificación y extracción del paquete antes de arrancar. Es una pieza de infraestructura para entornos con hardware FuriosaAI, no un modelo alternativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B-FP8) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 98.304 tokens (prompt + max_tokens); perfil `b1-98k` |
| Tipos de cuantizacion | FP8 (modelo base); paquete FXB_EX con cache de compilacion precompilada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (solo codigo fbxk y motor); `cache/` es salida del SDK de FuriosaAI, no Apache-2.0 |
| Formato de pesos | FXB_EX (fichero `.fxbx` de 56.097.438.992 bytes) + ficheros originales del modelo base en safetensors descargados en el primer uso (22,8 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B-FP8, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, cuantizado en FP8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del paquete no los detalla.

La innovación de este repositorio es de despliegue, no de entrenamiento: el motor fbxk ejecuta el modelo en paralelo de tensores sobre dos chips RNGD (`set_multi_chip(2)`), con un motor de una sola petición (B=1) y una ranura. El paquete incluye una cache de compilación precompilada que no se recompila en tiempo de ejecución; al arrancar, el servidor recalcula las tablas sha256 del código del motor y de los kernels y las compara con `ref/cert_verdict.json` para decidir el límite de contexto efectivo (98.304 si todo pasa, 65.536 si falla 98K, 4.608 en caso de discrepancia). El arranque incluye un calentamiento con 9 prompts sintéticos que cubren todos los buckets de prefill y decodificación densa y dispersa.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 98.304 tokens.
- API compatible con OpenAI: `GET /health`, `GET /v1/models`, `POST /v1/chat/completions`, `POST /v1/completions`, con streaming.
- Acepta `messages` o `prompt` como texto o como lista de identificadores de token, y `max_tokens`.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan benchmarks en este repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking o visión: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 98.304 tokens de contexto se pueden mantener conversaciones multi-turno muy largas o adjuntar historiales completos de tickets sin truncar, aunque la única ranura implica serializar las peticiones.
- Análisis de documentos extensos: resumen y extracción de información sobre contratos, informes o expedientes de decenas de miles de tokens en una sola pasada de prompt.
- Generación de código en pipelines internos: el servidor expone endpoints compatibles con OpenAI, por lo que puede integrarse como backend de herramientas de desarrollo ya existentes en entornos con hardware FuriosaAI.
- Procesamiento por lotes de una sola petición: el perfil B=1 es adecuado para tareas offline donde el throughput no es crítico y prima el contexto largo.
- Evaluación de modelos en hardware NPU: útil para investigadores que quieran medir el rendimiento de Qwen4-35B-A3B sobre RNGD sin montar el stack completo desde cero.
- Prototipado de asistentes con contexto largo: el límite de 98K permite probar técnicas de recuperación en contexto (RAG con muchos fragmentos) antes de pasar a un despliegue multi-ranura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dos chips FuriosaAI RNGD en el mismo host; un solo chip no está soportado ni planificado.
- SDK y paquetes Python en versiones exactas: furiosa-torch 2026.6.0b0, furiosa-kernels 2026.6.0b0, furiosa-tcl 2026.6.0b0, torch 2.14.1+cpu, transformers 5.26.0.
- Firmware RNGD de certificación: 2026.4.0, 93d67f3 en ambos chips (comprobado a mano).
- Disco: unos 82 GB libres (56,1 GB del paquete extraído + 22,8 GB de ficheros originales + margen de 3 GB); el manifiesto declara 79 GB sin margen.
- Red en el primer uso: descarga de 22,8 GB (20 ficheros) desde Qwen/Qwen4-35B-A3B-FP8 en la revisión fijada.
- No cabe en GPU de consumo: requiere NPU RNGD, no CUDA.
- Despliegue: servidor fbxk incluido en el propio paquete (`python -m fbxk serve`), sin ruta de recompilación en tiempo de ejecución.
- Arranque medido en el servidor de build: 112 s hasta abrir el puerto (15 s de comprobación de ficheros originales, 40 s de carga del motor, resto calentamiento). No se ha probado si la cache precompilada acierta en otro host con driver, firmware u sistema operativo distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Apache-2.0 (según el paquete) | Hugging Face |
| puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k | 35B totales / 3B activos | 32.768 tokens, 4 ranuras | Apache-2.0 (código) | Hugging Face |
| Este paquete (98k-1slot) | 35B totales / 3B activos | 98.304 tokens, 1 ranura | Apache-2.0 (código) | Hugging Face |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Una sola ranura: solo una petición concurrente; no apto para cargas con muchos usuarios simultáneos.
- Dependencia estricta de versiones del SDK propietario de FuriosaAI; cualquier desajuste es un error de configuración.
- La licencia Apache-2.0 cubre solo el código fbxk y del motor; la cache de compilación (`cache/`) es salida del SDK de FuriosaAI y no está bajo Apache-2.0.
- El servidor no tiene autenticación y escucha en 127.0.0.1 por defecto; exponerlo en red requiere un proxy con autenticación.
- La selección de los dos chips concretos (`--device`, por defecto `furiosa:0`) no está documentada ni probada fuera del job runner del autor.
- El límite de contexto efectivo puede degradarse a 65.536 o 4.608 tokens si falla la verificación de hashes o la certificación.
- La descarga de ficheros originales en el primer uso requiere `HF_HUB_OFFLINE=0`; en modo offline falla la comprobación de tamaño y sha256.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas del modelo base: no documentados en este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot
- Paquete de 32K y 4 ranuras: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
