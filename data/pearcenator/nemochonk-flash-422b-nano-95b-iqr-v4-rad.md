# Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD

## Resumen
NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD, publicado por Pearcenator bajo el nombre interno nemochonk-nano-95b-iq8r-4.71bpw-v1.rad, es un contenedor de pesos cuantizados en formato `.rad` para el motor Radiance (v2.13.0 + TP4-Lab) que empaqueta el modelo multimodal Mistral 5 Nano Preview de Mistral AI (identificador de origen mistralai/NemoChonk-Nano-95B-A7B-Preview). Se distribuye con un modelo de mezcla de expertos (MoE) de 100,16B de parámetros totales, de los cuales 6,7B son activos, más un cabezal MTP (multi-token prediction) y una torre de visión Pixtral de 30 capas en BF16.

El paquete está específicamente diseñado para servir el modelo en GPU AMD RDNA4 (gfx1201, por ejemplo 4x R9700 de 32 GB) bajo ROCm 10.1 y Clang 24 con ABI 53. La mezcla de cuantizaciones combina expertos enrutados nativos MXFP4 (46,22 GiB, 84,2 % del peso), tronco y MTP en IQ8R rotado (grupo 128 y 256) por seguridad con tensor-parallel de 4 vías (TP4), y cabezal LM en int8 (grupo 128), con un tamaño de repo de 58,98 GB (54,93 GiB) a 4,71 bpw.

Su relevancia radica en dos factores: es un punto de partida reproducible y verificado (KLD media de 0,008149 nats, 94,25 % de concordancia top-1 frente al oráculo BF16) para ejecutar un MoE multimodal de ~100B en hardware AMD consumer/workstation, y además incluye receta de conversión, plantilla de chat y presets de servicio TP2/TP4 listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) densa + cabezal MTP + torre de visión Pixtral de 30 capas |
| Parametros totales | 100,16B (incluye MTP y torre de visión) |
| Parametros activos | 6,7B (modelo de referencia 95,2B activos+MoE) |
| Longitud de contexto | 524.288 tokens (512K), con caché KV FP8 en el preset TP4 |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), IQ8R rotado grupo 128 y 256 (tronco y MTP), int8 grupo 128 (cabezal LM), BF16 (normas, embeddings, visión); 4,71 bpw globales |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other" en metadatos) |
| Formato de pesos | Contenedor `.rad` propietario (Radiance), con archivo auxiliar nemochonk-draft-vocab.txt; SHA256SUMS.txt incluido; tamaño de repo 118,0 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con enrutado disperso: 6,7B de parámetros activos sobre 100,16B totales. El contenedor divide el peso en tres bloques: los expertos enrutados se conservan en MXFP4 nativo (bit-exactos, 46,22 GiB), el tronco (`*blk.*`) y el cabezal MTP se cuantizan en IQ8R con grupos de 128 y 256 (3,18 GiB), y el cabezal de salida LM en int8 con grupo 128 (780 MiB). Las normas, los embeddings y la torre de visión Pixtral de 30 capas permanecen en BF16 (4,76 GiB).

La innovación técnica principal es la compatibilidad con tensor-parallel de 4 vías sin perder el kernel `i8a8h` WMMA: los recortes estándar de grupo 256 fallan al shardear `gdp_out` (K = 1.536, K/4 = 384, no divisible entre 256), por lo que se aplica grupo 128 rotado a `*blk.*.gdp_out.weight`. Adicionalmente se reparten los 512 expertos enrutados por anchura (`expert-split: width`), se fusionan operaciones `ar_wres_wrn` entre los 4 rangos, y la decodificación MTP usa un shortlist de vocabulario de 65.536 tokens (49.152 en la rebanada de servicio, 10,7x menos lecturas del cabezal de borrador) sobre el vocabulario Tekken v15 de 262.144 tokens. El motor emplea verificación especulativa con hasta 4 tokens de borrador y profundidad adaptativa.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max` mediante `reasoning-effort`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) gracias a la torre de visión Pixtral de 30 capas.
- Llamada a herramientas: formato estructurado `[TOOL_CALLS]` verificado en las pruebas del autor.
- Decodificación especulativa con MTP (multi-token prediction) acoplado al tronco y verificación lossless.
- Contexto largo de hasta 512K tokens con caché KV en FP8 y caché de prefijo de 16 GiB.
- Capacidades multilingües: no disponible (los idiomas del modelo base no se detallan).
- Plantilla de chat específica (mistrallarge5.jinja) con mapeo de `reasoning_effort` para compatibilidad con clientes OpenAI.
- Salida determinista en TP4: 300/300 respuestas greedy idénticas bit a bit.

## Casos de uso
- Servicio de chat multimodal en producción con 512K de contexto: usando el preset TP4 `all_vram` con caché KV FP8, el modelo puede mantener conversaciones largas sobre documentos e imágenes en 4 GPU R9700; el throughput combinado de 377,5 tok/s en decodificación lo hace viable en explotación.
- Edición de código asistida en IDE: la categoría `file_edit` alcanza 426,7 tok/s en BetterBench, y la llamada a herramientas estructurada permite aplicar parches sobre archivos desde un cliente agentico.
- Generación de JSON estructurado para pipelines de integración: 426,5 tok/s en la tarea `json` y soporte de `[TOOL_CALLS]` permiten usar el modelo como extractor o transformador de datos en flujos automatizados.
- Análisis de documentos largos (resúmenes de hasta 512K tokens): el prefill frío de 64K rinde 12.784,8 tok/s, así que se pueden procesar informes extensos con imágenes incrustadas en una sola pasada.
- Asistente matemático y de razonamiento: 395,7 tok/s en `math` y 326,7 en `reasoning`, con modo de esfuerzo alto para problema complejos paso a paso.
- Atención al cliente automatizada multi-turno: con 16 secuencias concurrentes en el preset y 943,6 tok/s agregados a concurrencia 8, atender varias sesiones simultáneas con historial extenso es factible.
- Despliegue de referencia para validar hardware AMD RDNA4: el contenedor sirve como banco de pruebas reproducible (checksums SHA-256 y comparación con oráculo BF16) para evaluar ROCm 10.1 y kernels Radiance antes de pasar a producción.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / nota |
|---|---|---|
| KLD media vs oraculo BF16 | 0,008149 nats | Umbral de aprobación <= 0,035 |
| Concordancia top-1 | 94,25 % | 539 posiciones, 16 documentos, vocabulario completo 262.144 |
| Perplejidad | 14,2059 vs 14,0727 | 1,0095x respecto al oráculo |
| Determinismo TP4 | 300/300 respuestas idénticas | Greedy, multimodal y herramientas |
| Decodificación combinada | 377,5 tok/s | BetterBench 26.12.2.2, 4x R9700, 210 W, 512K ctx |
| Decodificación por tarea | file_edit 426,7; json 426,5; math 395,7; code 392,7; summarization 390,5; reasoning 326,7; prose 324,5; chat 324,2 | tok/s |
| Latencia | TTFT p50 41,1 ms; update p50 7,0 ms; p99 9,3 ms | Stream de decodificación |
| Concurrencia | c=4 747,2 tok/s; c=8 943,6 tok/s | 48/48 OK |
| Prefill en frío | 64K: 12.784,8 tok/s (2K 10.471,6; 8K 12.577,9; 16K 12.842,4; 32K 12.874,5) | tok/s |

No se han publicado resultados MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: el contenedor de 58,98 GB (54,93 GiB) se sirve con `placement: all_vram` en 4x R9700 32 GB, aproximadamente 13,0 GiB de pesos por tarjeta con la torre de visión en RAM y caché KV FP8 de 512K.
- Alternativa: 2x R9700 32 GB + 128 GB de RAM con `expert_tiered`, descargando expertos a memoria del sistema.
- Hardware objetivo: GPU AMD RDNA4 (gfx1201), por ejemplo 4x Radeon R9700; no hay datos de compatibilidad con NVIDIA en la documentación disponible.
- Opciones de despliegue: exclusivamente el servidor Radiance v2.13.0 + TP4-Lab (ROCm 10.1, Clang 24, ABI 53) con kernels `libr4d,spechub,libavx,libgeneric,libref`; no se ofrecen formatos GGUF, vLLM ni Ollama.
- Configuración de límite de potencia de 210 W y -70 mV usada en los benchmarks del autor; 96 MiB de headroom de GPU configurados.
- Además del `.rad`, se necesita el archivo nemochonk-draft-vocab.txt (481.536 bytes) para la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | Licencia | Formato y motor |
|---|---|---|---|---|
| NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD | 6,7B / 100,16B | 512K | Mistral 5 Ecosystem Open Weight | `.rad` sobre Radiance (ROCm/AMD) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 6,7B / 100,16B | no disponible | Mistral 5 Ecosystem Open Weight | Pesos originales; motor no especificado |
| Cuantizaciones GGUF/lmStudio de MoEs ~100B | similar | variable | variable | GGUF; llama.cpp (cuantizaciones de menor precisión) |
| Modelos MoE densos de ~70-100B de parámetro activo similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks directos contra alternativas en la información proporcionada; la única comparación publicada es frente al oráculo BF16 del propio tronco.

## Limitaciones y advertencias
- Dependencia fuerte de un motor propietario (Radiance) y de un contenedor `.rad`; no hay garantía de portabilidad a llama.cpp, vLLM o TGI.
- El formato está optimizado para RDNA4/ROCm; se desconoce su funcionamiento en NVIDIA u otras arquitecturas.
- Idiomas soportados sin especificar: no se puede asumir un multilingüismo concreto; el modelo base no documenta cobertura.
- Riesgo de alucinación no medido de forma independiente; los datos de calidad provienen solo del autor.
- Todos los benchmarks proceden de un único informe del autor con una configuración fija (4x R9700, 210 W); las cifras no son reproducidas por terceros.
- Licencia Mistral 5 Ecosystem Open Weight: es necesario revisar el LICENSE.md para uso comercial y restricciones de redistribución; no se asume licencia abierta genérica.
- Requisitos de memoria elevados: ~13 GiB por GPU en TP4 o 2x 32 GB + 128 GB RAM con descarga de expertos, lo que excluye GPU consumer convencionales.
- La torre de visión se coloca en RAM, lo que penaliza la latencia de tareas con imagen frente a texto.
- El mapeo de `reasoning_effort` requiere configuración explícita: enviar valores como `medium` u `off` sin el mapeo provoca errores HTTP 400.
- El shortlist MTP de 49.152 tokens solo cubre el 18,8 % del vocabulario de 262.144; los tokens fuera del shortlist pueden verse penalizados en la decodificación especulativa.
- El cuantizado por grupos de 128 en el tronco reduce la fidelidad frente a BF16 (KLD 0,008149 nats); es aceptable, pero no es un clon exacto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor TP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Preset de servicio TP4: configs/nemochonk-nano-tp4-allvram.yaml (en la raíz del repositorio del modelo)
- Checksums de los archivos: SHA256SUMS.txt (en la raíz del repositorio del modelo)
- Vocabulario de borrador MTP: nemochonk-draft-vocab.txt (en la raíz del repositorio del modelo)
