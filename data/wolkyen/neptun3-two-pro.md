# Wolkyen/Neptun3-Two-Pro

## Resumen

Neptun3 Two Pro es un modelo de lenguaje de 1.707.657.216 parámetros (aproximadamente 1,7B) desarrollado por Wolkyen, distribuido exclusivamente en formato GGUF y orientado a despliegue en CPU y dispositivos edge. Su propuesta central es combinar un tamaño reducido con una ventana de contexto declarada de 1.048.576 tokens (`max_position_embeddings`), tool calling nativo mediante una plantilla de chat propia y un rendimiento declarado como líder en su clase en tareas agénticas.

El modelo se presenta como el mejor de la clase 1.7B en evaluación agéntica, con una media declarada de 49,6 puntos en un conjunto amplio de benchmarks que cubre agentes, código, matemáticas, contexto largo y conocimiento general. Incorpora atención híbrida con ventana deslizante de 512 tokens combinada con atención completa periódica, lo que mantiene el KV cache pequeño incluso a longitudes extremas.

La relevancia actual del modelo radica en su enfoque: cuantizaciones calibradas con importance matrix real sobre datos de chat y uso de herramientas, un archivo `IQ3_XXS` de aproximadamente 778 MiB que cabe en CPU de portátil, y licencia Apache 2.0 sin restricciones de uso comercial. No obstante, la información pública disponible es limitada y proviene casi exclusivamente de la model card del autor, por lo que los datos de rendimiento deben tratarse como declaraciones del desarrollador y no como resultados verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding-window de 512 + atención completa periódica), 28 capas, GQA 4:1 |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | IQ3_XXS, IQ3_*, Q4_K_M, Q6_K, Q8_0 (calibradas con imatrix real en los casos IQ3_* y K-quants) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`; no se distribuyen safetensors en el repo) |

Detalles arquitectónicos adicionales declarados: `hidden_size` de 2048, 8 cabezas de consulta y 2 cabezas KV, `head_dim` de 256, proyección QKV fusionada. Tamaño del repositorio: 7,9 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 28 capas con atención híbrida: una ventana deslizante de 512 tokens combinada con atención completa aplicada de forma periódica. Esta combinación busca mantener el coste del KV cache acotado y el prefill rápido incluso con contextos de hasta un millón de tokens. Emplea grouped-query attention con ratio 4:1 (8 cabezas de consulta, 2 cabezas KV) y proyección QKV fusionada, lo que reduce el footprint de memoria del cache. El `hidden_size` es de 2048 y la dimensión por cabeza de 256.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Sí se menciona que las cuantizaciones `IQ3_*` y las K-quants se calibraron con una importance matrix real calculada a partir de datos de chat y uso de herramientas, en lugar de una matriz de relleno. El modelo parece operar en un modo de razonamiento (thinking mode), dado que las evaluaciones se realizan en ese modo con temperatura 1,0, top_p 0,95 y top_k -1, pero no se documentan detalles del proceso de entrenamiento que lo habilita.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Tool calling nativo mediante plantilla de chat integrada con bloques `<tools>`, `<tool_call>` y `<tool_response>`, sin necesidad de código de pegamento externo.
- Razonamiento agéntico multi-paso: planificación, uso de herramientas y automatización de flujos.
- Capacidades de código: resolución de tareas de ingeniería de software y código científico según los benchmarks declarados.
- Razonamiento matemático, incluyendo problemas de competición (AIME, HMMT, IMO-AnswerBench).
- Manejo de contexto largo: recuperación de información en ventanas de 256k a 1M tokens y tareas de recorrido de grafos.
- Modo de razonamiento (thinking mode) empleado en las evaluaciones.
- Seguimiento de instrucciones (IFEval, IFBench).
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Agentes de automatización en dispositivos edge: el modelo puede ejecutar bucles de tool calling en CPU con cuantización `IQ3_XXS` (unos 778 MiB), lo que permite desplegar agentes locales en portátiles o hardware embebido sin GPU dedicada.
- Asistentes de atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales de conversación extensos y documentación de producto en el mismo contexto, con un KV cache reducido gracias a GQA y atención deslizante.
- Automatización de navegación y búsqueda web: los resultados declarados en BrowseComp, SWebBench y MCP-Atlas sugieren idoneidad para agentes que consultan herramientas externas y sintetizan información de múltiples fuentes.
- Análisis de bases de código completas: con contexto de hasta 1M tokens puede ingerir repositorios enteros en una sola pasada para tareas de revisión, búsqueda de referencias o generación de parches, apoyándose en las puntuaciones declaradas en SWE Verified y SWE Multilingual.
- Procesamiento de documentos largos y transcripciones: recuperación de información en ventanas de 256k-1M tokens (OpenAI-MRCR v2, AA-LCRv1.1) para resúmenes de expedientes, actas o conjuntos documentales.
- Automatización de operaciones empresariales: con soporte de function calling puede integrarse en pipelines internos para consultar APIs, actualizar registros y encadenar acciones multi-paso (evaluado en EnterpriseOps-Gym y τ³-bench Banking).
- Despliegue en CI/CD para asistencia de código: al caber en GPU de consumo con `Q4_K_M` o `Q8_0`, puede servir como revisor automático de pull requests o generador de tests en entornos con presupuesto de hardware limitado.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card del autor. Las celdas marcadas con asterisco corresponden, según el autor, a resultados reportados en model cards o papers públicos de los modelos comparados; un guion indica resultado no disponible. Todas las evaluaciones se realizaron en modo de razonamiento con temperatura 1,0, top_p 0,95 y top_k -1.

| Benchmark | Neptun3 Two Pro | Qwen3.5 2B | Gemma4 E2B | MiniCPM5 2B | LFM2.5-2.6B |
|---|---|---|---|---|---|
| Parámetros totales | 1,7B | 2,3B | 5,1B (2,3B) | 2,5B | 2,7B |
| BFCL-V4 | 55,2 | 43,6* | 36,6* | 66,6* | 61,1* |
| τ²-bench | 85,3 | 48,8* | 24,5* | 82,2 | 69,7 |
| τ³-bench Banking | 21,3 | 4,1 | 8,8 | 20,8* | 7,1 |
| VitaBench2.0 | 22,6 | 5,2 | 4,4 | 3,4 | 3,7 |
| MCP-Atlas | 41,8 | 14,8 | 12,6 | 32,2 | 3,0 |
| EnterpriseOps-Gym | 26,1 | 6,8 | 8,6 | 14,8 | - |
| ClawEval-EN | 66,9 | 47,7 | 53,1* | 58,4 | 62,9* |
| BrowseComp | 41,7 | 3,1 | 3,7 | 23,4 | 16,6 |
| SWebBench | 53,9 | 22,8 | 15,6 | 45,7 | - |
| PAgentBench | 58,8 | 34,9 | 32,8 | 59,5 | - |
| SWE Pro | 26,7 | 1,9 | - | 14,4* | 0,6* |
| SWE Verified | 59,8 | 6,8 | - | 46,4* | 6,0* |
| SWE Multilingual | 57,3 | 5,0 | - | 23,7 | 5,3 |
| SciCode | 20,1 | 6,0 | 20,5 | 26,3* | 14,2* |
| Gaokao 2026 | 118,9 | 94,0 | 81,8 | 107,9 | 93,8 |
| AIME 2026 | 70,1 | 30,8 | 37,5* | 86,5* | 45,2* |
| HMMT Feb 26 | 48,8 | 21,5 | 20,5 | 63,8* | 33,7* |
| IMO-AnswerBench | 47,1 | - | 22,6 | 63,9 | 41,2 |
| AA-LCRv1.1 | 48,0 | 21,0* | 16,3* | 59,3* | 5,7* |
| LongBench v2 | 40,4 | 38,7* | 20,5 | 43,7* | 30,3* |
| Graphwalks bfs 256k f1 | 85,1 | 60,2 | 42,5 | 71,1 | 27,0 |
| Graphwalks bfs 1m f1 | 25,7 | 7,7 | - | - | - |
| OpenAI-MRCR v2 256k-512k | 56,1 | 16,9 | - | - | - |
| OpenAI-MRCR v2 512k-1M | 19,9 | 6,0 | - | - | - |
| IFEval | 89,4 | 78,6* | 34,8 | 86,7* | 93,4* |
| IFBench | 65,5 | 41,3* | 22,7 | 66,3* | 59,2* |
| HLE (sin herramientas) | 8,7 | 2,1 | 2,5 | 8,9* | 6,2* |
| HLE (con herramientas) | 19,9 | 5,7 | 6,6 | 15,1 | 5,9 |
| GPQA | 51,3 | 44,6 | 43,8 | 55,1 | 60,7 |
| GPQA Diamond | 56,1 | 58,5 | 43,4* | 70,2* | 55,8* |
| Media | 49,6 | 22,0 | 22,5 | 46,9 | 30,4 |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible; los datos anteriores son los declarados por el autor del modelo.

## Requisitos de hardware

- VRAM/RAM mínima aproximada: tamaño del archivo del modelo más unos 200 MB de overhead de runtime y KV cache a contexto de 2k, o unos 350 MB a 8k con KV cache en `q8_0` o `f16`. Al usar solo 2 cabezas KV, el cache es reducido.
- `IQ3_XXS`: aproximadamente 778 MiB de archivo; ejecutable en CPU de portátil y dispositivos edge.
- `Q4_K_M`: cuantización recomendada como opción diaria; footprint intermedio apto para GPU de consumo.
- `Q8_0`: aproximadamente 1820 MiB de archivo, unos 2020 MB a 2k de contexto y 2170 MB a 8k; calidad casi sin pérdida.
- `Q6_K`: calibrada con imatrix; tamaño no especificado en la información disponible.
- GPU: no se indican modelos concretos recomendados. Por tamaño, cualquier GPU de consumo con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) puede alojar las cuantizaciones Q4-Q8 con offload completo; el modelo también funciona íntegramente en CPU.
- Opciones de despliegue: llama.cpp es el runtime natural dado el formato GGUF; Ollama es viable si se empaqueta el GGUF. No se confirma soporte de vLLM ni TGI en la información disponible, ya que no se distribuyen pesos en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neptun3 Two Pro | 1,7B | 1.048.576 | 49,6 (declarado) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5 2B | 2,3B | No disponible | 22,0 (declarado) | No disponible | No disponible |
| Gemma4 E2B | 5,1B (2,3B activos) | No disponible | 22,5 (declarado) | No disponible | No disponible |
| MiniCPM5 2B | 2,5B | No disponible | 46,9 (declarado) | No disponible | No disponible |
| LFM2.5-2.6B | 2,7B | No disponible | 30,4 (declarado) | No disponible | No disponible |

La comparativa se limita a los datos de la model card. Neptun3 Two Pro declara la mayor ventana de contexto de la tabla y la media más alta, aunque MiniCPM5 2B le supera en varios benchmarks individuales (BFCL-V4, AIME 2026, HMMT, GPQA Diamond, AA-LCRv1.1). No se dispone de información independiente sobre licencias ni contextos de los modelos comparados.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Verificación: todos los benchmarks provienen del autor del modelo; no hay evaluación independiente publicada en la información disponible. Algunos resultados comparativos de rivales están marcados como reportados por terceros, lo que dificulta una comparación homogénea.
- Alucinación: no se documentan tasas de alucinación ni mecanismos de mitigación. Con 1,7B de parámetros, el riesgo de fabricación de datos en tareas de conocimiento es estructuralmente alto, como refleja el 8,7 en HLE sin herramientas.
- Contexto extremo: el rendimiento cae notablemente en el extremo superior de la ventana (25,7 en Graphwalks bfs a 1M frente a 85,1 a 256k; 19,9 en MRCR v2 512k-1M frente a 56,1 en 256k-512k). No debe asumirse recuperación fiable a un millón de tokens.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar el archivo de licencia del repositorio antes de producción.
- Distribución: solo se publican pesos GGUF; no hay safetensors, lo que limita el fine-tuning estándar y el despliegue en frameworks que requieren ese formato (vLLM, TGI).
- Adopción: 636 descargas y 2 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- Entrenamiento: sin documentación sobre datos, tokens, alineación ni sesgos conocidos, lo que dificulta evaluar riesgos de sesgo y seguridad en producción.
- Fecha de creación declarada en el repositorio: 2026-12-08, dato que conviene contrastar con la fecha real de publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Neptun3-Two-Pro
- Sitio del desarrollador: https://wolkyen.com
