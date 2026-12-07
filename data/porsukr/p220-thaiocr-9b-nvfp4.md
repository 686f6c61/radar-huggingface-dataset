# PorsukR/P220-ThaiOCR-9B-NVFP4

## Resumen

P220-ThaiOCR-9B-NVFP4 es la variante cuantizada en NVFP4 del modelo vision-lenguaje P220-ThaiOCR-9B, desarrollado por Porsuk Rungarunsrisuk. Se trata de un modelo especializado en OCR y comprensión de documentos tailandeses: texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos. El modelo lee páginas completas y las convierte en texto plano, tablas Markdown o HTML, además de responder preguntas sobre el contenido del documento sin necesidad de reglas específicas por plantilla.

El modelo se construye mediante fine-tuning con LoRA (posteriormente fusionado) sobre Qwen3.5-9B, un transformer denso de aproximadamente 7.000 millones de parámetros. Esta variante concreta emplea cuantización NVFP4 en las capas MLP y FP8 en la atención, en formato compressed-tensors, y está pensada para servirse con vLLM sobre GPUs NVIDIA Blackwell. La versión v1.1 (24 de noviembre de 2026) introduce pesos reentrenados con un dataset mejorado y una receta de entrenamiento actualizada.

Su relevancia radica en que, según la model card, supera a todos los modelos abiertos evaluados en ThaiOCRBench (incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B) y alcanza a GPT-6.1 Sol en la media de las cinco tareas de transcripción. El modelo desactiva el modo de razonamiento (thinking off) por defecto y está entrenado y evaluado sin él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (base Qwen3.5-9B), variante cuantizada NVFP4 MLP + FP8 attention con compressed-tensors |
| Parametros totales | 6.993.894.640 (aproximadamente 7B; el nombre comercial indica 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (esta variante); el proyecto ofrece ademas BF16, FP8, W4A16 (INT4 weight-only) y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); variantes GGUF disponibles en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de tipo vision-lenguaje con pipeline `image-text-to-text`. Sobre esa base se aplicó un fine-tuning con LoRA que posteriormente se fusionó en los pesos finales. La variante NVFP4 cuantiza las capas MLP a 4 bits en formato NVFP4 y mantiene la atención en FP8, empaquetada en formato compressed-tensors para su uso con vLLM en GPUs Blackwell.

El entrenamiento se centró en OCR tailandés y comprensión de documentos, con un dataset mejorado en la versión v1.1 que incluye texto impreso, manuscrito, tablas, formularios, recibos y documentos gubernamentales. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni menciona explícitamente fases de RLHF o DPO. Una innovación destacable es la calibración específica de las cuantizaciones: los archivos de 4, 3 y 2 bits usan una imatrix construida a partir de texto OCR tailandés, y W4A16 y NVFP4 se calibraron sobre el mismo texto, con el objetivo de preservar la calidad de OCR tras la compresión. El modo thinking está desactivado tanto en entrenamiento como en evaluación, y la plantilla de chat incluida lo desactiva por defecto.

## Capacidades

- Transcripción OCR de texto impreso y manuscrito en tailandés e inglés.
- Conversión de páginas a texto plano, Markdown o tablas HTML.
- Comprensión de documentos: extracción de información clave, clasificación, interpretación de gráficos y diagramas.
- Procesamiento de formularios, recibos, PDF gubernamentales y escaneos sin reglas por plantilla.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Soporte de conversación multi-turno mediante plantilla de chat compatible con la API de OpenAI.
- Entrada de imagen más texto (image-text-to-text) con prompts en tailandés o inglés.
- Modo thinking desactivado por defecto; no se recomienda su uso para esta variante.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Digitalización de archivos gubernamentales tailandeses: el modelo convierte PDF y escaneos en texto estructurado, adecuado por su entrenamiento específico en documentos oficiales y su buen resultado en los tres conjuntos de documentos gubernamentales tailandeses citados.
- Extracción de datos de recibos y facturas: lectura de importes, fechas y líneas de detalle en texto o tablas Markdown, útil para pipelines contables automatizados.
- Procesamiento de formularios manuscritos: transcripción de campos rellenados a mano gracias a su entrenamiento específico en handwriting (CER del 16,8% en iapp según la model card).
- Parsing de tablas para análisis de datos: conversión de tablas de documentos a Markdown o HTML, facilitando su carga en bases de datos o hojas de cálculo.
- Atención al cliente sobre documentos: responder preguntas sobre el contenido de un contrato o recibo en conversaciones multi-turno, con prompts en tailandés o inglés.
- Digitalización masiva con vLLM: despliegue en GPUs Blackwell con NVFP4 para alto throughput en la conversión de lotes de páginas, usando la API compatible con OpenAI.
- Extracción de información de gráficos e infografías: interpretación de ejes, leyendas y valores en documentos técnicos o informes, capacidad evaluada en ThaiOCRBench según la model card.

## Benchmarks y rendimiento

La model card reporta resultados en ThaiOCRBench (13 tareas) y en medidas de CER sobre recortes de texto y páginas PDF. Los datos disponibles son:

| Metrica | P220-ThaiOCR-9B v1.1 | Referencia |
|---|---|---|
| ThaiOCRBench handwriting | 0,546 | 0,475 en v1.0 |
| ThaiOCRBench media 13 tareas | 0,696 | 0,674 en v1.0 |
| CER handwriting (iapp) | 16,8% | 24,4% en v1.0 |
| CER texto impreso (ocr_th) | 0,72% | 1,35% en v1.0 |
| Media 5 tareas de transcripcion ThaiOCRBench | 0,662 | GPT-6.1 Sol: 0,652 |

Según la model card, el modelo supera a GPT-6.1 Sol en la media de las cinco tareas de transcripción, en handwriting, reconocimiento de texto, parsing de tablas, parsing de gráficos e infografías, y en los recortes de openthaigpt y los tres conjuntos de documentos gubernamentales tailandeses. También afirma ser el mejor modelo abierto en ThaiOCRBench, por encima de Qwen3.6-35B-A3B y OpenThai 2.0 27B. No se dispone de la tabla completa de resultados por tarea en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,3 GB en NVFP4; se recomienda una GPU con al menos 16 GB de VRAM para contexto moderado, y 24 GB o más para contextos largos (32.768 tokens).
- GPU recomendadas: NVIDIA Blackwell (por ejemplo, B200 o RTX 50) para NVFP4; para GPUs Ada/Hopper se indica la variante FP8; para Ampere, la variante W4A16.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell con 16 GB o más; para GPUs sin soporte NVFP4 se recomienda la variante GGUF Q4_K_M (llama.cpp/Ollama) o W4A16.
- Opciones de despliegue: vLLM 0.29.0 (recomendado para NVFP4), transformers 5.17.0; para otras variantes, llama.cpp, Ollama y TGI según el formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| P220-ThaiOCR-9B-NVFP4 | ~7B (nombre 9B) | 32.768 | Apache-2.0 | Hugging Face | Mejor modelo abierto en ThaiOCRBench según la model card |
| Qwen3.5-9B | ~9B | no disponible | Apache-2.0 | Hugging Face | Modelo base del que parte P220 |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | no disponible | Hugging Face | Superado por P220 en ThaiOCRBench según la model card |
| OpenThai 2.0 27B | 27B | no disponible | no disponible | Hugging Face | Superado por P220 en ThaiOCRBench según la model card |
| GPT-6.1 Sol | no disponible (cerrado) | no disponible | propietaria | API | P220 lo supera en la media de 5 tareas de transcripcion (0,662 vs 0,652) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente con documentos tailandeses, puede tener un rendimiento inferior en otros dominios o registros.
- Riesgo de alucinación: la model card menciona un "runaway repeat" poco frecuente y recomienda `max_tokens=4096` para evitarlo; en páginas muy densas puede ser necesario aumentarlo.
- Limitaciones de idioma: solo tailandés e inglés; no se garantiza calidad en otros idiomas.
- Limitaciones de contexto: la ventana de 32.768 tokens limita el tamaño de página o el número de páginas procesadas por petición.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los términos de los datos de entrenamiento y del modelo base.
- Caveats para producción: el modo thinking debe permanecer desactivado; la variante NVFP4 requiere GPUs Blackwell y vLLM 0.29.0 o superior; para otras GPUs deben usarse las variantes FP8, W4A16 o GGUF.
- La cuantización NVFP4 puede degradar ligeramente la precisión respecto a BF16, aunque la model card indica que se calibró específicamente para preservar la calidad de OCR.

## Enlaces

- Repositorio Hugging Face (NVFP4): https://huggingface.co/PorsukR/P220-ThaiOCR-9B-NVFP4
- Modelo base BF16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-W4A16
- Variante GGUF: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- ThaiOCRBench: referencia citada en la model card, sin URL disponible en la información proporcionada
- CHANGELOG.md: referenciado en la model card, sin URL disponible en la información proporcionada
