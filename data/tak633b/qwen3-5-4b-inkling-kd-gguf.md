# tak633b/qwen3.5-4b-inkling-kd-gguf

## Resumen

`tak633b/qwen3.5-4b-inkling-kd-gguf` es un fine-tune experimental por destilación de conocimiento del modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario `tak633b` en formato GGUF cuantizado `Q4_K_M` (2,57 GiB). El objetivo declarado es obtener inferencia práctica en japonés sobre portátiles Windows de 16 GB de RAM usando CPU exclusivamente y `llama.cpp` sin modificar, con el modo de razonamiento desactivado (`--reasoning-budget 0`).

La destilación se realizó a nivel de secuencia desde un profesor local denominado `Inkling-2-Mini` sobre 2.061 pares de instrucción en japonés y código, más 300 pasajes de Wikipedia en japonés como anclaje anti-olvido. Se aplicó LoRA (rango 16, alpha 32) sobre las capas lineales del `language_model`, se fusionó en BF16 y se cuantizó a `Q4_K_M` con `llama.cpp` build `b8880`.

Su relevancia es acotada pero concreta: demuestra un flujo completo de destilación y cuantización para despliegue local en CPU con foco en cumplimiento estricto de formato y eficiencia de tokens, a costa de una licencia Apache 2.0 heredada y de un estado explícitamente experimental. El modelo base emplea una arquitectura híbrida con tensores `ssm_alpha`/`ssm_beta` separados, lo que condiciona la versión mínima de `llama.cpp` necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en `Qwen/Qwen3.5-4B` (tensores SSM `ssm_alpha`/`ssm_beta` separados; detalles completos no disponibles) |
| Parametros totales | 4,21 B |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la model card; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | `Q4_K_M` (GGUF, 2,57 GiB; el autor cita 2,71 GB en la tabla de benchmarks) |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp` build `b8880` o superior) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` en BF16. La arquitectura del base es híbrida, con tensores de estado separados `ssm_alpha` y `ssm_beta` (426 tensores en el export GGUF), lo que implica que builds antiguos de `llama.cpp` que esperan tensores `ssm_ba` combinados fallarán al cargar. La torre de visión del modelo base no se modificó durante el ajuste.

El entrenamiento consistió en un SFT en dos etapas en BF16 sobre una NVIDIA L4, con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las capas lineales de `language_model`. La pérdida de validación evolucionó de 1,1207 a 0,8313 y finalmente a 0,8209. El dataset de destilación contiene 2.061 pares de chat en japonés/código/instrucción distribuidos en seis categorías (explicación, resumen y redacción de negocios, extracción factual, lógica y matemáticas, programación y restricciones estrictas de formato), generados por el profesor `Inkling-2-Mini` con `reasoning_effort=low` y solo contenido de respuesta (sin trazas de razonamiento en inglés ni fugas de CJK no japonés). Se añadieron 300 pasajes planos de Wikipedia en japonés como anclaje anti-olvido, disjuntos de los conjuntos de evaluación. Tras el ajuste, el modelo se fusionó en BF16 y se cuantizó a `Q4_K_M` con `llama.cpp b8880`.

## Capacidades

- Generación de texto en japonés e inglés con foco en respuestas densas en japonés.
- Cumplimiento estricto de formato (JSON y restricciones de formato): mejora de 2/9 a 8/9 en la categoría de formato estricto según la evaluación del autor.
- Razonamiento lógico y matemático básico: 4/5 en la categoría de lógica y matemáticas de la evaluación interna.
- Extracción factual y resumen de documentos en japonés.
- Programación y asistencia de código en japonés (categoría de código del dataset de destilación).
- Modo de razonamiento desactivable mediante `--reasoning-budget 0`; el autor recomienda explícitamente usarlo en modo Think=OFF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: la torre de visión del base no se modificó, pero no se documenta su uso ni disponibilidad en el GGUF.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente local en japonés en portátiles Windows de 16 GB: el `Q4_K_M` de 2,57 GiB con un conjunto de trabajo de ~3,2 GiB de RAM permite ejecutar `llama-server` en CPU con `-ngl 0` y obtener velocidades de ~11,7–14,6 t/s de decodificación en equipos típicos, suficiente para chat interactivo.
- Generación con formato estricto (JSON, plantillas): la mejora de 22% a 89% en cumplimiento de formato estricto lo hace adecuado para pipelines que requieren salida parseable sin post-procesado pesado, por ejemplo extracción de campos de documentos en japonés.
- Extracción factual y resumen de textos en japonés: la categoría de extracción factual del dataset de destilación y el anclaje con Wikipedia lo orientan a tareas de recuperación y condensación de información.
- Asistencia de código en japonés: el dataset incluye una categoría de programación y el autor reporta ausencia de fugas de CJK no japonés, lo que reduce artefactos en respuestas técnicas.
- Evaluación e investigación de destilación: sirve como referencia reproducible de un pipeline LoRA + fusión BF16 + cuantización GGUF con medición de perplejidad de Wikipedia (11,72 → 11,74, +0,17%) para estudiar el olvido catastrófico.
- Prototipado de servidores compatibles con OpenAI en local: el ejemplo usa `llama-server` con endpoint `/v1/chat/completions`, útil para probar integraciones de cliente sin GPU.
- Pruebas de razonamiento con presupuesto de cómputo controlado: el flag `--reasoning-budget 0` permite medir el impacto de desactivar el razonamiento en latencia y longitud de salida (182 tokens de media frente a 301 del base).

## Benchmarks y rendimiento

Evaluación del autor con Think=OFF, `llama.cpp b8880`, `Q4_K_M`, `temp=0.0`, en Apple M5 Max:

| Metrica | Base `Qwen3.5-4B` | `4B-InklingKD-v2` | `Gemma-4-E4B-it` |
|---|---:|---:|---:|
| Parámetros / tamaño GGUF | 4,21 B / 2,71 GB | 4,21 B / 2,71 GB | 7,52 B / 4,96 GB |
| CPU (`-ngl 0 -t 8`, `pp2048` / `tg128`) | 85,2 / 35,0 t/s | 83,8 / 34,1 t/s | 72,5 / 31,5 t/s |
| Metal (`pp2048` / `tg128`) | 3349 / 123 t/s | 3025 / 106 t/s | 2424 / 103 t/s |
| JCommonsenseQA (100q) | 90,0% | 93,0% | 92,0% |
| MGSM-ja (100q, Think=OFF) | 14,0% | 18,0% (+4,0 pt) | 24,0% |
| Perplejidad Wikipedia (`val_jawiki20`, 20 artículos) | 11,72 | 11,74 (+0,17%) | — |
| Completado práctico held-out (50q) | 31/50 (62%) | 46/50 (92%) | 33/50 (66%) |
| Cumplimiento de formato estricto (cat. f) | 2/9 (22%) | 8/9 (89%) | 5/9 (56%) |
| Lógica y matemáticas (cat. d) | 3/5 | 4/5 | 4/5 |
| Fugas de CJK no japonés (50q) | 1 | 0 | 0 |
| Tokens de salida medios / latencia (Metal) | 301 tok / 3,1 s | 182 tok / 2,0 s | 283 tok / 3,2 s |

Referencia de velocidad en CPU Windows: Intel Core i7-13700F (`-ngl 0 -t 16`, solo CPU) alcanza 19,47 t/s de decodificación (`tg128`) y 125,2 t/s de prefill (`pp512`). En un portátil Windows típico de 16 GB (60–75% de ancho de banda de memoria) se estima ~11,7–14,6 t/s de decodificación.

## Requisitos de hardware

- VRAM/RAM estimada: 2,57 GiB para el archivo `Q4_K_M` y aproximadamente 3,2 GiB de conjunto de trabajo en RAM; ejecutable en CPU sin GPU.
- GPU recomendadas: no se documentan requisitos de GPU; el autor evalúa en Apple M5 Max con Metal y en CPU Intel Core i7-13700F.
- Compatibilidad con GPU de consumo: no se reportan pruebas en RTX 4090, RTX 3090 ni similares; el objetivo declarado es CPU en portátiles de 16 GB.
- Opciones de despliegue: `llama.cpp` build `b8880` o superior (obligatorio por los tensores `ssm_alpha`/`ssm_beta` separados), `llama-server` con API compatible con OpenAI en `/v1/chat/completions`; se incluye un kit de lanzamiento Windows (`dist/` con `.bat` y `.ps1`) y guía `dist/README-windows.md`.
- Flags recomendados: `-fa 1 -c 8192 --reasoning-budget 0 --repeat-penalty 1.05 --temp 0.6 --top-p 0.9`.
- Latencia y throughput: ~11,7–14,6 t/s de decodificación en portátil Windows típico; 19,47 t/s en i7-13700F; 34,1 t/s en CPU de Apple M5 Max con `-t 8`; 106 t/s en Metal. Latencia media de salida de 2,0 s para 182 tokens en Metal según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `tak633b/qwen3.5-4b-inkling-kd-gguf` | 4,21 B | No especificado (ejemplo con 8192) | JCommonsenseQA 93,0%; MGSM-ja 18,0%; formato estricto 89% | Apache 2.0 | GGUF en Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-4B` (base) | 4,21 B | No disponible | JCommonsenseQA 90,0%; MGSM-ja 14,0%; formato estricto 22% | Apache 2.0 (según el fine-tune) | Hugging Face |
| `Gemma-4-E4B-it` | 7,52 B | No disponible | JCommonsenseQA 92,0%; MGSM-ja 24,0%; formato estricto 56% | No disponible en la información proporcionada | No disponible en la información proporcionada |

El fine-tune mejora al base en japonés práctico y formato estricto con un coste mínimo de perplejidad de Wikipedia, pero queda por detrás de `Gemma-4-E4B-it` en MGSM-ja (18,0% frente a 24,0%) pese a ser más pequeño.

## Limitaciones y advertencias

- Estado experimental: el autor lo describe como build de prueba para investigación personal y pruebas locales en CPU, no para despliegue en producción.
- Modo de razonamiento: con el razonamiento activado por defecto el modelo puede recurrir a trazas largas de razonamiento en inglés heredadas del base; se recomienda `--reasoning-budget 0`.
- Compatibilidad de `llama.cpp`: requiere build `b8880` o superior; builds anteriores fallan al cargar por la diferencia entre tensores `ssm_alpha`/`ssm_beta` y `ssm_ba`.
- Rendimiento matemático limitado: MGSM-ja de 18,0% en modo Think=OFF, muy por debajo de alternativas como `Gemma-4-E4B-it` (24,0%) y con margen amplio de mejora.
- Idiomas: solo japonés e inglés; no hay datos de soporte para español ni otros idiomas.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Alucinación: no se reportan tasas de alucinación medidas; el autor solo reporta ausencia de fugas de CJK no japonés en 50 consultas.
- Licencia: Apache 2.0, permisiva para uso comercial, aunque el estado experimental y la falta de evaluación de seguridad desaconsejan su uso comercial sin validación propia.
- Trazabilidad: 0 descargas y 0 likes en el momento de la consulta; no hay revisión independiente de los resultados de benchmarks, que son autoinformados por el autor.
- Capacidades de visión no verificadas en el GGUF pese a que la torre de visión del base no se modificó.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/qwen3.5-4b-inkling-kd-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de `llama.cpp` (build `b8880` o superior): https://github.com/ggml-org/llama.cpp
- Guía de lanzamiento Windows incluida en el repositorio: `dist/README-windows.md`
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
