# PorsukR/P220-ThaiOCR-9B

## Resumen

P220-ThaiOCR-9B es un modelo de visión-lenguaje de 9.653 millones de parámetros especializado en el reconocimiento y la comprensión de documentos tailandeses. Lo desarrolla Porsuk Rungarunsrisuk (usuario PorsukR en Hugging Face) mediante un ajuste fino con LoRA sobre Qwen/Qwen3.5-9B, que se fusiona posteriormente en los pesos finales. El modelo convierte páginas impresas y manuscritas, tablas, formularios, recibos, PDF gubernamentales y escaneos en texto plano, Markdown o tablas HTML, y además responde preguntas sobre el contenido de un documento sin necesidad de reglas específicas por plantilla.

La relevancia del modelo reside en su rendimiento para su tamaño: según la model card, la versión v1.1 (24 de noviembre de 2026) supera a todos los modelos abiertos probados en ThaiOCRBench, incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B, y también a GPT-6 Luna. En la media de las cinco tareas de transcripción iguala o supera a GPT-6.1 Sol (0,662 frente a 0,652). La licencia Apache-2.0 y la disponibilidad de variantes cuantizadas (FP8, W4A16, NVFP4 y GGUF) facilitan su despliegue tanto en GPU de centro de datos como en hardware de consumo.

El modelo está entrenado y evaluado sin modo de razonamiento (thinking off), y la plantilla de chat incluida lo desactiva por defecto. Soporta tailandés e inglés, con una ventana de contexto que la documentación de uso sitúa en 32.768 tokens al servir con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) derivada de Qwen3.5-9B; ajuste fino con LoRA fusionado |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantización | BF16, FP8, W4A16 (INT4 weight-only), NVFP4, GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, FP8, W4A16, NVFP4) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text, y se especializa mediante un ajuste fino con LoRA que después se fusiona en los pesos base, dando como resultado un checkpoint BF16 de 9.653 millones de parámetros (19,3 GB en el repositorio). La model card no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados; sí indica que la v1.1 se reentrenó con un conjunto de datos mejorado y una receta de entrenamiento actualizada respecto a la primera versión.

La innovación principal no está en la arquitectura sino en el proceso de cuantización orientado a la calidad OCR en tailandés: los archivos GGUF de 4, 3 y 2 bits usan una imatrix construida a partir de texto OCR tailandés, y las variantes W4A16 y NVFP4 se calibran con el mismo texto, mientras que FP8 y GGUF Q8_0 no requieren calibración. Cada archivo publicado se evaluó sobre los conjuntos de validación completos. El modelo se entrenó y evalúa sin modo de razonamiento, y la plantilla de chat lo desactiva por defecto.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en tailandés, con conversión a texto plano, Markdown o tablas HTML.
- Comprensión de documentos: extracción de información clave, clasificación de documentos, interpretación de gráficos y diagramas.
- Procesamiento de tablas, formularios, recibos, PDF gubernamentales y escaneos sin reglas por plantilla.
- Respuesta a preguntas sobre el contenido de una imagen de documento (pipeline image-text-to-text).
- Capacidades multilingües limitadas a tailandés e inglés.
- Compatibilidad con endpoints en formato OpenAI a través de vLLM.
- No dispone de modo de razonamiento (thinking off por diseño) ni de capacidades de audio.

## Casos de uso

- Digitalización de archivos gubernamentales tailandeses: el modelo convierte PDF y escaneos de documentos oficiales en texto estructurado, un escenario para el que la model card reporta resultados superiores en los tres conjuntos de documentos gubernamentales tailandeses evaluados.
- Procesamiento de formularios y recibos: extracción de campos y tablas a Markdown o HTML para su ingesta en sistemas de gestión documental, sin necesidad de definir plantillas por tipo de documento.
- Reconocimiento de manuscritos: transcripción de notas y documentos escritos a mano, con un CER de manuscrito (iapp) del 16,8 % en la v1.1 frente al 24,4 % de la versión anterior.
- Atención al cliente y búsqueda sobre documentos: el modelo responde preguntas sobre el contenido de una página (información clave, clasificación, gráficos), lo que permite construir asistentes de consulta sobre contratos, facturas o expedientes.
- Despliegue en hardware de consumo: la variante GGUF Q4_K_M o Q3_K_M permite ejecutar OCR tailandés en CPU, Mac u Ollama; incluso el Q2_K (3,9 GB) supera en precisión (menor CER) a P110-ThaiOCR-4B en BF16 según la model card.
- Integración en pipelines de producción con vLLM: el ejemplo oficial sirve el modelo con `vllm serve` y lo consume mediante el cliente OpenAI, lo que facilita su incorporación a flujos de extracción documental ya existentes.
- Análisis de infografías y gráficos: la model card indica que el modelo supera a GPT-6.1 Sol en análisis de gráficos e infografías dentro de ThaiOCRBench.

## Benchmarks y rendimiento

Resultados en ThaiOCRBench (13 tareas, 2.808 ítems; mayor es mejor). Según la model card:

| Métrica | P220 v1.1 | P220 v1.0 | GPT-6.1 Sol | GPT-6 Luna |
|---|---|---|---|---|
| Media de 13 tareas | 0,696 | 0,674 | no disponible | no disponible |
| Manuscrito (handwriting) | 0,546 | 0,475 | inferior a P220 | no disponible |
| Media de 5 tareas de transcripción | 0,662 | no disponible | 0,652 | no disponible |

Métricas CER (menor es mejor):

| Conjunto | P220 v1.1 | P220 v1.0 |
|---|---|---|
| Manuscrito (iapp) | 16,8 % | 24,4 % |
| Texto impreso (ocr_th) | 0,72 % | 1,35 % |

La model card afirma que P220 supera a GPT-6.1 Sol en manuscrito, reconocimiento de texto, análisis de tablas, análisis de gráficos e infografías, y en los conjuntos de recortes de openthaigpt y los tres conjuntos de documentos gubernamentales tailandeses. No se incluyen en la información disponible los valores numéricos completos de todos los modelos comparados ni resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 19,3 GB, por lo que la inferencia en BF16 requiere en torno a 20-24 GB de VRAM con overhead de activaciones y caché KV. Las variantes cuantizadas reducen este requisito de forma proporcional (Q2_K pesa 3,9 GB).
- GPU recomendadas por variante según la model card:
  - NVIDIA Blackwell: NVFP4.
  - NVIDIA Ada / Hopper (RTX 40xx, L40, A100, H100): FP8.
  - NVIDIA Ampere (A100, RTX 30xx): W4A16.
  - CPU, Mac u Ollama: GGUF, preferiblemente Q4_K_M (Q3_K_M o Q2_K si hay poca memoria).
- Cabe en GPU de consumo: sí, mediante GGUF Q4_K_M o Q3_K_M en llama.cpp u Ollama; en BF16 requiere GPU con al menos 24 GB.
- Opciones de despliegue: vLLM (probado con la versión 0.29.0), transformers (probado con la 5.17.0), llama.cpp y Ollama (variantes GGUF). El modelo es compatible con endpoints en formato OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| P220-ThaiOCR-9B | 9,65 B | 32.768 | Apache-2.0 | Mejor puntuación en ThaiOCRBench entre los modelos abiertos probados según la model card |
| Qwen3.5-9B | 9 B | no disponible | Apache-2.0 | Modelo base del ajuste fino; sirve de referencia en las evaluaciones |
| Qwen3.6-35B-A3B | 35 B (MoE) | no disponible | no disponible | Superado por P220 en ThaiOCRBench según la model card |
| OpenThai 2.0 27B | 27 B | no disponible | no disponible | Superado por P220 en ThaiOCRBench según la model card |
| P110-ThaiOCR-4B | 4 B | no disponible | no disponible | Modelo anterior del mismo autor; P220 Q2_K lo supera en CER según la model card |

No se dispone de los valores numéricos completos ni de las licencias de todos los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a tailandés e inglés; el rendimiento en otros idiomas no está documentado.
- Entrenado sin modo de razonamiento; la plantilla de chat lo desactiva por defecto, por lo que no se debe esperar capacidad de razonamiento extendido.
- La model card menciona un "runaway repeat" poco frecuente en la generación, mitigado con `max_tokens=4096`; en páginas muy densas puede ser necesario aumentarlo.
- Riesgo de alucinación inherente a los modelos generativos: en tareas de transcripción el prompt recomendado prohíbe explícitamente resumir, omitir o añadir explicaciones.
- Las comparaciones con GPT-6.1 Sol se realizaron con thinking en nivel bajo para el modelo cerrado y thinking off para el resto, y 15 de los 2.808 ítems de ThaiOCRBench fueron filtrados por la API de Luna y puntuados como 0; conviene tenerlo en cuenta al interpretar las diferencias.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan en la información disponible las condiciones de atribución exigidas por el modelo base.
- El repositorio tiene pocas descargas (76) y ningún "like", lo que indica una adopción todavía muy limitada y poca validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PorsukR/P220-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluación ThaiOCRBench: https://huggingface.co/datasets/typhoon-ai/ThaiOCRBench
- CHANGELOG: referenciado en la model card como CHANGELOG.md del repositorio (no se proporciona URL directa)
