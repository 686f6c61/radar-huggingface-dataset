# onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF

## Resumen
Qwen4-35B-A3B-AP-Abliterated-GGUF es un paquete de cuantizaciones GGUF de un modelo MoE de la familia Qwen4 con 35.896.231.808 parámetros totales, en los que el sufijo A3B indica 3.000 millones de parámetros activos por token. Lo publica el usuario onemunanoyo el 6 de diciembre de 2026, partiendo de agentionai/Qwen4-35B-A3B-AP-GGUF, un export en formato AP (archivos sin PLE) del modelo Qwen4.

La ficha ofrece cinco variantes cuantizadas de la variante "abliterated", una técnica de edición de pesos diseñada para eliminar la direccionalidad de rechazo que provoca que el modelo se niegue a responder peticiones. El repositorio pesa 124,5 GB en total y acumula 27.235 descargas y 3 likes en el momento de redactar esta ficha.

Es relevante como opción para desarrolladores que necesitan ejecutar un MoE de 35.000 millones de parámetros en hardware de consumo con llama.cpp, gracias a cuantizaciones que van de Q3_K_XL a Q6_K y a un formato de pesos sin PLE que reduce el tamaño de fichero a costa de requerir una tabla n-grama externa. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (inferido del sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_XL, Q4_K_XL-fast, Q3_K_XL-fast |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

| Variante | Fichero | Tamano |
|---|---|---|
| Q6_K | Qwen4-35B-A3B-AP-Abliterated-Q6_K-noPLE.gguf | 30,24 GB |
| Q5_K_M | Qwen4-35B-A3B-AP-Abliterated-Q5_K_M-noPLE.gguf | 27,31 GB |
| Q4_K_XL | Qwen4-35B-A3B-AP-Abliterated-Q4_K_XL-noPLE.gguf | 23,10 GB |
| Q4_K_XL-fast | Qwen4-35B-A3B-AP-Abliterated-Q4_K_XL-fast-noPLE.gguf | 22,65 GB |
| Q3_K_XL-fast | Qwen4-35B-A3B-AP-Abliterated-Q3_K_XL-fast-noPLE.gguf | 19,29 GB |

Componentes auxiliares: parche MTP para los ficheros antiguos (0,55–0,72 GB segun variante) y tabla n-grama PLE compartida con el modelo base (Qwen4-35B-A3B-Q8_0-PLE.gguf del repositorio de agentionai).

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna con detalle: se sabe que es un modelo Qwen4 de tipo MoE y que los expertos enrutados de las capas 0–39 aparecen en el manifiesto de las variantes `-fast` (en Q4_K_XL-fast: gate/up en Q4_K y down en Q5_K; en Q3_K_XL-fast: gate/up en IQ3_S para las capas 0–15, IQ4_XS en 16–39 y down en Q4_K). El nombre del modelo base incluye "AP", que el autor describe como una cuantización AP sin PLE, y se referencia la tabla n-grama PLE como componente externo. No hay datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La edición "abliterated" afecta a un conjunto de tensores que varía según la variante: en Q3_K_XL-fast y Q4_K_XL-fast se aplicó una edición FP32 a 90 tensores, dejando 963 tensores sin modificar (incluidos 32 tensores MTP); en Q4_K_XL, Q5_K_M y Q6_K el README no registra cuántas capas ni qué tensores se editaron. También se menciona que las variantes `-fast` conservan intactos los bloques sin edición y las escalas fijas, y que las variantes antiguas admiten un parche MTP (0,55–0,72 GB) publicado el 7 de diciembre de 2026.

## Capacidades
- Generación de texto conversacional en un pipeline `text-generation`, según los metadatos del repositorio.
- Razonamiento y generación de código: no hay evidencia documentada en la información proporcionada; se asume por la familia Qwen4 pero no está confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los idiomas soportados figuran como no disponibles.
- Edición abliterated: elimina la direccionalidad de rechazo típica de los modelos alineados, permitiendo respuestas más directas ante peticiones sensibles.
- Soporte MTP (multi-token prediction): el repositorio incluye parches MTP que activan esa capacidad en las variantes antiguas.
- Compatibilidad de runtime: llama.cpp con soporte Qwen4 y carga mediante `--ple` para la tabla n-grama.

## Casos de uso
- Evaluación de robustez y jailbreak: el modelo abliterated permite comprobar cómo se comporta un LLM sin direccionalidad de rechazo, y sirve como referencia para investigar sobre alineación y seguridad en entornos controlados.
- Inferencia local en GPU de consumo: las variantes Q3_K_XL-fast (19,29 GB) y Q4_K_XL-fast (22,65 GB) permiten ejecutar un MoE de 35.000 millones de parámetros en tarjetas de 24 GB de VRAM con llama.cpp, algo inviable con un dense equivalente a fp16.
- Prototipado rápido de asistentes conversacionales con contexto largo en una estación de trabajo: se puede desplegar vía llama.cpp o servidores compatibles con `endpoints_compatible` sin depender de APIs externas.
- Generación de código con control de datos: al tener pesos locales y licencia Apache-2.0, encaja en flujos que no pueden enviar prompts a servicios gestionados.
- Investigación académica sobre cuantización y poda de MoE: las cinco variantes con distintos esquemas (Q3_K_XL, Q4_K_XL, Q5_K_M, Q6_K) permiten medir trade-offs de perplexidad y throughput en un mismo modelo.
- Benchmarking de decodificación especulativa: el soporte MTP permite comparar rendimiento con técnicas de predicción multi-token en llama.cpp.
- Base para pipelines agenticos experimentales: aunque no hay confirmación explícita de tool calling, la familia Qwen4 y el MoE con 3B activos permiten estudiar latencias en bucles multi-paso en local.

## Benchmarks y rendimiento
El repositorio remite a EVALUATION.md para las tablas completas de evaluación y mediciones de perplexidad con la build b12977 de llama.cpp, pero esos resultados no se han incluido en la información proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la variante y de la longitud de contexto. Como referencia mínima, el tamaño del fichero (19,29–30,24 GB) da una cota inferior; a contexto largo y con KV cache se requiere cabeza adicional.
- Tamaño de fichero por variante: 30,24 GB (Q6_K), 27,31 GB (Q5_K_M), 23,10 GB (Q4_K_XL), 22,65 GB (Q4_K_XL-fast), 19,29 GB (Q3_K_XL-fast).
- GPU recomendadas: para Q6_K y Q5_K_M conviene una GPU de 32–48 GB (A6000, A100 40 GB, L40S); para Q4_K_XL/Q4_K_XL-fast, GPU de 24 GB (RTX 4090, A5000, L4) puede quedarse justa, siendo seguro en 32 GB (A6000, RTX 5090); para Q3_K_XL-fast, una RTX 4090 de 24 GB debería caber con margen.
- Puede ejecutarse en GPU de consumo en las variantes Q3_K_XL-fast y Q4_K_XL-fast con offload parcial de capas en GPU menores (3090, 4080, 4090).
- No cabe en GPU de consumo (menos de 24 GB) salvo con offload intensivo a RAM o quantization adicional.
- Opciones de despliegue: llama.cpp (probado por el autor, build b12977 con soporte Qwen4 y flag `--ple` para la tabla n-grama externa). También son plausibles otros runtimes GGUF compatibles, pero no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles. El sufijo `-fast` se refiere a los ficheros upstream del 18 de diciembre y el autor indica que el rendimiento depende del runtime y del hardware.
- Requisitos adicionales: es necesario descargar la tabla n-grama PLE del modelo base (upstream Q8_0 PLE) y, para las variantes antiguas, valorar el parche MTP si se desea activar multi-token prediction.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AP-Abliterated-GGUF | 35,9B totales, ~3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF |
| agentionai/Qwen4-35B-A3B-AP-GGUF (modelo base) | 35,9B totales, ~3B activos | No disponible | No disponible en la info | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B original (no abliterated) | 35,9B totales, ~3B activos | No disponible | No disponible en la info | Apache-2.0 (presumible) | Hugging Face |
| Otros MoE abliterated de 30B+ | 30–40B | Variable | Variable | Variable | Hugging Face |

Nota: los modelos comparables no se detallan con cifras en la información proporcionada; los datos de la tabla son los únicos disponibles.

## Limitaciones y advertencias
- Los pesos están modificados mediante "abliteration", una edición que puede degradar la calidad general del modelo y provocar respuestas inapropiadas ante peticiones sensibles. No se recomienda su uso en producción orientada a usuarios finales sin moderación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado para este modelo; como todo LLM, la salida cuantizada en Q3/Q4 puede aumentar la confusión, y se recomienda validar.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución siempre que se conserven avisos de copyright; conviene revisar la licencia del modelo base (`agentionai/Qwen4-35B-A3B-AP-GGUF`) por si añade restricciones específicas.
- Los ficheros `noPLE` requieren una tabla n-grama PLE externa y el flag `--ple`; sin ella, la carga o la generación pueden ser incorrectas.
- El parche MTP del 7 de diciembre de 2026 solo aplica a los ficheros antiguos, no a los `-fast`.
- El sufijo `-fast` no garantiza mayor throughput; depende del runtime y del hardware.
- Los tamaños se expresan en GB decimales y no equivalen a requisitos exactos de VRAM/RAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF
- Modelo base (agentionai): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Rama del modelo base para Q4_K_XL/Q5_K_M/Q6_K: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/tree/dfe33d7909dc515e638424a947cee9e1ff5c9970
- Rama del modelo base para `-fast`: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/tree/645031f68727fc13647add7c8cb47472a9c9e5c5
- Tabla n-grama PLE reutilizable: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/blob/dfe33d7909dc515e638424a947cee9e1ff5c9970/Qwen4-35B-A3B-Q8_0-PLE.gguf
- Documento USAGE.md: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/USAGE.md
- Documento EVALUATION.md: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/EVALUATION.md
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto completo: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/MANIFEST.json
- Parche MTP (README): https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Ko-fi del autor: https://ko-fi.com/onemunanoyo
