# s1mply-parad0x1cal/Qwen3.5-2B-IDP-PDX

## Resumen

Qwen3.5-2B-IDP-PDX es un paquete de inferencia ultracompacto en formato `.pdx v2` derivado del modelo base Qwen/Qwen3.5-2B de Alibaba Qwen Team (licencia Apache-2.0). Lo publica el usuario s1mply-parad0x1cal y no es un modelo nuevo entrenado desde cero, sino una cuantizacion y empaquetado especificos del runtime paradox-inference (version 0.6.0 o superior), con un contenedor unico de 964,22 MiB y una tasa efectiva de 4,137 bits por peso. El objetivo declarado es ejecutar un modelo de 2B parametros con contexto de 64K en GPUs con solo 4 GB de VRAM, manteniendo una fidelidad cercana a BF16.

La pieza tecnica diferencial es el uso de decodificacion especulativa nativa mediante una cabeza de borrador MTP_DENSE_1L de una capa, junto con una cabeza de salida compartida y ligada (BANDED_HEAD). El autor reporta que el mismo archivo `.pdx v2` funciona sin repacking en NVIDIA CUDA (sm_61, sm_75, sm_86, sm_89, sm_120) y en AMD ROCm HIP Wave32 (gfx1030, gfx1031, gfx1100, gfx1101, gfx1201), con una divergencia entre silicios medida de KL = 1,68e-06 nats.

Es relevante ahora porque demuestra una via practica para servir modelos de 2B con ventana de 64K en hardware consumer antiguo (una GTX 1070 de 2016 o una RX 6900 XT) con velocidades de decodificacion que superan los 200 tok/s en el caso de la GTX 1070 y los 570 tok/s en la RX 6900 XT con profundidad especulativa K=4. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base Qwen3.5-2B aparece referenciado pero sus especificaciones propias no estan detalladas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) con cabeza de borrador MTP_DENSE_1L y cabeza de salida BANDED_HEAD compartida y ligada; runtime paradox-inference `.pdx v2` |
| Parametros totales | 2B (modelo base); 1.940.914.176 parametros cuantizados auditados en el empaquetado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (arena estatica de 64K) |
| Tipos de cuantizacion | Cuantizacion propia del formato `.pdx v2` a 4,137 bpw efectivos, con auditoria FWHT-Q8 sobre 16.777.216 elementos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdx v2` (contenedor propietario de paradox-inference); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de 2B parametros de Alibaba Qwen Team, sobre el que se aplica un proceso de cuantizacion y empaquetado IDP-Trellis para el runtime paradox-inference. El contenedor `.pdx v2` realiza una unica asignacion de memoria (single-allocation) e incluye de forma nativa una cabeza de borrador especulativa MTP_DENSE_1L de una capa y una cabeza de salida BANDED_HEAD compartida y ligada, lo que permite decodificacion especulativa sin modelos auxiliares externos. El tamano total del contenedor es de 1.011.056.640 bytes (964,22 MiB) a 4,137 bpw efectivos.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica documentada se centra en el runtime: arena estatica de 64K de 1.842.987.008 bytes (1,7164 GiB) con cero crecimiento de VRAM/GTT en estado estacionario, soporte de un unico archivo identico para CUDA y ROCm sin repacking en host, y una fidelidad sellada de 16.384 tokens en BF16 con KL medio de 0,016148 nats frente a BF16, mediana de 0,000265 nats, acuerdo top-1 del 96,51% y cero flips en 11.560 casos de alta confianza (p > 0,90). La auditoria de desempaquetado y FWHT-Q8 reporta cero discrepancias sobre 1.940.914.176 parametros cuantizados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no se detallan capacidades especificas adicionales en la informacion disponible).
- Decodificacion especulativa integrada con profundidad optima K=4, con cero divergencias codiciosas en 40.960 casos sobre cuda/sm_61 y hip/gfx1030.
- Contexto largo de hasta 65.536 tokens en una arena estatica de 64K.
- Inferencia en GPUs con 4 GB o mas de VRAM mediante `--vram-reserve-mib 512`.
- Coexistencia residente 24/7 en tarjetas de 8 GB con compactacion.
- Compatibilidad con servidor OpenAI-compatible mediante `paradox-run --serve`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con GPU de 4 GB: el modelo cabe en una arena estatica de 1,7164 GiB y permite mantener conversaciones multi-turno con contexto de 64K en tarjetas modestas, sin necesidad de descargar pesos a RAM.
- Servicio de inferencia compatible con OpenAI en estaciones de trabajo: `paradox-run --serve` expone un endpoint HTTP en el puerto 8080 con contexto de 65.536 tokens y decodificacion especulativa K=4, lo que facilita integrarlo en herramientas que ya hablan la API de OpenAI.
- Despliegue residente 24/7 en tarjetas de 8 GB: el modo `--coexist` con compactacion permite convivir con otras cargas en la misma GPU y mantener el modelo cargado de forma permanente, con idle en P8 de 5,69-5,93 W en una GTX 1070 FE.
- Procesamiento de documentos largos en hardware consumer: los 65.536 tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o transcripciones sin trocear el texto en la GTX 1070 (137,8 tok/s con K=4 a 64K) o en la RX 6900 XT (371,3 tok/s).
- Prototipado y evaluacion de pipelines de decodificacion especulativa: el paquete incluye `paradox-probe` con la suite `qualify`, util para validar el comportamiento bit-exacto entre silicios (KL sm_61 vs gfx1030 de 1,68e-06 nats) antes de desplegar en produccion.
- Investigacion sobre cuantizacion de bajo bit ancho: la auditoria FWHT-Q8 y las metricas de fidelidad BF16 (KL medio 0,016148 nats, top-1 96,51%) sirven como referencia reproducible para estudiar el impacto de 4,137 bpw en modelos de 2B.
- Inferencia en GPUs AMD consumer: el soporte nativo de ROCm HIP Wave32 en gfx1030, gfx1031, gfx1100, gfx1101 y gfx1201 permite usar el mismo archivo en RX 6900 XT y otras tarjetas AMD sin conversion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de rendimiento y fidelidad del runtime:

| Metrica | Valor |
|---|---|
| KL medio vs BF16 (16.384 tokens) | 0,016148 nats (cuda/sm_61) / 0,016150 nats (hip/gfx1030) |
| KL mediana vs BF16 | 0,000265 nats |
| Acuerdo top-1 vs BF16 | 96,51% |
| Flips en alta confianza (p > 0,90) | 0 de 11.560 (0,000%) |
| Divergencia entre silicios | KL(sm_61 \|\| gfx1030) = 1,68e-06 nats (98,52% bit-exacto en 4,07B logits) |
| Divergencias codiciosas con K=4 | 0 de 40.960 |
| Throughput GTX 1070 FE, 4K, K=4 | 214,5 tok/s (0,544 J/t) |
| Throughput GTX 1070 FE, 64K, K=4 | 137,8 tok/s (0,885 J/t) |
| Throughput RX 6900 XT, 4K, K=4 | 572,8 tok/s (0,286 J/t) |
| Throughput RX 6900 XT, 64K, K=4 | 371,3 tok/s (0,585 J/t) |
| Prefill GTX 1070 FE (pp512/pp2048/pp8192) | 2.474 / 2.368 / 2.051 tok/s |
| Prefill RX 6900 XT (pp512/pp2048/pp8192) | 7.182 / 6.910 / 6.028 tok/s |

## Requisitos de hardware

- VRAM estimada: 1.842.987.008 bytes (1,7164 GiB) para la arena estatica de 64K; cualifica GPUs de 4 GB o mas con `--vram-reserve-mib 512`.
- GPU validadas: GTX 1070 FE (cuda/sm_61), RX 6900 XT (hip/gfx1030); soporte declarado adicional en sm_75, sm_86, sm_89, sm_120, gfx1031, gfx1100, gfx1101 y gfx1201.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas; con 8 GB permite coexistencia residente 24/7 con compactacion.
- Opciones de despliegue: runtime paradox-inference >= 0.6.0 (`paradox-run --serve` con API compatible con OpenAI), herramienta de validacion `paradox-probe v0.2.4`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; idle en P8 de 5,69-5,93 W en GTX 1070 FE con 10/10 despertares en frio bit-exactos.
- Almacenamiento: contenedor de 964,22 MiB mas tokenizer y sumas de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-IDP-PDX | 2B | 65.536 | `.pdx v2` (4,137 bpw) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors (presumiblemente) | Apache-2.0 | Hugging Face |
| Alternativas de 2B cuantizadas (GGUF Q4) | ~2B | variable segun runtime | GGUF | segun modelo base | amplia |

No se dispone de datos de rendimiento de calidad del modelo base Qwen3.5-2B en la informacion proporcionada, por lo que no es posible comparar MMLU, HumanEval ni GSM8K con alternativas. La comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- El paquete depende exclusivamente del runtime paradox-inference >= 0.6.0; no es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- El formato `.pdx v2` es propietario y no se distribuyen pesos en safetensors ni GGUF, lo que limita la portabilidad y la inspeccion independiente.
- El repositorio tiene 0 descargas y 0 likes, y el autor es un usuario individual: no hay validacion externa de las metricas reportadas.
- No se detallan los idiomas soportados ni las capacidades de tool calling, agentes o vision del modelo base en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse de forma independiente antes de uso en produccion.
- La licencia Apache-2.0 del modelo base y del runtime permite uso comercial, pero el empaquetado concreto no incluye garantias ni soporte.
- Las cifras de fidelidad (KL medio 0,016148 nats) se midieron sobre 16.384 tokens; el comportamiento en contextos mas largos o dominios distintos puede diferir.
- El rendimiento reportado se limita a dos GPUs concretas (GTX 1070 FE y RX 6900 XT); el resto de arquitecturas listadas no tiene cifras publicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen3.5-2B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision del modelo base citada: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Runtime paradox-inference: no disponible (no se proporciona URL en la informacion)
- Herramienta paradox-probe: no disponible (no se proporciona URL en la informacion)
