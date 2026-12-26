# randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e

## Resumen

Mellum2.1-12B-A2.5B-Instruct-oQ6e es una cuantización de 6 bits en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un modelo de mezcla de expertos (MoE) orientado a código y conversación desarrollado por JetBrains. La variante Instruct responde de forma directa sin traza de razonamiento, generando entre 6 y 7 veces menos tokens que su hermana Thinking en tareas de código, lo que reduce latencia y coste en producción.

La cuantización la ha producido randytarampi con oMLX 0.8.8 (cuantizador oQe) y reduce los pesos de 24,30 GB en bfloat16 a 10,14 GB, con unos 6,68 bits efectivos por peso. El modelo conserva la arquitectura MoE del original: 12B de parámetros totales, 2,5B activos, 64 expertos con 8 activos por token y una ventana de contexto de 131.072 tokens.

Su relevancia ahora radica en que permite ejecutar un modelo MoE de código de 12B en Macs con 24 GB o más de memoria unificada, con velocidades de decodificación superiores a 110 tok/s incluso a 16K de contexto, y con una precisión en HumanEval+ ligeramente superior a la del modelo original en bfloat16 según los benchmarks publicados por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, 64 expertos con 8 activos por token |
| Parametros totales | 12B |
| Parametros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 6 bits mixta con precisión afin (oQ6e), group_size=64, imatrix activation-aware; routers y normas en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 10,14 GB (9,44 GiB), ~6,68 bits efectivos por peso |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12B de parámetros totales y 2,5B activos por token. Utiliza 64 expertos de los que se activan 8 en cada token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La ventana de contexto alcanza los 131.072 tokens y está especializado en código y conversación en inglés.

La cuantización oQ6e se ha generado con oMLX 0.8.8 mediante cuantización afín mixta con group_size=64, ponderación de canales tipo imatrix (activation-aware), reajuste de escalas por mínimos cuadrados y verificación por capa de la salida. Los routers de la MoE y las capas de normalización se mantienen en precisión completa, y las capas sensibles de cabeza y atención se promocionan a mayor precisión. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación y comprensión de código: el modelo está especializado en tareas de programación.
- Respuesta directa sin traza de razonamiento: la variante Instruct no emite etiquetas think, a diferencia de la variante Thinking.
- Soporte de bucles de herramientas agénticos según las recomendaciones de muestreo de JetBrains (temperatura 1,0 para bucles multi-turno con herramientas).
- Contexto largo de 131.072 tokens, adecuado para repositorios y documentos extensos.
- Muestreo recomendado para chat interactivo: temperature=0.6, top_p=0.95, top_k=20.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente de programación en el IDE: el modelo responde directamente sin traza de razonamiento, lo que reduce entre 6 y 7 veces los tokens generados frente a la variante Thinking y acelera la respuesta en autocompletado y corrección de errores.
- Revisión de código y detección de bugs: con 131.072 tokens de contexto puede analizar ficheros y módulos completos en una sola pasada y señalar defectos concretos, como el ejemplo de la model card sobre la función `mean`.
- Generación de tests y parches en pipelines de CI/CD: su elevada puntuación en HumanEval+ (90,2%) lo hace adecuado para generar pruebas unitarias y correcciones automáticas integradas en flujos de integración continua.
- Atención al cliente técnica con contexto largo: la ventana de 131K tokens permite mantener conversaciones multi-turno con historiales extensos de incidencias y documentación de producto sin truncar.
- Agentes de código con uso de herramientas: el modelo admite bucles agénticos multi-paso con tool calling cuando se configura con temperatura 1,0, según la recomendación de JetBrains.
- Ejecución local en portátiles Apple Silicon: con 10,14 GB de pesos y un pico de 11,33 GB de memoria MLX a 16K de contexto, se puede desplegar en Macs de 24 GB de memoria unificada para desarrollo sin conexión.
- Documentación técnica y explicación de código: la respuesta directa y el bajo número de tokens generados facilitan resúmenes y explicaciones concisas de fragmentos de código en herramientas internas.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización, protocolo EvalPlus de 164 tareas con decodificación greedy (temperature=0.0) y presupuesto de 8.192 tokens, medidos en un Apple M3 Max de 128 GB con oMLX 0.8.8:

| Build | Pesos | bpw ef. | 1K PP / TG (tok/s) | 4K PP / TG (tok/s) | 16K PP / TG (tok/s) | Pico @16K | HumanEval | HumanEval+ |
|---|---|---|---|---|---|---|---|---|
| JetBrains BF16 | 24,30 GB | 16,00 | 2255 / 69,1 | 2096 / 68,3 | 1858 / 65,5 | 25,42 GB | 149/164 (90,9%) | 146/164 (89,0%) |
| Instruct-oQ6e (este repo) | 10,14 GB | 6,68 | 2219 / 124,1 | 1998 / 122,5 | 1774 / 112,7 | 11,33 GB | 151/164 (92,1%) | 148/164 (90,2%) |
| Instruct-oQ4e | 7,30 GB | 4,80 | 1950 / 141,9 | 1952 / 143,8 | 1765 / 128,6 | 8,48 GB | 149/164 (90,9%) | 146/164 (89,0%) |
| Instruct-oQ3.5e | 6,08 GB | 4,00 | 2310 / 169,3 | 1993 / 166,5 | 1790 / 146,9 | 7,27 GB | 148/164 (90,2%) | 144/164 (87,8%) |
| randmaru mlx-mxfp4 | 6,46 GB | 4,25 | 1720 / 150,8 | 1909 / 150,8 | 1757 / 137,1 | 7,65 GB | 148/164 (90,2%) | 142/164 (86,6%) |

PP indica prefill y TG indica decodificación (tok/s). No se han publicado en la información disponible resultados de benchmarks generales como MMLU o GSM8K para este modelo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 11,33 GB de pico en MLX a 16K de contexto con los pesos de 10,14 GB; se recomienda un equipo con 24 GB o más de memoria unificada.
- En Macs de 16 GB se recomienda usar las variantes Instruct-oQ4e (7,30 GB, pico 8,48 GB) o Instruct-oQ3.5e (6,08 GB, pico 7,27 GB).
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (mediciones en un M3 Max de 128 GB). No se dispone de datos de rendimiento para GPUs NVIDIA A100, H100 o RTX 4090 en la información proporcionada.
- Opciones de despliegue: mlx-lm >= 0.32.0 con transformers >= 5.11.0, oMLX >= 0.8.8 y LM Studio. También se puede servir mediante el servidor local compatible con OpenAI de mlx-lm.
- Throughput y latencia: 124,1 tok/s de decodificación a 1K de contexto, 122,5 tok/s a 4K y 112,7 tok/s a 16K en M3 Max; prefill de 2219, 1998 y 1774 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval / HumanEval+ | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| JetBrains/Mellum2.1-12B-A2.5B-Instruct (BF16) | 12B totales / 2,5B activos | 131.072 | 149/164 (90,9%) / 146/164 (89,0%) | Apache-2.0 | bfloat16, 24,30 GB; Hugging Face |
| Instruct-oQ6e (este repo) | 12B totales / 2,5B activos | 131.072 | 151/164 (92,1%) / 148/164 (90,2%) | Apache-2.0 | MLX safetensors, 10,14 GB; Hugging Face |
| Instruct-oQ4e | 12B totales / 2,5B activos | 131.072 | 149/164 (90,9%) / 146/164 (89,0%) | Apache-2.0 | MLX safetensors, 7,30 GB; Hugging Face |
| randmaru mlx-mxfp4 | 12B totales / 2,5B activos | 131.072 | 148/164 (90,2%) / 142/164 (86,6%) | Apache-2.0 | MLX safetensors mxfp4, 6,46 GB; Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs o fragmentos inexistentes; se recomienda validar la salida con tests.
- La variante Instruct no incluye traza de razonamiento, lo que reduce tokens pero puede penalizar tareas que requieran planificación explícita frente a la variante Thinking.
- La model card del modelo cuantizado aparece truncada en la información disponible, por lo que pueden faltar avisos de licencia o atribución completos del derivado.
- La cuantización introduce una degradación potencial de precisión frente a BF16; en los benchmarks publicados la pérdida no se observa, pero no se garantiza en todos los dominios.
- Restricción de ecosistema: los pesos en MLX solo se ejecutan en Apple Silicon con mlx-lm >= 0.32.0, oMLX >= 0.8.8 o LM Studio; no son directamente utilizables en vLLM, llama.cpp u Ollama.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de licencia y atribución del trabajo derivado, y el autor de la model card advierte de que el texto de licencia está parcialmente truncado.
- En equipos con 16 GB de memoria unificada, la variante oQ6e puede quedarse sin memoria a contextos largos; conviene usar las variantes de menor precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Hermana Thinking oQ6e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e
- Instruct oQ4e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e
- Thinking oQ4e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e
- Instruct oQ3.5e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Thinking oQ3.5e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e
- Cuantización mxfp4 alternativa: https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Instruct-mlx-mxfp4
- Repositorio oMLX: https://github.com/jundot/omlx
- Documentación del cuantizador oQe: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Investigación Mellum-MLX con el protocolo de evaluación: https://github.com/imaddde867/mellum-mlx
- Referencia arXiv: arxiv:2605.31268
