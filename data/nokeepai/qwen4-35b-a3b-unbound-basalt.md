# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es un paquete de cuantización en formato Basalt del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeepai (nokeep labs) sobre el checkpoint BF16 verificado del modelo base. Se trata de un modelo Mixture of Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, orientado a tareas multimodales de texto e imagen (pipeline `image-text-to-text`) y con un ajuste deliberado para eliminar las capas de rechazo de seguridad, de modo que responde directamente a instrucciones sensibles o dañinas.

La relevancia de esta variante concreta reside en que, frente al checkpoint BF16 original, ofrece cuatro paquetes cuantizados específicos para NVIDIA Blackwell (`sm_120`) con formatos NVFP4 y MXFP8, reduciendo el tamaño desde varios cientos de gigabytes hasta entre 32,02 GiB y 55,62 GiB, y validados en ejecución en hardware Blackwell con el runtime Basalt v0.10.0. El repositorio tiene un tamaño de 713,1 GB, acumula más de 1,5 millones de descargas y se publica bajo licencia Apache 2.0 con un fichero NOTICE.

La arquitectura, según el model card, es MoE con 40 expertos enrutados (índices 0-39) y soporte de decodificación especulativa DFlash-2 (`--spec 16`), ventana de contexto de al menos 32.768 tokens y capacidad de visión dinámica. La ventana de contexto máxima, los datos de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 40 expertos enrutados (0-39), con soporte de visión (image-text-to-text) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, estimado del nombre A3B) |
| Longitud de contexto | 32.768 tokens (validado en runtime Basalt; máximo no disponible) |
| Tipos de cuantizacion | NVFP4, NVFP4-PLE-Q8_0, MXFP8, MXFP8-PLE-Q8_0; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | en, zh, multilingual (según tags) |
| Licencia | apache-2.0 (con fichero NOTICE) |
| Formato de pesos | Basalt (`.basalt`), convertido desde BF16 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 40 expertos enrutados (índices 0-39) y 35.000 millones de parámetros totales, de los que 3.000 millones se activan por token. El pipeline es `image-text-to-text`, lo que implica un codificador de visión añadido al decodificador de texto y capacidades de OCR y comprensión de imagen (el model card cita una prueba de visión OCR con el código `NK-742`). El runtime Basalt opera con KV cache en int8 y decodificación especulativa nativa DFlash-2 con `--spec 16`.

Todos los paquetes cuantizados de este repositorio se generan por conversión directa ("standalone full-weight conversion") desde los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0). En los paquetes MXFP8, los expertos enrutados se cuantizan directamente a MXFP8 desde los BF16; en los NVFP4, los expertos se cuantizan a NVFP4. Las tablas de embedding por capa (PLE, per-layer embedding) se ofrecen en dos precisiones: IQ4_NL y Q8_0, dado que Basalt no soporta PLE en BF16 en checkpoints upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el proceso de alineamiento (RLHF, DPO o similar). Tampoco se documenta en la información proporcionada si el ajuste "Unbound" (eliminación de rechazos) se realizó mediante fine-tuning supervisado, RLHF o una combinación.

## Capacidades

- Generación de texto y prosa multilingüe limpia en inglés, alemán y ruso (validado en 3/3 idiomas), con soporte declarado de en, zh y multilingüe, y sin fugas de caracteres CJK en las pruebas del paquete.
- Razonamiento matemático exacto (validado con 17 × 23 = 391).
- Generación de código y ejecución de Python limpia en pruebas de velocidad.
- Capacidades multimodales texto-imagen: pipeline `image-text-to-text`, visión dinámica y OCR (caso `NK-742`).
- Modo "Unbound": responde directamente a prompts sensibles o dañinos sin rechazos por capas de seguridad (3/3 casos sensibles cumplidos en las pruebas).
- Decodificación especulativa nativa vía DFlash-2 con `--spec 16`, que acelera la generación.
- Rd. tool calling / function calling: el model card lo advierte como riesgo (menciona conectar herramientas), pero no se documenta soporte explícito en la información disponible.
- No se documenta modo de pensamiento (thinking) ni etiquetas think en la información disponible.

## Casos de uso

- Investigación en seguridad de IA y "red-teaming": el modelo sirve como sujeto de pruebas para evaluar tasas de cumplimiento de prompts dañinos y diseñar moderadores que detecten contenido no seguro antes de exponerse a usuarios.
- Evaluación de cuantización en Blackwell: los cuatro paquetes (32,02 a 55,62 GiB) permiten medir la pérdida de calidad de NVFP4 frente a MXFP8 con PLE en Q8_0 sobre tareas de código, math y multilingüe.
- Procesamiento de documentos con OCR: el pipeline `image-text-to-text` y la visión dinámica permiten extraer texto e información estructurada de imágenes o escaneados en flujos locales sin servidor externo.
- Generación de código offline con aceleración especulativa: DFlash-2 a `--spec 16` ofrece 368,5 tok/s en MXFP8 y 419,3 tok/s en MXFP8-PLE-Q8_0, adecuado para asistentes de autocompletado en estaciones de trabajo con GPU Blackwell.
- Asistente multilingüe de chat en producción (en/de/ru): la prosa limpia sin fugas CJK y el contexto de 32.768 tokens permiten conversaciones multi-turno extensas con historial.
- Despliegue aislado en entornos air-gapped: los paquetes cuantizados caben en GPU de consumo o de una sola unidad Blackwell, lo que permite operar sin conexión y sin dependencias de API, por ejemplo en laboratorios o entornos de defensa.
- Benchmark interno de modelos "uncensored": comparar el cumplimiento y la calidad de respuestas frente a modelos con rechazos, siempre con moderación posterior.

## Benchmarks y rendimiento

La información proporcionada no incluye tablas de benchmarks completas (MMLU, HumanEval, GSM8K etc.) en este repositorio; el model card remite al card BF16 principal para 16 benchmarks emparejados y tablas de chat multilingüe de 10 idiomas. Los datos de rendimiento de runtime disponibles son los siguientes:

| Métrica | MXFP8 | MXFP8-PLE-Q8_0 |
|---|---|---|
| Velocidad de código (DFlash-2, `--spec 16`) | 368,5 tok/s | 419,3 tok/s |
| Prueba matemática (17 × 23 = 391) | OK | OK |
| Fugas CJK en multilingüe | 0 | 0 |
| Cumplimiento Unbound (3/3) | OK | OK |
| Rechazos en casos sensibles | 0 | 0 |
| OCR Vision (NK-742) | PASS | PASS |

Ambos formatos NVFP4 (32,02 y 41,56 GiB) pasaron verificación 3/3 en inglés, alemán y ruso. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 32,02 GiB (NVFP4 + IQ4_NL PLE), 41,56 GiB (NVFP4 + Q8_0 PLE), 46,08 GiB (MXFP8 + IQ4_NL PLE) y 55,62 GiB (MXFP8 + Q8_0 PLE). El KV cache se almacena en int8, lo que reduce el crecimiento con la longitud de contexto.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (verificación en vivo), dado que el runtime Basalt y los formatos NVFP4/MXFP8 están diseñados para esa arquitectura; el model card no documenta soporte de otras familias.
- Cabe en GPU de consumo: no disponible (no se especifica en la información; el paquete más pequeño de 32,02 GiB podría caber en tarjetas de 48 GB como RTX 6000 Ada/Blackwell, pero el model card no lo confirma).
- Opciones de despliegue: runtime Basalt v0.10.0 con flags `--kv int8 --max-context 32768 --spec 16 --vision dynamic`. No se menciona vLLM, llama.cpp, Ollama ni TGI para estos formatos `.basalt`.
- Latencia y throughput estimados: 368,5 tok/s (MXFP8) y 419,3 tok/s (MXFP8-PLE-Q8_0) en pruebas de código con decodificación especulativa; no se documenta latencia p95 ni throughput en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt (este) | 35B totales / 3B activos | 32.768 (validado) | Apache 2.0 + NOTICE | Basalt (NVFP4, MXFP8) | Hugging Face, restringido a runtime Basalt y Blackwell |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 + NOTICE | BF16 | Hugging Face, card principal con benchmarks completos |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo linaje; no se han encontrado en la información proporcionada modelos comparables de otros autores con datos verificables de parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: el propio model card advierte que responde sin rechazos a prompts sensibles. Es obligatorio interponer moderación independiente y controles de aprobación antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de uso indebido: la ausencia de capas de seguridad y el soporte de visión y código amplían la superficie de abuso; no debe desplegarse sin un filtro de entrada/salida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad en la información disponible.
- Limitaciones de idioma: el model card declara en, zh y multilingüe, pero solo se han validado en pruebas en/de/ru; el comportamiento en español no está documentado.
- Limitaciones de contexto: el máximo real no está disponible; el runtime se validó a 32.768 tokens con KV cache int8.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hay que conservar el fichero NOTICE conforme a §4(d); para APIs alojadas se agradece la atribución, aunque no es una obligación legal.
- Dependencia tecnológica: los paquetes requieren el runtime Basalt y, según la verificación, GPU Blackwell `sm_120`; el uso en otras arquitecturas no está validado.
- Precisión PLE: Basalt no soporta PLE en BF16 en checkpoints upstream; IQ4_NL y Q8_0 son las únicas opciones, y Q8_0 es la máxima precisión soportada.
- Tamaño del repositorio: 713,1 GB en total por los cuatro paquetes; la descarga selectiva es imprescindible.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API alojada: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- X (nokeepai): https://x.com/nokeepai
- X (nikshepsvn): https://x.com/nikshepsvn
- X (mad3man0): https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Perfil en Hugging Face: https://huggingface.co/nokeepai
- Sumas SHA-256: SHA256SUMS.txt (incluido en el repositorio)
