# yumada/LightOnOCR-2-ft-peraturan

## Resumen

LightOnOCR-2-ft-peraturan es un ajuste fino (fine-tuning) del modelo base lightonai/LightOnOCR-2-1B-base, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y conversión de imágenes de documentos a texto estructurado. Lo publica el usuario yumada en Hugging Face bajo licencia Apache 2.0, y está pensado para la tarea image-text-to-text dentro del ecosistema transformers.

El modelo conserva la arquitectura del base (familia lighton_ocr, aproximadamente 1.005 millones de parámetros, es decir, en torno a 1B) y se ha reentrenado con un conjunto de datos no especificado en la model card, empleando 4 épocas, learning rate 5e-05, optimizador AdamW fused y scheduler coseno. El resultado declarado es una pérdida de validación de 0.1090, lo que sugiere un ajuste razonablemente estable sobre la distribución de evaluación del autor.

Su relevancia es acotada: se trata de un experimento de fine-tuning de un OCR multimodal de ~1B, útil como referencia para quien quiera adaptar LightOnOCR-2 a un dominio concreto (por el nombre, posiblemente documentos legales o normativos en indonesio/malayo, "peraturan"). No hay información publicada sobre el dataset, los idiomas ni evaluaciones de calidad, por lo que debe tratarse con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia lighton_ocr), basada en lightonai/LightOnOCR-2-1B-base |
| Parametros totales | 1.005.647.872 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2.0 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base LightOnOCR-2-1B-base, que pertenece a la familia de modelos OCR multimodales de LightOn: un encoder visual acoplado a un decoder de lenguaje que genera texto a partir de imágenes de documentos. La model card no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de encoder visual), por lo que esos datos deben consultarse en la ficha del modelo base.

El entrenamiento se realizó con el Trainer de transformers (versión 5.24.1, PyTorch 2.15.0+cu132, Datasets 5.2.0, Tokenizers 0.23.3). Hiperparámetros: learning rate 5e-05, batch de entrenamiento 4 con acumulación de gradiente 4 (batch efectivo 16), batch de evaluación 8, semilla 42, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-08), scheduler coseno con 17 pasos de warmup y 4 épocas (168 pasos totales). La pérdida de entrenamiento bajó de 0.1541 a 0.0883, y la de validación de 0.1450 a 0.1090, con convergencia aparente a partir de la época 3. No se indica composición del dataset, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, generando texto a partir de la imagen.
- Conversión image-text-to-text dentro del pipeline de transformers (image-text-to-text).
- Conversación multimodal básica (tag conversational), heredada del modelo base.
- Especialización probable en documentos del dominio del dataset de ajuste (por el nombre, normativa o regulación), aunque no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): visión sí (OCR); el resto no disponible.

## Casos de uso

- Digitalización de documentos normativos: el modelo puede transcribir imágenes de páginas escaneadas de reglamentos o legislación a texto plano, aprovechando el ajuste sobre un corpus de ese dominio.
- Extracción de texto en pipelines de gestión documental: integrado en un flujo que recibe PDFs renderizados como imagen y devuelve texto para indexación en un buscador interno.
- Preprocesado para RAG sobre archivos escaneados: convertir páginas de imagen a texto antes de trocear y generar embeddings, usando el modelo como paso OCR previo.
- Automatización de archivo administrativo: procesar lotes de documentos escaneados y obtener representaciones textuales para su clasificación posterior.
- Prototipado de asistentes de consulta documental: combinar el OCR con un LLM de texto para responder preguntas sobre el contenido extraído de imágenes.
- Evaluación comparativa de fine-tunings OCR: servir como referencia para medir el efecto del ajuste frente al base LightOnOCR-2-1B-base en un dominio concreto.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~1B, puede ejecutarse en una sola GPU consumer para pruebas de OCR a pequeña escala.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). El único dato numérico publicado es la pérdida de validación del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 4) | 0.1090 |
| Training loss (epoca 4) | 0.0883 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, métricas OCR como CER/WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 2 GB solo para pesos (1.005B parámetros), más overhead de activaciones y del encoder visual; en la práctica, entre 3 y 6 GB según resolución de imagen y longitud de salida.
- VRAM estimada en cuantización 8 bits: aproximadamente 1-1,5 GB de pesos; en 4 bits, en torno a 0,6-0,8 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 cómodo (RTX 3060/4060, RTX 4090, A100, H100). Cabe en GPU consumer de gama media.
- Opciones de despliegue: transformers (librería nativa), y potencialmente vLLM o TGI si soportan la arquitectura lighton_ocr; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LightOnOCR-2-ft-peraturan | ~1B | no disponible | Apache 2.0 | Fine-tuning de dominio, sin benchmarks publicados |
| lightonai/LightOnOCR-2-1B-base | ~1B | no disponible | no disponible | Modelo base; referencia directa del ajuste |
| Otros OCR multimodales (p. ej. familias tipo Donut, TrOCR) | variable | no disponible | variable | Alternativas de la misma categoría; comparación cuantitativa no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset" y "More information needed" en casi todas las secciones, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede inventar texto no presente en la imagen, especialmente en documentos con baja calidad o dominios alejados del ajuste.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluación.
- Contexto y límites de imagen no documentados.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del base conviene verificar las condiciones del modelo original lightonai/LightOnOCR-2-1B-base.
- Sin benchmarks ni métricas OCR (CER/WER): no apto para producción sin evaluación propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por la comunidad.
- Repo de 2.0 GB y pesos en safetensors: requiere transformers 5.x para cargar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/yumada/LightOnOCR-2-ft-peraturan
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B-base
