# OctoNodeAI/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-DFlash2-FLARE es un core de inferencia firmado y empaquetado por OctoNodeAI sobre el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, orientado a GPUs NVIDIA GB10 (arquitectura Blackwell, `SM121`, 128 GB de memoria unificada). Incluye tanto los pesos del modelo objetivo en NVFP4 como el asistente de decodificación especulativa DFlash-2, y se distribuye con el motor propietario HyperFlare v0.8.0 en lugar de formatos de pesos genéricos.

El paquete resuelve un problema muy concreto: poner en producción un modelo de 30B con visión, contexto de 1M tokens y tool calling sobre hardware Blackwell de gama consumer/edge (DGX Spark), con inferencia concurrente real (`batching` hasta B=6) y un footprint en disco de unos 20 GiB. Su relevancia actual radica en el uso de decodificación especulativa adaptativa (`k=15`) y 49 CUDA graphs precompilados para `sm_121`, que permiten alcanzar 64,6 tok/s en generación de código a un solo flujo y 232,9 tok/s agregados en matemáticas con seis peticiones concurrentes.

Es importante señalar que el modelo no se ha entrenado aquí: OctoNodeAI actúa como publicador de una distribución cuantizada y optimizada del modelo base, por lo que las capacidades reales de razonamiento y visión corresponden al modelo original de meta-models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión de 50 capas + LLM de 30B); decodificación especulativa DFlash-2 con ventana adaptativa `k=15` |
| Parametros totales | 30B (según el nombre del modelo; recuento de parámetros del repo sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), con reactivación de 6 contextos de 1M compartiendo KV en FP8 E4M3 |
| Tipos de cuantizacion | NVFP4 (pesos) y KV cache en FP8 E4M3; etiqueta `8-bit` en el repo |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` como manifiesto y núcleo; pesos NVFP4 empaquetados en directorio `weights/` (formato propio de HyperFlare) |

Otros datos del repo: tamaño total del repositorio 21,3 GB (`~20 GiB` de pesos + `17 MiB` de CUDA graphs + `30 MiB` de manifiesto y firma), pipeline `image-text-to-text`, librería `hyperflare`, revisión `gb10`, creado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de 30B parámetros con torre de visión de 50 capas, entrenado por meta-models para entrada imagen-texto. Esta distribución de OctoNodeAI no aporta información sobre el dataset de entrenamiento, el número de tokens vistos ni el uso de RLHF/DPO; no está disponible en la información proporcionada.

La parte diferenciadora es el stack de inferencia: HyperFlare v0.8.0 compila 49 CUDA graphs específicos para `sm_121` (Blackwell GB10), de los cuales 48 cubren la escalera de batching especulativo (`B=1/2/4/6/8`) y 3 corresponden a grafos de visión. La decodificación especulativa usa el modelo asistente oficial `Muse-Glimmer-1.5-30B-NVFP4-assistant` con ventana adaptativa `k=15`, alcanzando 5,20 tokens por paso en código con `reasoning_effort="low"`. La caché KV se almacena en FP8 E4M3 con 6 contextos de 1M compartiendo un presupuesto de 39,0 GiB, y se verifica reutilización de caché de prefijo del 100%, con caché de prefijo opcional en disco (64 GiB recomendados para sesiones largas).

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`); la etiqueta `enable_thinking: false` se ignora en la plantilla oficial.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con torre de visión de 50 capas.
- Contexto largo de 1.048.576 tokens, con recuperación verificada de una aguja de 138.800 tokens en una prueba de needle-in-a-haystack.
- Tool calling y function calling multi-turno.
- Batching concurrente real hasta 6 peticiones con contextos de 1M compartiendo caché KV.
- Decodificación especulativa adaptativa integrada en el motor (sin configuración manual del usuario).
- No se documentan capacidades de audio ni de generación de imagen.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial de hasta 1M tokens y hasta 6 sesiones concurrentes sobre una única GB10, aprovechando el 100% de reutilización de caché de prefijo para turnos repetidos.
- Análisis de documentos extensos con imágenes: extracción y resumen de informes, facturas o contratos escaneados combinando la torre de visión con el contexto de 1M tokens.
- Asistente de programación en IDE o agente de código: con `reasoning_effort="low"` el modo de código alcanza 64,6 tok/s a un flujo (70,6 tok/s en código puro), adecuado para autocompletado y refactorizaciones interactivas.
- Agentes con tool calling: integración en pipelines de automatización donde el modelo encadena llamadas a funciones en varios turnos, con 6 flujos concurrentes y 140,0 tok/s agregados en carga de código.
- Resolución de problemas matemáticos por lotes: 232,9 tok/s agregados con C6 en cargas de matemáticas, útil para servicios de verificación de razonamiento o generación de ejercicios.
- Procesamiento de texto en chino a escala: 101,6 tok/s agregados con C6 en prosa china, para traducción, clasificación o generación de contenido en un mercado bilingüe.
- Despliegue en edge/DGX Spark: instalaciones locales en hardware Blackwell de 128 GB donde encaja dentro de un presupuesto de 68 GB dejando unos 50 GiB libres.

## Benchmarks y rendimiento

Datos de throughput medidos en GB10 (TP1, presupuesto 68G / 6×1M FP8 KV):

| Carga de trabajo | C1 (`low`) | C1 (`medium`) | C6 agregado |
|---|---:|---:|---:|
| Código | 64,60 tok/s (código puro 70,63; 5,20 tok/paso) | 34,83 tok/s | 140,04 tok/s |
| Prosa en chino | — | 24,22 tok/s | 101,63 tok/s |
| Matemáticas | — | 59,43 tok/s | 232,90 tok/s |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: aproximadamente 20 GiB de pesos residentes más hasta 39,0 GiB de caché KV FP8 para 6 contextos de 1M, dentro de un presupuesto recomendado de 68 GB; el motor deja unos 50 GiB libres en 128 GB.
- GPU objetivo: NVIDIA GB10 / DGX Spark (`SM121`, 128 GB de memoria unificada, TP1). Los CUDA graphs están compilados exclusivamente para `sm_121`.
- No hay soporte documentado en GPUs consumer (RTX 4090/5090) ni en A100/H100 con este build; los binarios son específicos de Blackwell GB10.
- Motor de despliegue: exclusivamente HyperFlare (`flare-inference >= 0.8.0`), con los comandos `flare models search`, `flare download` y `flare run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 64,6 tok/s C1 en código, 34,83 tok/s C1 en código con `medium`, 232,9 tok/s agregados C6 en matemáticas; batching real b2/b4/b6 verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Estado de benchmarks |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | 1M | Apache 2.0 | NVFP4; motor original | No disponible |
| Muse-Glimmer-1.5-30B-NVFP4-DFlash2-FLARE (esta ficha) | 30B | 1M | Apache 2.0 | HyperFlare, GB10 `sm_121` | Throughput GB10 disponible |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | Apache 2.0 | Modelo asistente para especulación | No disponible |

No se dispone de información sobre otros modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- Hardware fuertemente restringido: el build está compilado para `sm_121` (GB10) y depende de HyperFlare v0.8.0; no es portable a otras GPUs ni a otros motores sin recompilación.
- Cobertura lingüística limitada a inglés y chino; el español no está soportado oficialmente.
- El control de razonamiento no permite desactivar el pensamiento (`enable_thinking: false` se ignora) y debe ajustarse manualmente con `reasoning_effort`; los valores `medium` reducen el throughput de código a casi la mitad (34,83 frente a 64,60 tok/s).
- Las sesiones largas de 512K–1M requieren configurar `--prefix-cache-disk-limit` a 64 GiB o más para evitar descartes por tamaño excesivo.
- Los benchmarks publicados miden rendimiento, no calidad; no hay evaluación de MMLU, HumanEval o GSM8K que permita juzgar exactitud.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta distribución; los datos de entrenamiento no están documentados.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar las condiciones del motor HyperFlare (repositorio de NVIDIA) antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay historial de validación comunitaria. La firma Ed25519 de OctoNodeAI (huella SHA-256 `72819ddfd714f1b6df771d5f320adfeae707b917113ce215f03ca23aedbc8499`) es el único mecanismo de integridad; el modelo base es un artefacto de `meta-models`, no de un proveedor mayor.

## Enlaces

- Hugging Face: https://huggingface.co/OctoNodeAI/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo asistente (DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Scripts de compilación: https://github.com/OctoNodeAI/muse-glimmer-1.5-30b-hyperflare-gb10
