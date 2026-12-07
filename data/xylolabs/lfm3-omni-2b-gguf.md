# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es una cuantización en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por Xylolabs. El modelo base, desarrollado por Liquid AI, es un transformer de aproximadamente 1.730 millones de parámetros (1,73 B) que acepta entradas de texto, imagen, vídeo y audio, y produce salidas de texto. Esta release concreta empaqueta los pesos en múltiples niveles de cuantización (desde MIX-Q2_K de 0,75 GB hasta Q8_0 de 1,85 GB) junto con un proyector multimodal separado en BF16, pensado para ejecutarse con llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo omni-modal de casi 2 B de parámetros en hardware de consumo, con una ventana de contexto de 32K según la model card, y con soporte para entrada de imagen, audio y vídeo (este último requiere una build más reciente de llama.cpp). Xylolabs emplea un esquema de cuantización "MIX" que combina tipos de cuantización por capa, apoyado en una matriz de importancia (imatrix) incluida en el repositorio.

La información disponible procede principalmente de la model card del quantizador y de los metadatos de Hugging Face; los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están incluidos en la información proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base omni-modal de Liquid AI; acepta texto, imagen, vídeo y audio) |
| Parametros totales | 1.728.801.600 (aprox. 1,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (con mmproj BF16 separado e imatrix.gguf) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de atención, capas, mecanismos multimodales concretos) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es que el modelo base es omni-modal: acepta texto, imagen, vídeo y audio como entrada y genera texto como salida. La release GGUF incluye un proyector multimodal (`mmproj-LFM3-Omni-2B-BF16.gguf`, 0,95 GB) que es necesario cargar junto con los pesos principales para las entradas de imagen, audio y vídeo.

La innovación técnica destacable de esta release es el esquema de cuantización "MIX" de Xylolabs, que asigna tipos de cuantización distintos por capa en lugar de aplicar un único tipo uniforme, y que se apoya en una matriz de importancia (`imatrix.gguf`, 3,66 MB) para preservar las capas más sensibles. La model card reporta métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, lo que permite evaluar la pérdida de precisión de cada variante.

## Capacidades

- Generación de texto a partir de entrada de texto.
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y otras tareas imagen-texto mediante el proyector multimodal.
- Comprensión de audio: la model card incluye un ejemplo de transcripción de audio con `llama-mtmd-cli`.
- Comprensión de vídeo: soportada, aunque requiere llama.cpp b11960 o superior.
- Conversación multi-turno (etiqueta "conversational" en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: cargando el GGUF Q8_0 junto con el mmproj BF16, se pueden procesar imágenes y generar descripciones o respuestas sobre su contenido sin depender de servicios en la nube, gracias a que el conjunto completo cabe en menos de 3 GB de VRAM.
- Transcripción y comprensión de audio: el ejemplo de la model card con `llama-mtmd-cli --audio` permite transcribir archivos WAV; útil para prototipos de subtitulado o análisis de notas de voz en entornos con GPU de consumo.
- Análisis de vídeo de bajo coste: con llama.cpp b11960 o superior se puede alimentar el modelo con vídeo para tareas de resumen o descripción de escenas, adecuado para pruebas de concepto en estaciones de trabajo con RTX 4090 o superiores.
- Asistentes conversacionales multimodales en el borde: al ser un modelo de 1,73 B con contexto de 32K y cuantizaciones desde 0,75 GB, puede desplegarse en portátiles con GPU modesta o en dispositivos con memoria unificada (Mac Studio, DGX Spark) para asistentes que reciben texto, imagen o audio.
- Procesamiento por lotes de documentos escaneados con OCR asistido: combinando entrada de imagen y generación de texto, se puede extraer información de facturas o formularios en pipelines locales con llama.cpp, sin coste por token.
- Evaluación de cuantizaciones para producción: las tablas de KL y top-1 de la model card permiten elegir el nivel de cuantización (por ejemplo, MIX-Q4_K_M con 1,07 GB y 92,7 % de acuerdo top-1 en chat) según el equilibrio entre calidad y memoria exigido por el despliegue.
- Prototipado de aplicaciones omni-modales sin GPU dedicada: las variantes MIX-Q2_K (0,75 GB) y MIX-Q3_K_M (0,87 GB) permiten ejecutar el modelo en CPU o en GPUs integradas para validar flujos antes de escalar a hardware mayor.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Sí incluye métricas de fidelidad de la cuantización frente a los pesos BF16, medidas como divergencia KL y acuerdo top-1 sobre WikiText-2, conjunto de chat y texto reservado (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574 % | 0,266619 | 79,157 % | 0,348904 | 72,824 % |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779 % | 0,091064 | 86,951 % | 0,130535 | 82,961 % |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794 % | 0,051856 | 90,324 % | 0,066053 | 87,294 % |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490 % | 0,043615 | 91,225 % | 0,060388 | 88,029 % |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750 % | 0,031278 | 92,667 % | 0,041281 | 90,333 % |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902 % | 0,013519 | 95,235 % | 0,015880 | 93,951 % |
| Q6_K | 1,428 GB | 0,008062 | 95,863 % | 0,005255 | 96,971 % | 0,007575 | 95,941 % |
| Q8_0 | 1,846 GB | 0,002278 | 97,799 % | 0,001543 | 98,431 % | 0,002056 | 97,833 % |

La model card remite a `BENCHMARKS.md` para comparaciones completas con otras cuantizaciones rivales, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el conjunto recomendado en la model card (`Q8_0` de 1,846 GB más `mmproj` BF16 de 0,950 GB) suma unos 2,8 GB de pesos; con contexto de 32K hay que añadir la memoria de la caché KV, que depende de la implementación de llama.cpp.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 y 512 GB unificada), B300 (288 GB).
- Cabe en GPU de consumo: sí; el modelo completo en Q8_0 más el proyector ocupa menos de 3 GB, por lo que es viable en GPUs de 8 GB o menos. Las variantes MIX-Q2_K (0,75 GB) y MIX-Q3_K_M (0,87 GB) permiten incluso despliegue en CPU.
- Opciones de despliegue: llama.cpp (b11941 o superior para texto, imagen y audio; b11960 o superior para vídeo), mediante `llama-cli` y `llama-mtmd-cli`. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints, pero no se detalla la integración con vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la información proporcionada. La model card menciona comparaciones con cuantizaciones "rivales" en `BENCHMARKS.md`, pero su contenido no está incluido. Como referencia estructural, el modelo base LiquidAI/LFM3-Omni-2B es la alternativa principal a esta release (pesos originales en safetensors, presumiblemente BF16), pero no se dispone de sus especificaciones completas ni de su rendimiento comparado.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-GGUF | 1,73 B | 32K | LFM Open License v1.0 | GGUF | Hugging Face |
| LiquidAI/LFM3-Omni-2B | 1,73 B | no disponible | LFM Open License v1.0 | safetensors (presumible) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 es una licencia "other" con condiciones específicas; es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que puede incluir restricciones de atribución o de uso.
- El modelo base tiene 1,73 B de parámetros, por lo que su capacidad de razonamiento complejo, matemáticas avanzadas y código es previsiblemente limitada frente a modelos de mayor tamaño; no se han publicado benchmarks que lo confirmen en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- La cuantización introduce pérdida de calidad: en MIX-Q2_K el acuerdo top-1 en chat cae al 79,157 % y en WikiText-2 al 71,574 %; para producción conviene usar Q5_K_M o superior.
- El soporte de vídeo requiere llama.cpp b11960 o superior; versiones anteriores solo cubren texto, imagen y audio.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- El proyector multimodal es imprescindible para entradas de imagen, audio y vídeo; sin él, el modelo solo procesa texto.
- El repositorio tiene 0 likes y 3.152 descargas en el momento de la consulta, lo que indica una adopción aún limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de llama.cpp (build b11941): https://github.com/ggml-org/llama.cpp/tree/b11941
- Release de llama.cpp b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- Release de llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv citada en los tags: arxiv:2612.00514 (no verificada en la información proporcionada)
