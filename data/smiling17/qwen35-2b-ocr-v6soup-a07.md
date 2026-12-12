# Smiling17/qwen35-2b-ocr-v6soup-a07

## Resumen

El modelo `Smiling17/qwen35-2b-ocr-v6soup-a07` es un ajuste fino (finetune) de la familia Qwen 3.5, con 2.274.069.824 parámetros y orientado a tareas de reconocimiento óptico de caracteres (OCR) y comprensión de imágenes con texto. Lo publica el usuario Smiling17 en Hugging Face bajo licencia Apache 2.0 y deriva directamente del checkpoint `Smiling17/qwen35-2b-ocr-wise-soup-a08`, que a su vez parece formar parte de una cadena de ajustes sucesivos sobre una base Qwen 3.5 de 2B.

La relevancia del modelo es acotada: se trata de un experimento de ajuste fino de nicho, con cero descargas y cero "likes" en el momento de la consulta, y una model card mínima que no documenta datos de entrenamiento, benchmarks ni detalles de arquitectura más allá de la etiqueta `qwen3_5`. Su pipeline declarado es `image-text-to-text`, lo que indica que acepta imágenes y texto como entrada y genera texto como salida, coherente con su orientación a OCR.

Dado el escaso soporte documental, esta ficha se limita a lo verificable en los metadatos y en la model card, e indica explícitamente "no disponible" en todo aquello que el autor no ha publicado. No debe interpretarse como una recomendación de uso en producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), pipeline `image-text-to-text`; detalles internos no disponibles |
| Parametros totales | 2.274.069.824 (2,27 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo con safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,6 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de la etiqueta `qwen3_5` y del pipeline `image-text-to-text`. Se trata, por tanto, de un modelo multimodal de la familia Qwen 3.5, con 2,27 mil millones de parámetros, presumiblemente basado en un transformer con torre de visión para entrada de imágenes. No se documenta el número de capas, la dimensión oculta, el mecanismo de atención ni el codificador visual.

Respecto al entrenamiento, el autor solo indica que el ajuste se realizó "2x faster" con Unsloth y la librería TRL de Hugging Face, y que parte del checkpoint `Smiling17/qwen35-2b-ocr-wise-soup-a08`. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni la técnica de ajuste (LoRA, QLoRA, full fine-tuning). El nombre "v6soup" sugiere un proceso de mezcla de modelos ("model soup") en la cadena de ajustes, pero es una inferencia a partir del nombre, no un dato confirmado.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), orientada a OCR y extracción de texto de documentos.
- Comprensión de imágenes con contenido textual: lectura de documentos escaneados, capturas, formularios o tablas.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con `text-generation-inference` y con `endpoints_compatible`, lo que facilita su despliegue en infraestructura de inferencia estándar.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, audio, visión avanzada): visión sí (por el pipeline); resto no disponible.

## Casos de uso

- Digitalización de documentos escaneados: el modelo recibe la imagen de una página y devuelve el texto transcrito, adecuado para pipelines de archivo y gestión documental gracias a su naturaleza image-text-to-text.
- Extracción de datos de facturas y formularios: al combinar visión y generación de texto, puede devolver campos estructurados a partir de una imagen, integrándose en flujos de contabilidad o ERP.
- Procesamiento de capturas de pantalla en soporte técnico: transcripción del contenido visible para alimentar sistemas de ticketing o bases de conocimiento.
- Indexación de PDFs con OCR previo: uso del modelo para generar texto buscable a partir de imágenes de páginas, que después se indexa en un motor de búsqueda o RAG.
- Moderación y revisión de contenido visual con texto: detección y transcripción de texto incrustado en imágenes para filtros automáticos.
- Prototipado e investigación en OCR multimodal: al ser un modelo pequeño (2,27 B) y con licencia Apache 2.0, sirve como base para experimentos de ajuste fino adicionales o para comparar enfoques de OCR neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16) el modelo de 2,27 B ocupa aproximadamente 4,5 GB solo en pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits rondaría 2,5-3 GB y en 4 bits, 1,5-2 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100/H100 no son necesarias por el tamaño del modelo, pero pueden usarse para mayor throughput en lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes; en 4 bits podría caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta del repo) y endpoints compatibles; no se publican variantes GGUF, por lo que llama.cpp/Ollama no están soportados de serie sin conversión propia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-v6soup-a07 | 2,27 B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Finetune de nicho, sin benchmarks |
| Qwen2.5-VL-3B (referencia de la familia) | ~3 B | 32k (según versión) | Apache 2.0 (versiones pequeñas) | Amplia | Modelo multimodal oficial con documentación y benchmarks |
| SmolVLM-2B (Hugging Face) | ~2 B | 8k-16k (según variante) | Apache 2.0 | Amplia | Alternativa pequeña para image-text-to-text |
| Florence-2-base | ~0,23 B | No disponible | MIT | Amplia | Especializado en visión/OCR, muy ligero |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus respectivas documentaciones públicas y pueden variar según la versión exacta; el modelo de Smiling17 no publica métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card mínima: no hay información sobre dataset, metodología de ajuste, evaluación ni sesgos, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación: al ser un modelo generativo aplicado a OCR, puede inventar texto ausente en la imagen, especialmente con documentos de baja calidad o ruido visual.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar su uso con documentos largos o conversaciones extensas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base original de Qwen 3.5.
- Madurez: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.
- Cadena de dependencias: al derivar de otro finetune del mismo autor, los posibles defectos del checkpoint base se heredan sin documentación.
- Formato: solo safetensors; no hay GGUF ni cuantizaciones publicadas, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-v6soup-a07
- Modelo base: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-soup-a08
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
- TRL de Hugging Face (citada en la model card): https://github.com/huggingface/trl
