# puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k

## Resumen

`puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k` es un paquete de despliegue empaquetado (formato `.fbxk`) que sirve el modelo `Qwen/Qwen4-35B-A3B-FP8` sobre dos chips NPU FuriosaAI RNGD en un mismo host, mediante `fbxk`, un servidor HTTP de estilo OpenAI con streaming y hasta 4 peticiones concurrentes. No es un modelo entrenado desde cero, sino una distribución de inferencia optimizada para hardware específico.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos (según la nomenclatura A3B), cuantizado en FP8 y con una ventana de contexto fijada en 32.768 tokens (prompt más `max_tokens`). El paquete fija la configuración del motor T109r con 4 slots, schedule S2 y paralelismo tensorial sobre 2 chips (`set_multi_chip(2)`); un solo chip no está soportado.

Su relevancia es acotada pero concreta: permite ejecutar un MoE grande en aceleradores NPU FuriosaAI RNGD con un servidor compatible con la API de OpenAI, sin necesidad de GPUs NVIDIA. La contrapartida es una dependencia estricta de versiones del SDK propietario y de una caché de compilación pregenerada, lo que reduce la portabilidad fuera del entorno probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), inferencia en FP8 sobre NPU FuriosaAI RNGD |
| Parametros totales | 35B (según nomenclatura del modelo base `Qwen4-35B-A3B-FP8`) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (prompt + `max_tokens`); fallback automático a 16.384 o 4.608 si falla la verificación de evidencias |
| Tipos de cuantizacion | FP8 (modelo base `Qwen/Qwen4-35B-A3B-FP8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (solo cubre el código `fbxk` y del motor; la caché compilada es salida del SDK de FuriosaAI y no es Apache-2.0) |
| Formato de pesos | Paquete `.fbxk` (54.812.512.338 bytes, sha256 `11557c8d0a97c34e65c78b17a965b82fb4db90ceaeea593c27551056cdb0aaab`) más 22,8 GB de ficheros originales descargados de `Qwen/Qwen4-35B-A3B-FP8` al primer uso |
| Tamano del repo | 109,6 GB |
| Release del paquete | `t109r-32k-1.1` |
| Motor | T109r batch engine, 4 slots, schedule S2, `--k 1 --eager-reset --lite-staging --device-reset --fragments on --ensure` |
| Paralelismo | Tensor-parallel sobre 2 chips RNGD (`set_multi_chip(2)`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 35B de parámetros totales y aproximadamente 3B activos por token, cuantizado en FP8. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si el modelo base emplea alguna innovación concreta de atención (atención lineal, decodificación especulativa u otras).

La capa añadida por este paquete es de inferencia, no de entrenamiento. El motor T109r reparte el cálculo en paralelo tensorial entre dos chips RNGD, con 4 slots concurrentes y un schedule S2 fijo. Una característica destacable es el mecanismo de verificación en el arranque: el servidor recalcula hashes del código del motor, los settings T109r, el fichero de levers y el orden de warm-up, y comprueba las evidencias de 16K y 32K fijadas en `ref/cert_verdict.json`. Si la evidencia de 32K no coincide, el contexto cae a 16.384 tokens; si falla la de 16K o el binding del motor, cae a 4.608. Los programas compilados provienen exclusivamente de la caché incluida: un fallo de caché es un error y no existe ruta de recompilación en tiempo de ejecución.

## Capacidades

- Generación de texto autoregresiva con streaming, servida mediante una API HTTP de estilo OpenAI.
- Hasta 4 peticiones concurrentes simultáneas gracias a los 4 slots del motor T109r.
- Ventana de contexto de 32.768 tokens (prompt más `max_tokens`), con degradación controlada a 16.384 o 4.608 tokens si fallan las comprobaciones de evidencia.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base `Qwen4-35B-A3B-FP8`, aunque no se documentan detalles específicos en la información disponible.
- Soporte multilingüe: no disponible (el campo de idiomas del repositorio no está informado).
- Soporte de tool calling o function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Modo de visión, audio o thinking: no disponible.

## Casos de uso

- Servicio de generación de texto en infraestructura FuriosaAI: el paquete levanta un servidor HTTP compatible con la API de OpenAI (`python -m fbxk serve`) con streaming y hasta 4 peticiones concurrentes, adecuado para desplegar el modelo en hosts con dos NPU RNGD sin GPUs NVIDIA.
- Atención al cliente automatizada: con 32.768 tokens de contexto se pueden mantener conversaciones multi-turno largas con historial extenso y documentos de referencia, siempre que el despliegue se haga sobre el hardware RNGD soportado.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer información de informes, contratos o artículos que no caben en contextos de 4K-8K, con la salvedad del fallback a 16K o 4.608 si falla la verificación de evidencias en el arranque.
- Evaluación comparativa de inferencia en NPU: el paquete incluye evidencias de 16K y 32K y un motor de referencia, lo que lo hace útil para medir latencia, throughput y fidelidad de tokens frente al motor de benchmark (el autor reporta tokens idénticos a los del benchmark en pruebas de 1K y 4K).
- Entornos con requisitos de soberanía de hardware: al ejecutarse sobre NPU FuriosaAI con SDK propietario, encaja en despliegues que exigen aceleradores no-NVIDIA, a cambio de asumir la dependencia de versiones exactas del SDK.
- Backend de aplicaciones internas con API OpenAI: al exponer endpoints de estilo OpenAI con streaming, puede sustituir a servidores compatibles en herramientas que ya hablan ese protocolo, sin cambiar el cliente.
- Prototipado de MoE en producción con cuantización FP8: permite validar el comportamiento de un MoE de 35B/3B activos en FP8 sobre 2 chips, aunque la portabilidad a otras máquinas no está garantizada (la caché de compilación no se probó en otro host con driver, firmware u OS distintos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados por el autor son operativos, no de calidad del modelo:

| Metrica | Valor |
|---|---|
| Verificación del paquete (`fbxk verify`, 1.1) | 58 s |
| Extracción del paquete | 102 s |
| Descarga de ficheros originales al primer uso | 22.848.804.776 bytes (20 ficheros) |
| Hash de los 22,8 GB de originales en arranque | 14,8 s (con ficheros en page cache del OS) |
| Carga del motor con caché de compilación presente | 32,9 s carga + 10,0 s espera + 29,6 s warm-up |
| Arranque del servidor hasta estado listo (smoke run 32K) | 70 s |
| Prueba de tokens idénticos al motor de benchmark | 4 peticiones (prompts de 1K y 4K), sin nuevos programas compilados ni cambios de caché |

## Requisitos de hardware

- Dos chips NPU FuriosaAI RNGD en el mismo host, obligatoriamente. Un solo chip no está soportado ni planificado.
- SDK de FuriosaAI y paquetes Python en las versiones exactas del manifiesto: `furiosa-torch 2026.6.0b0`, `furiosa-kernels 2026.6.0b0`, `furiosa-tcl 2026.6.0b0`, `torch 2.14.1+cpu`, `transformers 5.26.0`. Un desajuste de versiones es un error de configuración.
- Entorno probado: Python 3.12.16. Las versiones de driver RNGD, firmware y sistema operativo no están registradas.
- Disco: aproximadamente 81 GB libres para el paquete extraído más los ficheros originales (55 GB extraídos + 23 GB originales + 3 GB de margen). El manifiesto declara `requires_host` de 78 GB. Hay que añadir espacio si se conserva el fichero `.fbxk` en el mismo disco.
- Red en el primer uso: descarga de 22,8 GB desde `Qwen/Qwen4-35B-A3B-FP8` en la revisión fijada hacia `HF_HOME`. Es necesario `HF_HUB_OFFLINE=0` en el primer arranque; en modo offline se omite la descarga y falla la comprobación de tamaño y sha256.
- VRAM estimada: no disponible (no aplica en el sentido habitual; el modelo se ejecuta sobre NPU RNGD, no sobre GPU).
- GPU recomendadas: no disponible; no se soportan GPUs en este paquete.
- Opciones de despliegue: servidor `fbxk` incluido en el propio paquete (`python -m fbxk serve --package ... --host 127.0.0.1 --port 8000`), con bootstrap mediante `python -m fbxk verify` y `python -m fbxk extract`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles de forma numérica. El autor reporta tiempos de arranque y de verificación, pero no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k` | 35B totales / 3B activos (MoE, FP8) | 32.768 tokens | Apache-2.0 (solo código `fbxk` y motor; caché compilada no Apache-2.0) | Paquete `.fbxk` en Hugging Face, requiere 2 NPU RNGD y SDK FuriosaAI | Despliegue específico para NPU; 4 slots concurrentes; caché de compilación no recompilable en runtime |
| `Qwen/Qwen4-35B-A3B-FP8` (modelo base) | 35B totales / 3B activos (MoE, FP8) | no disponible | no disponible en la información proporcionada | Pesos en Hugging Face | Modelo base del que deriva el paquete; no incluye servidor ni optimizaciones para RNGD |
| Alternativas de la misma categoría (MoE ~30-40B con ~3B activos) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han encontrado en la información proporcionada datos de benchmarks ni de otros modelos comparables que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Dependencia estricta de hardware: requiere exactamente dos chips FuriosaAI RNGD en el mismo host. Un solo chip no está soportado ni planificado.
- Dependencia estricta de versiones del SDK: `furiosa-torch`, `furiosa-kernels`, `furiosa-tcl`, `torch` y `transformers` deben coincidir exactamente con el manifiesto. Un desajuste es un error de configuración, no un warning.
- Caché de compilación no recompilable: los programas compilados solo provienen de la caché incluida; un fallo de caché es un error y no existe ruta de recompilación en tiempo de ejecución. No se ha probado si la caché funciona en otro host con driver, firmware u OS distintos.
- Licencia: la etiqueta Apache-2.0 cubre únicamente el código `fbxk` y del motor. La caché compilada (`cache/`) es salida del SDK de FuriosaAI, que está bajo licencia propietaria, y no es Apache-2.0. El SDK no se incluye en el paquete.
- Contexto efectivo variable: aunque el límite nominal es 32.768 tokens, el arranque puede degradar a 16.384 o 4.608 tokens si fallan las comprobaciones de evidencia de 32K, 16K o el binding del motor. Hay que revisar la línea `context limit N ...` que imprime el servidor.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser una distribución de inferencia, hereda los sesgos y el riesgo de alucinación del modelo base `Qwen4-35B-A3B-FP8`, no evaluados aquí.
- Idiomas soportados: no disponible; el campo de idiomas del repositorio no está informado, por lo que no se puede garantizar cobertura multilingüe.
- Disponibilidad y adopción: el repositorio tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- Portabilidad: el procedimiento de bootstrap se probó con el fichero 1.0 y el mismo código `fbxk/` se usó para el paquete 98K 1.1, pero con el fichero 1.1 no se repitió el bootstrap. El entorno probado es un único host y un único entorno Python.
- Primer uso requiere red: sin `HF_HUB_OFFLINE=0` en el primer arranque, la comprobación de tamaño y sha256 de los ficheros originales falla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
- Modelo base: `Qwen/Qwen4-35B-A3B-FP8` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
