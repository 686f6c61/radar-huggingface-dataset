# PorsukR/P220-ThaiOCR-9B-FP8

## Resumen

P220-ThaiOCR-9B-FP8 es la versión cuantizada en FP8 dinámico de P220-ThaiOCR-9B, un modelo de visión-lenguaje de 9.410 millones de parámetros especializado en el reconocimiento y la comprensión de documentos tailandeses. Lo desarrolla Porsuk Rungarunsrisuk (usuario PorsukR en Hugging Face) y deriva del modelo base Qwen/Qwen3.5-9B, sobre el que se aplicó un ajuste fino con LoRA que después se fusionó con los pesos originales. La arquitectura es, por tanto, la de Qwen3.5, un transformer multimodal de tipo image-text-to-text empaquetado con la librería transformers.

El modelo resuelve un problema muy concreto: la digitalización fiable de documentos en tailandés, un idioma con escritura sin espacios entre palabras, abundantes diacríticos y una tradición tipográfica que complica el OCR convencional. P220 procesa texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos, y devuelve texto plano, tablas en Markdown o HTML, o respuestas a preguntas sobre el contenido del documento sin necesidad de reglas o plantillas por tipo de documento.

La relevancia actual del modelo está en sus resultados: según la model card, supera a todos los modelos abiertos probados en ThaiOCRBench, incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B, y también a GPT-6 Luna, además de situarse por encima de GPT-6.1 Sol en la media de las cinco tareas de transcripción. La versión FP8 está pensada para servir el modelo en vLLM sobre GPUs NVIDIA Ada y Hopper, con un tamaño de repositorio de 12,4 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B, ajuste fino con LoRA fusionado) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | FP8 dinamico (esta version); el proyecto ofrece ademas BF16, W4A16, NVFP4 y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (FP8); existen variantes GGUF |
| Tamano del repositorio | 12,4 GB |
| Modo thinking | Desactivado por defecto en la plantilla de chat |
| Fecha de creacion | 31 de octubre de 2026 (actualizado el 24 de noviembre de 2026, v1.1) |

## Arquitectura y entrenamiento

P220-ThaiOCR-9B parte de Qwen/Qwen3.5-9B, un modelo de visión-lenguaje de 9B parámetros con licencia Apache 2.0. Sobre ese modelo base se realizó un ajuste fino con LoRA que posteriormente se fusionó en los pesos, de modo que la inferencia no requiere adaptadores adicionales. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que la versión v1.1 se reentrenó con un conjunto de datos mejorado y una receta de entrenamiento actualizada. Tampoco se documenta si hubo RLHF o DPO.

La innovación principal no está en la arquitectura, sino en el proceso de cuantización: cada archivo cuantizado se generó desde los pesos BF16 con el objetivo explícito de preservar la calidad en OCR tailandés. Los archivos GGUF de 4, 3 y 2 bits usan una imatrix construida a partir de texto OCR tailandés, y W4A16 y NVFP4 se calibraron sobre el mismo texto, mientras que FP8 y GGUF Q8_0 no requieren calibración. Según la model card, todos los archivos publicados se probaron sobre los conjuntos de validación completos. El modelo se entrenó y evaluó sin modo thinking, y la plantilla de chat incluida lo desactiva por defecto.

## Capacidades

- Reconocimiento de texto impreso en tailandés, con una tasa de error de caracteres (CER) del 0,72 % en el conjunto ocr_th tras la versión v1.1.
- Reconocimiento de texto manuscrito, con un CER del 16,8 % en el conjunto iapp en v1.1 (frente al 24,4 % de la versión anterior).
- Transcripción de páginas completas a texto plano, Markdown o tablas HTML.
- Comprensión de documentos: extracción de información clave, clasificación de documentos, interpretación de gráficos, diagramas e infografías.
- Procesamiento de formularios, recibos, PDF gubernamentales y escaneos sin reglas por plantilla.
- Respuesta a preguntas sobre el contenido de una imagen de documento (pipeline image-text-to-text conversacional).
- Soporte bilingüe tailandés-inglés.
- Compatible con la API de OpenAI a través de vLLM (`/v1/chat/completions`), lo que facilita su integración en pipelines existentes.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes multi-paso, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Digitalización masiva de archivos gubernamentales tailandeses: el modelo está evaluado específicamente sobre tres conjuntos de documentos del gobierno de Tailandia, donde supera a GPT-6.1 Sol según la model card, lo que lo hace adecuado para proyectos de archivística y administración pública que necesitan convertir PDF escaneados en texto estructurado.
- Extracción de datos de recibos y facturas: con salida en JSON o Markdown, se puede usar para poblar sistemas de contabilidad y ERP a partir de fotografías o escaneos de recibos tailandeses, incluyendo tablas de importes e ítems.
- Procesamiento de formularios manuscritos: la mejora en CER de manuscrito (16,8 % en v1.1) permite usarlo en la digitalización de formularios rellenados a mano, como solicitudes, encuestas o registros médicos.
- Atención al cliente sobre documentos: al ser un modelo conversacional image-text-to-text, puede responder preguntas de un usuario sobre el contenido de una imagen (por ejemplo, "¿cuál es la fecha de vencimiento de este contrato?") en tailandés o inglés.
- Digitalización de libros y prensa histórica: la combinación de OCR impreso de alta precisión y contexto de hasta 32.768 tokens en el ejemplo de despliegue permite procesar páginas densas con titulares, columnas y tablas en una sola pasada.
- Automatización de back-office bancario y de seguros: clasificación y extracción de información de documentos de identidad, pólizas y extractos, con despliegue en vLLM sobre GPUs Ada o Hopper y cuantización FP8 para reducir el coste por página.
- Integración en pipelines RAG documentales: la salida en Markdown o HTML facilita la indexación posterior de documentos tailandeses en sistemas de búsqueda semántica, manteniendo la estructura de tablas y encabezados.

## Benchmarks y rendimiento

Los datos disponibles en la model card son parciales: se mencionan resultados agregados de ThaiOCRBench y CER por conjunto, pero la tabla completa de las 13 tareas no está incluida en la información proporcionada.

| Benchmark / metrica | P220-ThaiOCR-9B v1.1 | P220-ThaiOCR-9B v1.0 | Referencia citada |
|---|---|---|---|
| ThaiOCRBench, media de 13 tareas | 0,696 | 0,674 | No disponible en detalle |
| ThaiOCRBench, manuscrito | 0,546 | 0,475 | No disponible en detalle |
| ThaiOCRBench, media de transcripcion (5 tareas) | 0,662 | No disponible | GPT-6.1 Sol: 0,652 |
| CER manuscrito (iapp) | 16,8 % | 24,4 % | No disponible en detalle |
| CER texto impreso (ocr_th) | 0,72 % | 1,35 % | No disponible en detalle |

Según la model card, P220 supera a GPT-6.1 Sol en la media de transcripción de ThaiOCRBench, en manuscrito, reconocimiento de texto, parsing de tablas, parsing de gráficos e infografías, y en los conjuntos openthaigpt crops y los tres conjuntos de documentos del gobierno tailandés. También afirma que supera a todos los modelos abiertos probados, incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B, y a GPT-6 Luna. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que además quedan fuera del propósito del modelo.

## Requisitos de hardware

- VRAM estimada para FP8: los pesos ocupan aproximadamente 9,4 GB en FP8 (12,4 GB de repositorio incluyen otros artefactos), por lo que se necesita margen adicional para la caché KV y las imágenes; con contexto de 32.768 tokens conviene reservar al menos 24 GB en total.
- GPUs recomendadas para esta versión: NVIDIA Ada (L4, L40S, RTX 4090) y Hopper (H100, H200). Para Blackwell existe la variante NVFP4; para Ampere, la W4A16; para CPU, Mac u Ollama, la GGUF.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con FP8 y contexto moderado; para GPUs con menos memoria, la variante GGUF Q4_K_M o Q3_K_M es la opción indicada por el autor.
- Despliegue: vLLM (probado con vLLM 0.29.0 y transformers 5.17.0), con el comando `vllm serve PorsukR/P220-ThaiOCR-9B-FP8 --max-model-len 32768`; también hay archivos GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ThaiOCRBench (media 13 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P220-ThaiOCR-9B-FP8 | 9,41 B | No disponible (ejemplo con 32.768) | 0,696 (v1.1) | Apache 2.0 | Hugging Face, varias cuantizaciones |
| Qwen3.6-35B-A3B | 35 B (MoE) | No disponible | Inferior a P220 segun la model card | No disponible en la informacion | No disponible en la informacion |
| OpenThai 2.0 27B | 27 B | No disponible | Inferior a P220 segun la model card | No disponible en la informacion | No disponible en la informacion |
| GPT-6.1 Sol (cerrado) | No disponible | No disponible | 0,652 en media de transcripcion (5 tareas) | Propietaria | API |
| GPT-6 Luna (cerrado) | No disponible | No disponible | Inferior a P220 segun la model card | Propietaria | API |

La comparación se basa exclusivamente en las afirmaciones de la model card; no se dispone de los resultados numéricos completos de los modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tailandés e inglés; su rendimiento en otros idiomas no está documentado y previsiblemente será muy inferior.
- El modo thinking está desactivado por defecto y el modelo se entrenó sin él; activarlo no aporta mejoras y puede degradar la salida.
- La model card advierte de que existe una rara repetición descontrolada en la generación, por lo que recomienda fijar `max_tokens` (4096 en el ejemplo) y elevarlo solo en páginas muy densas.
- Riesgo de alucinación inherente a los modelos generativos: en tareas de transcripción, el prompt recomendado insiste en no resumir, no omitir y no añadir explicaciones, lo que sugiere que sin instrucciones estrictas el modelo puede parafrasear.
- Los benchmarks de la model card fueron ejecutados por el propio autor; no se dispone de una evaluación independiente en la información proporcionada.
- El modelo base Qwen3.5-9B y el ajuste fino pueden arrastrar sesgos presentes en los datos de entrenamiento, no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-9B.
- El repositorio tiene solo 46 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación por parte de la comunidad.
- La fecha de creación (octubre de 2026) y las referencias a GPT-6.1 Sol y GPT-6 Luna sitúan el modelo en un contexto temporal que conviene contrastar antes de usarlo como referencia en producción.

## Enlaces

- Modelo en Hugging Face (FP8): https://huggingface.co/PorsukR/P220-ThaiOCR-9B-FP8
- Modelo base BF16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B
- Variante W4A16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset ThaiOCRBench: https://huggingface.co/datasets/typhoon-ai/ (referencia incompleta en la información proporcionada)
- CHANGELOG del proyecto: no disponible como enlace directo en la información proporcionada
