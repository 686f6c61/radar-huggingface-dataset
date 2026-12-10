# tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise075

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise075` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo. Se trata de un modelo de visión-lenguaje (VLM) especializado en extracción de documentos estructurados en vietnamita, concretamente en dos tareas: generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction). El modelo se distribuye como un merge en bfloat16 de 16 bits.

Con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones), es un modelo compacto orientado a tareas de OCR y extracción de información de documentos. Su relevancia radica en la especialización: en lugar de un modelo generalista, se ha entrenado específicamente para convertir imágenes de documentos en estructuras JSON, un caso de uso muy demandado en automatización de procesos documentales. El nombre del modelo sugiere un entrenamiento con 3770 ejemplos y una estrategia de fusión de pesos tipo WiSE con alpha=0.75.

El modelo soporta los idiomas vietnamita e inglés, y está pensado para ser desplegado con la librería transformers. Al ser un fine-tuning de un modelo base de 2B, ofrece un equilibrio entre capacidad y requisitos de hardware, pudiendo ejecutarse en GPUs de consumo con las cuantizaciones adecuadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos distribuidos en bfloat16 (merged-16bit); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen/Qwen3.5-2B, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. El fine-tuning se realizó sobre la revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base, y el resultado se exportó como un merge en bfloat16. El nombre del modelo indica una estrategia de fusión de pesos WiSE (Weight Interpolation for Specialized Experts) con alpha=0.75, lo que sugiere una interpolación entre los pesos del modelo base y los del modelo ajustado para preservar capacidades generales mientras se especializa en la tarea objetivo.

El entrenamiento se centró en dos tareas de extracción documental: generación de JSON guiado por esquema e inducción de esquema. El identificador "html3770" sugiere un conjunto de datos de aproximadamente 3770 ejemplos en formato HTML, y "native 16.78MP" apunta a un procesamiento de imágenes de hasta 16,78 megapíxeles. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de documentos estructurados: conversión de imágenes de documentos en JSON guiado por un esquema predefinido.
- Inducción de esquema: capacidad de inferir la estructura de un documento sin un esquema previo.
- OCR y comprensión de documentos en vietnamita e inglés.
- Generación de texto conversacional (heredada del modelo base).
- Procesamiento de imágenes de alta resolución (hasta 16,78 MP según la configuración de entrenamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a vietnamita e inglés.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos: el modelo puede procesar imágenes de facturas en vietnamita y extraer campos estructurados (importes, fechas, proveedores) en formato JSON, facilitando la integración con sistemas de contabilidad.
- Extracción de datos de formularios: ideal para convertir formularios escaneados en registros estructurados, usando el esquema JSON como guía para garantizar consistencia en los campos extraídos.
- Procesamiento de documentos legales: permite extraer cláusulas, partes y fechas de contratos en vietnamita, generando una representación JSON que puede alimentar sistemas de gestión documental.
- Inducción de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento, útil en flujos de exploración de datos no estructurados.
- Automatización de KYC (Know Your Customer): extracción de datos de documentos de identidad vietnamitas para verificación de identidad en procesos de onboarding.
- Enriquecimiento de bases de datos: conversión masiva de archivos PDF escaneados en registros JSON para su ingesta en bases de datos relacionales o motores de búsqueda.
- Preprocesamiento para RAG: transformar documentos escaneados en texto estructurado para su uso en sistemas de recuperación aumentada por generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 6-8 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,2 GB para pesos, con un total estimado de 4-5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1,1 GB para pesos, con un total estimado de 2-3 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100, H100 para despliegue en bfloat16; GPUs con 8 GB o más para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores, especialmente con cuantización.
- Opciones de despliegue: transformers (librería nativa), vLLM (si soporta la arquitectura Qwen3.5), llama.cpp/Ollama (si se generan cuantizaciones GGUF, no disponibles en el repo), TGI (si se adapta la arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Especialización |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise075 | 2,2B | no disponible | no disponible | vi, en | OCR y extracción documental |
| Qwen/Qwen3.5-2B (base) | 2,2B | no disponible | no disponible | multilingüe | VLM generalista |
| Qwen2-VL-2B | 2,2B | 32k (típico) | Apache 2.0 | multilingüe | VLM generalista |
| Donut (OCR-free) | ~200M | limitado | MIT | multilingüe | OCR documental |

La comparativa se limita a alternativas de tamaño similar o tarea similar. El modelo destaca por su especialización en vietnamita y extracción JSON, mientras que el modelo base Qwen3.5-2B ofrece capacidades generalistas. Qwen2-VL-2B es una alternativa generalista con licencia Apache 2.0, y Donut es una alternativa más ligera pero menos flexible para esquemas complejos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tuning sobre datos de documentos vietnamitas, puede presentar sesgos hacia formatos y estilos presentes en el conjunto de entrenamiento.
- Riesgo de alucinación: presente, como en todos los modelos generativos; en tareas de extracción puede inventar campos o valores si la imagen es de baja calidad o el esquema es ambiguo.
- Limitaciones de contexto o idioma: solo soporta vietnamita e inglés; la longitud de contexto no está documentada, lo que limita la planificación para documentos extensos.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que se desconoce si permite uso comercial; es necesario contactar con el autor o revisar el repositorio.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no se han publicado benchmarks ni evaluaciones independientes; el repositorio tiene un tamaño de 4,4 GB y solo se distribuye en bfloat16, sin cuantizaciones oficiales; la fecha de creación (2026-12-09) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise075
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de Qwen: https://qwen.readthedocs.io/
