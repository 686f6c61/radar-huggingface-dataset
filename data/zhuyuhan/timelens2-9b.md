# ZhuYuhan/TimeLens2-9B

## Resumen

TimeLens2-9B es un modelo de grounding temporal de vídeo desarrollado por ZhuYuhan (colaboración con el grupo MCG-NJU, según el repositorio de código asociado) y presentado en el artículo TimeLens2, aceptado en ICLR 2027. Se construye como un fine-tuning de Qwen/Qwen3.5-9B y resuelve una tarea concreta: dado un vídeo y una consulta en lenguaje natural, predecir los intervalos temporales relevantes expresados en segundos.

El modelo emplea la arquitectura multimodal de Qwen3.5-9B (image-text-to-text, adaptada aquí a vídeo-texto) con 9.409.813.744 parámetros totales y pesos en safetensors, distribuidos en un repositorio de 18,8 GB. Su relevancia actual radica en que aborda el grounding temporal de vídeo con un modelo de tamaño medio (9B), lo que permite despliegues más asequibles que alternativas de decenas de miles de millones de parámetros, y publica resultados en siete benchmarks estándar de la tarea con un mIoU medio de 50,28 %.

La licencia Apache 2.0 y la compatibilidad con la librería transformers y con endpoints facilitan su integración en pipelines de vídeo existentes, aunque el modelo está especializado exclusivamente en localización temporal y no en descripción general de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, variante image-text-to-text adaptada a vídeo-texto) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TimeLens2-9B parte de Qwen/Qwen3.5-9B mediante fine-tuning (relación `base_model_relation: finetune`), por lo que hereda la arquitectura transformer multimodal del modelo base, orientada a la entrada conjunta de texto e imagen y extendida aquí al procesamiento de vídeo. El pipeline declarado es `video-text-to-text` y la tarea objetivo es el grounding temporal: la salida son intervalos de tiempo en segundos asociados a una consulta textual.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del fine-tuning. El artículo asociado (arXiv:2607.17423) y el repositorio de código MCG-NJU/TimeLens2 son las referencias para obtener esa información.

## Capacidades

- Grounding temporal de vídeo: localización de intervalos de tiempo relevantes en segundos a partir de una consulta textual.
- Comprensión vídeo-texto: procesamiento conjunto de fotogramas de vídeo y texto de consulta.
- Evaluación en múltiples dominios de vídeo: los benchmarks reportados cubren vídeo general (Charades-STA, ActivityNet Captions), momentos destacados (QVHighlights), consultas de vídeo en vivo (VUE-TR, VUE-TR-v2), búsqueda de momentos (MomentSeeker) y egocéntrico (Ego4D-NLQ-v2).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modo de razonamiento, visión general ni audio; el foco es exclusivamente el grounding temporal.

## Casos de uso

- Búsqueda de momentos en vídeo bajo demanda: dado un vídeo largo y una consulta como "el momento en que el presentador muestra el gráfico de ventas", el modelo devuelve el intervalo temporal en segundos, permitiendo construir un buscador semántico sobre archivos de vídeo sin transcripción previa.
- Generación automática de clips para redes sociales: a partir de una consulta de interés, se extraen los segmentos relevantes de un vídeo largo y se recortan para publicación, usando el mIoU reportado (hasta 70,28 % en QVHighlights) como referencia de precisión en la selección de momentos destacados.
- Indexación y anotación de archivos audiovisuales: en pipelines de digitalización de archivos, el modelo localiza eventos descritos en lenguaje natural y genera metadatos temporales que alimentan un índice de búsqueda.
- Vídeo egocéntrico para análisis de actividad: en grabaciones de cámara en primera persona (dominio Ego4D), el modelo localiza el intervalo en que ocurre una acción descrita, útil en análisis de procesos industriales o de investigación conductual.
- Recortes para entrenamiento de otros modelos: generar segmentos etiquetados temporalmente a partir de consultas para construir datasets de vídeo anotados de forma semi-automática.
- Control de contenidos y moderación: localizar en un vídeo el intervalo en que aparece un contenido descrito por una consulta, para revisión humana posterior o recorte automático.
- Integración en asistentes de vídeo: un asistente recibe una pregunta sobre un vídeo del usuario y usa el modelo para devolver el fragmento exacto que responde a la pregunta, con marcas de tiempo.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU en %):

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 60,56 |
| ActivityNet Captions | 61,97 |
| QVHighlights | 70,28 |
| VUE-TR | 54,04 |
| VUE-TR-v2 | 52,19 |
| MomentSeeker | 30,23 |
| Ego4D-NLQ-v2 | 22,69 |
| Media (no ponderada) | 50,28 |

Notas de la model card: los dos benchmarks VUE usan los subconjuntos de vídeo disponible, y la media es la media no ponderada de los siete benchmarks. No se proporcionan comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,41 mil millones de parámetros, en precisión completa (BF16/FP16) se requieren aproximadamente 18,8 GB solo para pesos, más memoria para el procesamiento de fotogramas de vídeo y la caché KV; en cuantización de 8 bits, alrededor de 9-10 GB, y en 4 bits, alrededor de 5-6 GB (estimaciones orientativas; no hay datos oficiales de cuantización publicados).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con vídeo de alta resolución y lotes; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado para vídeo de resolución moderada.
- GPU de consumo: posible en tarjetas de 24 GB (RTX 3090/4090) en BF16 o en tarjetas de 12-16 GB con cuantización de 8/4 bits, siempre que el pipeline de extracción de fotogramas no consuma demasiada memoria adicional.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de grounding temporal de vídeo (parámetros, contexto, rendimiento o licencia). La única referencia estructural es el modelo base Qwen/Qwen3.5-9B, del que TimeLens2-9B hereda tamaño (9,41B parámetros) y arquitectura, pero no se documentan sus capacidades de grounding temporal para comparar directamente.

| Modelo | Parametros | Contexto | Grounding temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-9B | 9,41B | No disponible | Sí (mIoU medio 50,28 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No documentado | No disponible en esta ficha | Hugging Face |
| Alternativas de grounding temporal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para grounding temporal; no debe esperarse de él descripción general de vídeo, respuesta a preguntas abiertas ni generación de texto libre de calidad.
- Rendimiento desigual entre dominios: el mIoU cae a 22,69 % en Ego4D-NLQ-v2 y 30,23 % en MomentSeeker, muy por debajo de los valores de QVHighlights (70,28 %); en vídeo egocéntrico y búsqueda de momentos la precisión es limitada.
- Riesgo de alucinación temporal: como todo modelo generativo, puede producir intervalos de tiempo plausibles pero incorrectos; en producción conviene validar o acotar las predicciones.
- Idiomas: no se documenta qué idiomas soporta; se desconoce si las consultas funcionan igual de bien en castellano que en inglés.
- Longitud de contexto y duración máxima de vídeo: no disponibles; vídeos muy largos pueden requerir muestreo de fotogramas que degrade la precisión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del artículo/repositorio asociados.
- Madurez: el modelo tiene pocas descargas (78) y likes (2) en el momento de la consulta, y la fecha de creación es reciente; no hay evidencia de uso extensivo en producción.
- Dependencia del pipeline oficial: la model card remite al repositorio TimeLens2 para inferencia y evaluación; el uso fuera de ese pipeline no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-9B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
