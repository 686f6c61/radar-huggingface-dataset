# VisualInference/OCRia-1-MLX-8bit

## Resumen

OCRia-1-MLX-8bit es una conversión cuantizada a 8 bits del modelo OCRia-1 de LlamaIndex, un modelo visión-lenguaje de 4B parámetros especializado en el parseo de documentos. Concretamente, lee la imagen de una página y la transcribe a Markdown, representando las tablas en HTML. Está construido sobre Qwen3.5-4B y esta versión ha sido empaquetada por VisualInference en formato mlx-vlm para su ejecución en Apple Silicon, manteniendo el torre de visión en bf16 y cuantizando las capas lineales y los embeddings del modelo de lenguaje a 8 bits con grupos de 64.

La relevancia de esta build radica en que hace viable un modelo de parseo documental de calidad en Macs con 16 GB de memoria unificada, con un peso de 4,78 GiB y un pico de memoria de 6,4 GiB en una página completa. Frente a los pesos bf16 originales, la transcripción es prácticamente idéntica (similitud de 1.000 en tres de cuatro páginas de prueba y 0.998 en la cuarta) y el decode es aproximadamente un 78 % más rápido en el hardware de referencia.

Es importante señalar que el modelo no es de código abierto: los pesos se distribuyen bajo la OCRia-1 Model and Code License, una variante modificada de OpenRAIL-M con restricciones de uso comercial y una cláusula de no competencia frente a LlamaParse y LlamaCloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (fine-tune de Qwen3.5-4B) con torre de visión |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, grupos de 64 (modelo de lenguaje); torre de visión en bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas con matemáticas manuscritas en checo) |
| Licencia | ocria-1-license (OpenRAIL-M modificada, con restricciones de uso) |
| Formato de pesos | safetensors en formato mlx-vlm (MLX) |

## Arquitectura y entrenamiento

OCRia-1 es un modelo visión-lenguaje construido como fine-tune de Qwen3.5-4B, que combina un codificador de visión con un modelo de lenguaje transformer. La tarea para la que fue entrenado es la transcripción estructurada de páginas: recibe una imagen de página y genera Markdown, con las tablas codificadas en HTML. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información correspondería al informe técnico del modelo original de LlamaIndex.

Esta build concreta no reentrena nada: aplica cuantización affine de 8 bits con grupos de 64 sobre las capas lineales y los embeddings del modelo de lenguaje, y convierte el resto de tensores de float32 a bf16. La torre de visión se mantiene en bf16 para preservar la calidad de transcripción. No se incluye el código de grounding de cajas de layout (`ocria_grounding/`), que depende de mapas de atención de Transformers y no está disponible en MLX.

## Capacidades

- Transcripción de imágenes de páginas completas a Markdown.
- Representación de tablas en HTML, incluyendo tablas densas (se han probado tablas de 163 celdas).
- Lectura de datos a partir de gráficos (por ejemplo, extracción de valores de un gráfico de líneas).
- Reconocimiento de texto manuscrito (se ha probado con matemáticas manuscritas en checo).
- Preservación de formato de texto: negritas, subrayados y otros estilos.
- Procesamiento de una página por petición, con prompt de sistema fijo y sin texto de usuario.
- No dispone de tool calling ni de capacidades de agente según la información disponible.
- El modo thinking debe desactivarse: con él activo, el modelo responde en un formato incorrecto.

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte formularios escaneados (por ejemplo, formularios de seguros con tablas de más de 160 celdas) en Markdown estructurado, preservando la tabla como HTML para su posterior procesamiento.
- Extracción de datos de gráficos en informes: permite leer valores numéricos directamente de gráficos de líneas y llevarlos a un formato tabular, útil en pipelines de análisis financiero o científico.
- Procesamiento de documentos manuscritos: transcripción de apuntes o cálculos manuscritos, incluyendo contenido matemático, para su indexación o revisión.
- Construcción de bases de conocimiento sobre PDFs: renderizando cada página a 200-300 DPI, el modelo genera Markdown listo para ingestión en sistemas RAG, con tablas ya en HTML.
- Automatización de flujos documentales en local: al ejecutarse en Apple Silicon con mlx-vlm, permite procesar documentos sensibles sin enviar imágenes a servicios en la nube.
- Prototipado e investigación en parseo documental: con licencia gratuita para investigación y uso personal, es adecuado para experimentar con pipelines de OCR estructurado y comparar contra alternativas.
- Procesamiento de notificaciones y comunicaciones oficiales: la build ha demostrado transcribir avisos con formato complejo (negritas, subrayados) con alta fidelidad, útil para la gestión documental de organismos o despachos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (ParseBench, olmOCR-bench) para esta build; la model card indica explícitamente que no se ejecutaron. Sí se incluye una prueba de humo comparando esta build con los pesos bf16 originales en mlx-vlm sobre un Mac mini M4 Pro con 48 GB:

| Página | Tokens de salida | Similitud con bf16 | Decode, esta build | Decode, bf16 |
|---|---|---|---|---|
| Formulario de seguros con tabla de 163 celdas | 1977 | 1.000 | 47,9 tok/s | 27,2 tok/s |
| Gráfico de líneas (datos leídos del gráfico) | 432 | 1.000 | 48,4 tok/s | 27,3 tok/s |
| Matemáticas manuscritas (checo) | 342 | 1.000 | 48,1 tok/s | 26,6 tok/s |
| Aviso de audiencia, texto formateado | 1069 | 0.998 | 48,1 tok/s | 26,5 tok/s |

El procesamiento del prompt ronda los 500 tok/s en esa máquina, con aproximadamente 1.300 tokens de prompt por imagen de página.

## Requisitos de hardware

- VRAM/memoria: 4,78 GiB de pesos y un pico de 6,4 GiB en una página completa. La model card recomienda Macs con 16 GB de memoria unificada o más (8 GB es ajustado).
- GPU: diseñado para Apple Silicon; probado en un Mac mini con M4 Pro y 48 GB. No se indica soporte para GPU NVIDIA en esta build (el formato es MLX, no CUDA).
- GPU de consumo: cabe en equipos Apple Silicon de gama consumer con memoria unificada suficiente; no aplica a GPUs dedicadas tipo RTX 4090 al no haber build CUDA en este repositorio.
- Despliegue: mlx-vlm (comando `mlx_vlm.generate` o API de Python `load`/`generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: aproximadamente 48 tok/s de decode y 500 tok/s de procesamiento de prompt en M4 Pro; las páginas densas pueden requerir más de 20.000 tokens de salida, por lo que la latencia por página puede ser elevada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OCRia-1-MLX-8bit (esta build) | 4.539 M | no disponible | ocria-1-license (restrictiva) | Hugging Face, formato MLX | Fine-tune de Qwen3.5-4B; 4,78 GiB de pesos; probado en Apple Silicon |
| OCRia-1-MLX-4bit | 4.539 M | no disponible | ocria-1-license | Hugging Face, formato MLX | 2,83 GiB de pesos; transcripciones casi idénticas a bf16 según la model card |
| OCRia-1 (original, bf16) | 4.539 M | no disponible | ocria-1-license | Hugging Face | Pesos de referencia; incluye código de grounding en Transformers/CUDA |
| Qwen3.5-4B (modelo base) | 4.000 M aprox. | no disponible | Apache 2.0 | Hugging Face | Modelo generalista; no especializado en parseo documental |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: no es open source. El uso es gratuito para investigación, uso personal y organizaciones con menos de 2 M$ de ingresos anuales y de financiación; por encima de esos umbrales se requiere licencia comercial de LlamaIndex. También se prohíbe su uso en productos de parseo documental, OCR o extracción que compitan con LlamaParse o LlamaCloud.
- Esta build no está hecha ni respaldada por LlamaIndex; los cambios de cuantización y conversión son responsabilidad de VisualInference.
- El modo thinking debe permanecer desactivado; con él activo, el modelo produce respuestas en formato incorrecto.
- Requiere un prompt de sistema específico (`prompt.txt`) y una única imagen de página por petición, sin texto de usuario.
- El grounding de cajas de layout no está disponible en MLX, al depender de mapas de atención de Transformers.
- No se han ejecutado benchmarks estándar de parseo (ParseBench, olmOCR-bench) sobre esta build; las pruebas se limitan a cuatro páginas en una única máquina.
- Riesgo de alucinación en tablas densas o gráficos complejos no cuantificado; la model card no aporta tasas de error.
- Idiomas soportados no documentados; solo hay evidencia anecdótica de contenido en checo.
- En la cuarta página de prueba, la build 8-bit cierra las etiquetas de negrita y subrayado antes de lo esperado, lo que puede afectar al formato en documentos con estilos anidados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/OCRia-1-MLX-8bit
- Build 4-bit: https://huggingface.co/VisualInference/OCRia-1-MLX-4bit
- Modelo original: https://huggingface.co/llamaindex/OCRia-1
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Contacto de licencias de LlamaIndex: https://www.llamaindex.ai/contact
