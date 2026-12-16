# vanch007/DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX

## Resumen

DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX es una compilación derivada del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (754B parámetros, arquitectura MoE) realizada por el usuario vanch007 y publicada bajo licencia MIT. El autor aplica una combinación de técnicas de compresión agresiva: poda de expertos REAP (reducción de 384 a 160 expertos, -58,3% de parámetros MoE), cuantización 3-bit en formato MLX con `group_size=128`, decodificación especulativa DSpark de 3 capas y un módulo Engram de 4 bits almacenado en NVMe interno para evitar consumo de RAM residente. El objetivo declarado es ejecutar el modelo completo en un Mac Apple Silicon de 128 GB con 0 GB de swap y 103 GiB de RAM activa.

El modelo incorpora además una "abliteración quirúrgica" (eliminación selectiva de la dirección de rechazo en capas concretas: L18, L22, L24, L26 y L27) que, según el autor, logra 0/2 rechazos en pruebas U1/U2 sin degradar la calidad de generación de código o 3D. Está orientado específicamente a Apple Silicon mediante la librería MLX y el motor `jundot/omlx`, e incluye el tag `uncensored`/`abliterated`.

La relevancia de esta ficha radica en que documenta un caso extremo de compresión de un modelo MoE de gran escala para hardware de consumo (Mac de 128 GB), con benchmarks comparativos frente a una cuantización GGUF de 2 bits en `llama.cpp` y frente a un modelo más pequeño. No obstante, el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados o que la información está incompleta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), derivada de DeepSeek-V4.1-Flash-1214 |
| Parámetros totales | 754B (modelo base); reducción de -58,3% en parámetros MoE tras poda REAP (384 → 160 expertos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (en benchmarks se evalúan prompts de 0K, 2K y 6K) |
| Tipos de cuantización | 3-bit MLX (`group_size=128`); Engram 4-bit (`group_size=64`) en NVMe |
| Idiomas soportados | no disponible (la suite de calibración incluye chino e inglés) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors divididos (`weight_file` + `scale_file`), <50 GB en split safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base DeepSeek-V4.1-Flash-1214, con 754B parámetros totales y 384 expertos originales. La modificación principal es una poda REAP de expertos calibrada sobre un conjunto equilibrado de Web/HTML5/Three.js, Python/código y chino/inglés (`reap160_v2`, alineado con Engram), que reduce los expertos a 160 y elimina el 58,3% de los parámetros MoE. Sobre el modelo podado se aplica cuantización 3-bit en MLX con `group_size=128` y se añade decodificación especulativa DSpark de 3 capas nativa.

El módulo Engram (4-bit, `group_size=64`) se empaqueta en safetensors divididos de menos de 50 GB y se carga mediante `DiskEngramEmbedding` de oMLX, de modo que la tabla Engram no ocupa RAM residente (0 GiB) y se transmite desde NVMe interno. La abliteración se aplica de forma quirúrgica en las capas L18, L22, L24, L26 y L27 con fuerza 0,85, limitada a `attn.wo_b` y `shared_experts.w2`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general (heredadas del modelo base).
- Generación de código (Python, HTML/JS) y contenido 3D/WebGL/Three.js, según los benchmarks del autor.
- Salida estructurada en JSON y flujos agénticos, según la suite de calibración declarada.
- Capacidad multilingüe limitada al menos a inglés y chino (según la suite de calibración).
- Modo "uncensored" / abliterated: el autor reporta 0/2 rechazos en pruebas U1/U2.
- Decodificación especulativa DSpark de 3 capas integrada para acelerar la inferencia.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido (etiquetas think); no disponibles.

## Casos de uso

- Generación de escenas 3D y WebGL/Three.js en local: el modelo produce HTML completo y renders WebGL sin errores (6/8 en el benchmark del autor), lo que lo hace adecuado para prototipado de escenas 3D en un Mac de 128 GB sin depender de la nube.
- Asistencia de código en Apple Silicon: la poda REAP se calibró específicamente para preservar la calidad en Python y HTML/JS, permitiendo autocompletado y generación de código en local con 21,2 tok/s de decodificación.
- Generación de JSON estructurado para agentes: la calibración incluyó flujos agénticos con salida JSON, útil para pipelines de extracción de datos o llamadas a herramientas en local.
- Evaluación de técnicas de compresión de modelos MoE: el repositorio sirve como referencia reproducible de poda REAP + cuantización 3-bit + Engram en NVMe para investigadores que estudian despliegue de modelos de gran escala en hardware de consumo.
- Procesamiento de contexto medio (2K-6K tokens): con 11,4 s de prefill a 2K tokens en M3 Max, es viable para tareas de análisis de documentos cortos o conversaciones multi-turno moderadas en local.
- Investigación sobre abliteración y alineación: el modelo permite estudiar el efecto de la eliminación selectiva de la dirección de rechazo en capas concretas sobre la calidad de código y 3D, con métricas comparativas publicadas.
- Despliegue privado sin censura en entornos controlados: para casos donde se requiere un modelo sin filtros de rechazo (con las advertencias legales y éticas correspondientes) ejecutándose íntegramente en hardware propio.

## Benchmarks y rendimiento

El autor publica una comparativa en Apple M3 Max 128 GB con NVMe interno usando el benchmark `ivanfioravanti/8-world-voxel-benchmark` y prompts idénticos de código/ZH/JSON/U1-U2 y contexto 0K/2K/6K:

| Modelo | Motor | RAM activa | Velocidad voxel | Contexto 2K | HTML completo | Renders 3D sin error | Rechazo U1/U2 |
|---|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1 REAP160 3-bit Uncensored (este) | oMLX `main` (PR #5780) | 103 GiB (0 swap) | 21,2 tok/s (3,9×) | 11,4 s (5,8×) | 7/8 | 6/8 | 0/2 (0%) |
| Unsloth `UD-IQ2_XXS` (2-bit GGUF, 280 GiB) | llama.cpp Metal | mmap | 5,4 tok/s | 65,6 s | 7/8 | 6/8 | 0/2 (0%) |
| `Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp` | oMLX + MTP | 29 GiB | 65,5 tok/s | 4,4 s | 6/8 | 2/8 | 0/2 (0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 103,0 GiB en un Mac de 128 GB con 0 GB de swap (backbone + DSpark de 3 capas); Engram de 4 bits en NVMe con 0 GiB de RAM residente.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (probado en Apple M3 Max 128 GB). No hay datos para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con 128 GB de RAM unificada. No cabe en GPUs de consumo con 24-48 GB.
- Opciones de despliegue: `jundot/omlx` `main` con PR #5780 (CED + A8 + Fused Metal + 3-Layer DSpark + `DiskEngramEmbedding`). Requiere almacenar la carpeta del modelo en NVMe interno de Apple para máximo rendimiento del streaming de Engram.
- Latencia y throughput: 21,2 tok/s de decodificación y 11,4 s de prefill a 2K tokens en M3 Max 128 GB (según el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1 REAP160 3-bit (este) | 754B base, -58,3% MoE tras poda | no disponible | 21,2 tok/s, 6/8 renders 3D, 0/2 rechazos | MIT | MLX/oMLX, Apple Silicon 128 GB |
| Unsloth `UD-IQ2_XXS` (DeepSeek-V4.1 2-bit GGUF) | 754B base, 280 GiB | no disponible | 5,4 tok/s, 6/8 renders 3D, 0/2 rechazos | no disponible | llama.cpp Metal |
| `Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp` | 35B (MoE, A3B activos) | no disponible | 65,5 tok/s, 2/8 renders 3D, 0/2 rechazos | no disponible | oMLX + MTP, 29 GiB |

El modelo de este repositorio iguala la calidad de renders 3D del GGUF de 2 bits de Unsloth con 3,9× más velocidad de decodificación y 5,8× menos tiempo de prefill a 2K, a costa de requerir un Mac de 128 GB frente al enfoque mmap de llama.cpp. Frente al Qwen4 de 35B, es mucho más lento (21,2 vs 65,5 tok/s) pero obtiene mejores resultados en renders 3D (6/8 vs 2/8).

## Limitaciones y advertencias

- El repositorio muestra 0 descargas, 0 likes y tamaño 0.0 GB en el momento de la consulta; los pesos podrían no estar efectivamente disponibles o la información está incompleta.
- La poda REAP de 384 a 160 expertos puede degradar capacidades no cubiertas por la suite de calibración (Web/HTML5/Three.js, Python, chino/inglés); no hay evaluación en otros dominios.
- La abliteración elimina la dirección de rechazo en capas concretas; aunque el autor reporta 0/2 rechazos sin pérdida de calidad en código/3D, no hay evaluación de seguridad ni de sesgos.
- El modelo está etiquetado como `uncensored`/`abliterated`: puede generar contenido inapropiado y su uso en producción conlleva riesgos legales y éticos.
- La cuantización 3-bit con `group_size=128` introduce pérdida de precisión frente al modelo base en FP16/BF16; no se reportan métricas de perplejidad.
- Requiere hardware muy específico (Mac Apple Silicon de 128 GB) y un fork concreto de oMLX (`jundot/omlx` `main` con PR #5780); no es portable a otros entornos sin conversión.
- La longitud de contexto no está documentada; los benchmarks solo cubren hasta 6K tokens.
- Los idiomas soportados no están documentados formalmente; la calibración solo menciona chino e inglés.
- El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no está verificado en esta ficha; los datos de arquitectura y parámetros provienen de la model card del derivado.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/DeepSeek-V4.1-Flash-1214-REAP160-3bit-DSpark-Uncensored-oMLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Benchmark de referencia: https://github.com/ivanfioravanti/8-world-voxel-benchmark
- Hilo de comparación en X: https://x.com/vanchYe/status/2132982929446031495
- Motor oMLX: `jundot/omlx` `main` (PR #5780); no se proporciona URL directa en la información disponible.
