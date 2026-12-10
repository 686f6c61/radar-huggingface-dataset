# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es una compilación cuantizada y optimizada para Apple Silicon del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Youssofal bajo el paraguas del proyecto MTPLX. El modelo base es un Mixture-of-Experts híbrido orientado a código, agentes e imágenes, con 35 mil millones de parámetros totales y 3 mil millones activos por token, una ventana de contexto de 1 millón de tokens, tabla de memoria n-gram de 20B y cabeza de borrador especulativa integrada. Esta variante concreta emplea pesos cuantizados GPTQ de 4 bits con rotación Hadamard y calibración a 64K de contexto, manteniendo en FP16 nativo las escalas, hiperconexiones, normas y la torre de visión completa.

La motivación técnica es específica: los GPUs de Apple M1 y M2 carecen de unidades de cómputo BF16 por hardware, por lo que almacenar los tensores de punto flotante en FP16 nativo elimina la sobrecarga de conversión software. El pack ocupa 25,49 GB de pesos (38,29 GB de descarga total incluyendo la tabla n-gram de 12,80 GB) y está pensado para Macs con 64 a 192 GB de memoria unificada. Según la model card, logra 0,0339 de KL a 12K y 0,0158 de KL en sesiones reales de código, con cero picos severos de divergencia.

El modelo se distribuye con licencia Apache 2.0 y se ejecuta exclusivamente sobre MTPLX 3.0, la aplicación y CLI para macOS del autor, con motor Metal V3. No es un checkpoint portable a otros runtimes: la librería declarada es `mtplx` y el formato de pesos es safetensors empaquetado para ese motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (Qwen4 MoE con Gated DeltaNet, Qwen Sparse Attention y atención densa; incluye torre de visión) |
| Parametros totales | 35B (12.608.618.899 según safetensors del repo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (ventana nativa del modelo base); calibración de cuantización a 64K |
| Tipos de cuantizacion | GPTQ 4-bit con rotación Hadamard block-32 y codebook LUT no uniforme (grupo 32, escalas FP16); capas sensibles en 8-bit affine (grupo 64); FP16 nativo en escalas, hiperconexiones, normas y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para MTPLX; no portable a otros runtimes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE híbrido que combina capas de atención (Qwen Sparse Attention y atención densa) con capas Gated DeltaNet, un mecanismo de estado recurrente lineal. Los expertos enrutados suman 35B parámetros con 3B activos por token. Incorpora además una tabla de memoria n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP) que actúa como borrador especulativo, lo que permite decodificación especulativa nativa (denominada DFlash2 en el ecosistema MTPLX).

Sobre el modelo base, esta compilación aplica una receta de cuantización GPTQ calibrada a 64K de contexto con rotación Hadamard previa de bloque 32 sobre los 101 tensores de expertos enrutados, usando un codebook de 4 bits no uniforme con escalas FP16. Las 19 capas `down_proj` enrutadas más sensibles a la divergencia KL, los 40 MLPs de expertos compartidos (59 tensores `down_proj` y 80 `gate_proj`/`up_proj`), todas las capas Gated DeltaNet y Qwen Sparse Attention, los routers, los embeddings de tokens y el `lm_head` se mantienen en 8-bit affine con grupo 64. La torre de visión completa permanece en FP16. La calibración GPTQ usa datos reales de código y prosa. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1M tokens.
- Generación y edición de código en sesiones largas de agente (Claude Code, Codex, OpenCode, Pi, Hermes son harnesses mencionados en la model card).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión en FP16 íntegra.
- Razonamiento matemático y de varios pasos (capacidad heredada del modelo base; sin benchmarks publicados en esta variante).
- Decodificación especulativa nativa mediante cabeza MTP y modo DFlash2.
- Modo S-Mode opcional (configuración de muestreo alternativa del motor MTPLX).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base está orientado a agentes.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo se integra en harnesses de agente como Claude Code o Codex ejecutándose íntegramente en un MacBook Pro o Mac Studio con M1/M2 y 64 GB o más, sin enviar código a la nube. La ventana de 1M tokens permite cargar repositorios completos en el contexto.
- Refactorización de bases de código grandes: con contexto de hasta 64K tokens calibrado y ventana nativa de 1M, se pueden pasar múltiples ficheros y mantener coherencia entre ellos en una sola sesión.
- Análisis de capturas de pantalla y diagramas: la torre de visión en FP16 permite describir interfaces, extraer texto de imágenes y razonar sobre diagramas de arquitectura sin degradación por cuantización.
- Desarrollo de agentes autónomos locales: la cabeza MTP y el modo DFlash2 aceleran la decodificación en bucles de razonamiento multi-paso, con 271 tok/s de decodificación en M5 Ultra según la model card.
- Prototipado y experimentación en investigación: al ser Apache 2.0 y ejecutarse en hardware de consumo Apple, sirve para reproducir experimentos de cuantización y evaluar divergencia KL en sesiones reales.
- Atención al cliente o asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentación de producto en el mismo contexto, aunque la latencia en M1/M2 será menor que en M5.

## Benchmarks y rendimiento

Datos publicados en la model card para esta variante (FP16) y su padre BF16, medidos contra el modelo base sin cuantizar:

| Pack | Pesos / Descarga | KL 12K (Top-1) | KL 12K S-Mode | KL 40 chats código (Lossless / S-Mode) | Vision |
|---|---:|---:|---:|---:|---|
| Upstream BF16 | 113,65 GB | 0,0000 (100,0%) | 0,0000 | 0,0000 | BF16 completo |
| Optimized Speed FP16 (este pack) | 25,49 / 38,29 GB | 0,0339 (94,0%) | 0,0349 (93,7%) | 0,0158 / 0,0167 | FP16 completo |

Rendimiento en MTPLX 3.0 (referencia M5 Max 40-core / 128 GB y M5 Ultra 80-core / 512 GB):

| Modo | M5 Max decode | M5 Max prefill 4K (TTFT) | M5 Ultra decode | M5 Ultra prefill 4K (TTFT) |
|---|---:|---:|---:|---:|
| Default (Lossless DFlash2) | 200,3 tok/s (ref BF16) | 5.592 tok/s (ref BF16) | 271,1 tok/s | 9.320 tok/s (0,53 s) |
| S-Mode | 221,7 tok/s (ref BF16) | 5.418 tok/s (ref BF16) | 224,3 tok/s | 9.235 tok/s (0,53 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante.

## Requisitos de hardware

- Memoria: 25,49 GB de pesos residentes más 12,80 GB de tabla n-gram; descarga total de 38,29 GB. La model card recomienda Macs con 64 a 192 GB de memoria unificada.
- GPUs compatibles: Apple Silicon M1 y M2 (esta variante FP16 está pensada específicamente para ellos por la ausencia de unidades BF16). Para M3, M4 y M5 el autor recomienda la variante BF16.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MTPLX y el motor Metal; no es desplegable en CUDA.
- Despliegue: exclusivamente mediante MTPLX 3.0 (app de Mac y CLI con motor Metal V3). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en M5 Ultra se alcanzan 271,1 tok/s de decodificación y 9.320 tok/s de prefill a 4K. En M1 y M2 el rendimiento escala con el ancho de banda de memoria y el número de núcleos GPU del chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, múltiples runtimes | Referencia de calidad; 113,65 GB de pesos |
| Optimized Speed FP16 (este pack) | 35B / 3B | 1M | Apache 2.0 | Solo MTPLX en M1/M2 | 25,49 GB de pesos; KL 0,0339 a 12K |
| Optimized Speed BF16 (mismo autor) | 35B / 3B | 1M | Apache 2.0 | Solo MTPLX en M3/M4/M5 | Recomendado para chips con BF16 nativo |
| Bare Speed FP16 (mismo autor) | 35B / 3B | 1M | Apache 2.0 | Solo MTPLX en M1/M2 | Huella más ligera, menor fidelidad |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor MTPLX: los pesos no son portables a vLLM, llama.cpp, Ollama ni otros runtimes; quedan ligados a la aplicación del autor y a macOS.
- Cuantización agresiva: 4 bits en expertos enrutados implica una divergencia KL de 0,0339 a 12K y un Top-1 del 94,0% frente al modelo base; puede afectar a tareas de alta precisión como matemáticas o código sensible.
- Restricción de hardware: esta variante FP16 está pensada para M1 y M2; en M3, M4 y M5 el autor recomienda la versión BF16. El rendimiento en M1 y M2 no está cuantificado en la model card.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: no se especifican los idiomas soportados.
- Tool calling y function calling: no confirmados explícitamente para esta variante.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la dependencia del motor MTPLX puede introducir condiciones adicionales de la aplicación, no detalladas en la información disponible.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente, sin validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Sitio del proyecto MTPLX: https://mtplx.com
