# Smiling17/qwen35-2b-ocr-v3-merged

## Resumen

Smiling17/qwen35-2b-ocr-v3-merged es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-2B, publicado por el usuario Smiling17 en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a tareas de OCR (reconocimiento óptico de caracteres), y la pipeline declarada es image-text-to-text, lo que indica que el modelo acepta imágenes como entrada y genera texto. El modelo conserva la arquitectura Qwen3.5 y la licencia Apache 2.0 del modelo base.

El modelo cuenta con 2.274.069.824 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños, adecuado para despliegue en hardware de consumo. El repositorio ocupa 4,6 GB y se distribuye en formato safetensors compatible con transformers. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card.

La relevancia de este modelo radica en su especialización potencial en OCR dentro de un modelo multimodal compacto de 2B parámetros, lo que permitiría tareas de extracción de texto de imágenes con requisitos de hardware reducidos. No obstante, la información pública disponible es muy limitada: la model card es una plantilla genérica de Unsloth sin detalles sobre el dataset de entrenamiento, los benchmarks o las capacidades específicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, image-text-to-text) |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización posterior vía transformers/GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que procesa entradas de imagen y texto para generar texto (pipeline image-text-to-text). El modelo base es unsloth/Qwen3.5-2B, una versión de 2B parámetros de la familia Qwen3.5. El ajuste fino se realizó con Unsloth y la librería TRL, según la model card, lo que indica un entrenamiento supervisado (probablemente SFT) optimizado para velocidad y uso de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre "ocr-v3-merged" sugiere que el adaptador resultante del fine-tuning se fusionó (merged) con los pesos del modelo base, generando un checkpoint único. No hay detalles publicados sobre innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de texto multimodal: acepta imágenes y texto como entrada y genera texto, según la pipeline declarada image-text-to-text.
- OCR (presunto): el nombre del repositorio indica especialización en reconocimiento óptico de caracteres, aunque no hay documentación que lo confirme con métricas.
- Conversacional: la etiqueta "conversational" sugiere uso en diálogos multi-turno.
- Idiomas: únicamente inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Extracción de texto de documentos escaneados: el modelo podría procesar imágenes de facturas, recibos o formularios y devolver el texto transcrito, aprovechando su pipeline image-text-to-text y su tamaño compacto para despliegue en servidores modestos.
- Digitalización de archivos históricos: uso en pipelines de preservación documental para convertir imágenes de páginas en texto editable, con la ventaja de un modelo de 2B parámetros que reduce costes de inferencia frente a modelos multimodales mayores.
- Procesamiento de tickets y comprobantes en aplicaciones financieras: integración en flujos de contabilidad automatizada para leer importes y fechas de imágenes, aunque requeriría validación previa de precisión al no haber benchmarks publicados.
- Asistencia a personas con discapacidad visual: descripción y lectura de texto presente en imágenes capturadas por cámara, en un modelo ligero que podría ejecutarse en dispositivos con recursos limitados.
- Preprocesamiento en pipelines de RAG documental: conversión de PDFs escaneados a texto antes de la indexación vectorial, usando el modelo como etapa de OCR dentro de un sistema mayor.
- Prototipado e investigación en OCR multimodal: al ser un fine-tuning abierto con licencia Apache 2.0, sirve como punto de partida para experimentos académicos o desarrollos internos que requieran un modelo OCR pequeño y modificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16), los 2,27B parámetros requieren aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y memoria del procesador de visión; se estiman 6-8 GB en fp16.
- Cuantización: en 8 bits, aproximadamente 2,3 GB de pesos; en 4 bits, aproximadamente 1,2 GB, lo que permitiría ejecución en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 para despliegue en producción a escala.
- Cabe en GPU de consumo: sí, especialmente con cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta presente); vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura multimodal concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-v3-merged | 2,27B | no disponible | imagen-texto | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | imagen-texto | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B (referencia de familia) | ~2B | no disponible | imagen-texto | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos multimodales de ~2B para OCR) no puede completarse con datos de rendimiento porque no se han publicado métricas para este modelo. El modelo base unsloth/Qwen3.5-2B es la referencia directa más fiable.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de precisión en OCR, lo que impide evaluar su calidad frente a alternativas consolidadas.
- Model card genérica: la documentación es una plantilla de Unsloth sin información sobre el dataset, el proceso de entrenamiento ni las capacidades reales.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas es desconocido y probablemente limitado.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto inexistente en la imagen, especialmente en documentos con baja calidad o tipografías complejas.
- Sesgos: no documentados; al derivar de Qwen3.5, puede heredar sesgos del modelo base y del dataset de ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de los datos de entrenamiento (no documentados).
- Madurez: repositorio con 0 descargas y 0 likes, creado recientemente, sin evidencia de validación por la comunidad.
- Contexto y límites multimodales: se desconoce la resolución máxima de imagen soportada y la longitud de contexto, factores críticos para OCR de documentos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-v3-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible enlace directo en la información proporcionada
