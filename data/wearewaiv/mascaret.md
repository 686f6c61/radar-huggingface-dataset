# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de extracción de características visuales especializado en patología digital, desarrollado por Wearewaiv. Se trata de un fine-tuning del modelo kaiko-ai/midnight, un encoder de visión entrenado específicamente sobre imágenes histopatológicas, y hereda por tanto su dominio de aplicación: la representación vectorial de parches de tejido para tareas downstream como clasificación de cáncer, segmentación o recuperación de imágenes similares.

Con 1.136.480.768 parámetros (aproximadamente 1,14 mil millones) y un tamaño de repositorio de 4,6 GB, el modelo se distribuye en formato safetensors y se integra en el ecosistema transformers mediante código personalizado (custom_code), lo que implica que requiere confiar en la implementación incluida en el repositorio para cargarlo. El pipeline declarado es image-feature-extraction, es decir, no genera texto ni respuestas, sino embeddings de imagen.

Su relevancia actual radica en la creciente demanda de encoders de dominio específico para patología computacional, donde los modelos genéricos de visión (CLIP, DINOv2) rinden por debajo de encoders entrenados sobre tejido. Mascaret parte de una base ya especializada y la ajusta, lo que lo hace útil para pipelines de análisis de portaobjetos completos (WSI). El acceso está restringido: requiere aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned_encoder), basado en kaiko-ai/midnight |
| Parámetros totales | 1.136.480.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mascaret es un encoder de visión obtenido por fine-tuning del modelo kaiko-ai/midnight, que a su vez es un encoder especializado en imágenes de patología. El repositorio declara la etiqueta finetuned_encoder y el pipeline image-feature-extraction, lo que confirma que la salida es un vector de características por imagen o parche, no texto. El modelo incluye código personalizado (custom_code), por lo que la arquitectura exacta debe consultarse en los ficheros del repositorio; no se dispone de detalles sobre el número de capas, dimensión de embedding o mecanismo de atención en la información proporcionada.

No se han publicado en la información disponible datos sobre el volumen de tokens o imágenes de entrenamiento, la composición del dataset de fine-tuning, ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en encoders de visión). Tampoco se detalla ninguna innovación técnica específica del fine-tuning. Cualquier afirmación sobre estos puntos requeriría consultar la model card completa y el paper asociado (arxiv:2607.22861), a los que no se tiene acceso en esta ficha.

## Capacidades

- Extracción de características visuales (embeddings) de imágenes de patología, orientada a parches de tejido histopatológico.
- Representación de imágenes para tareas downstream: clasificación de subtipos tumorales, detección de metástasis, segmentación y búsqueda por similitud.
- Integración con transformers mediante código personalizado y pesos safetensors.
- Compatible con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio de inferencia.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder puro.
- Capacidades multilingües: no aplica, al no procesar texto.
- No dispone de modo thinking, visión generalista ni audio.

## Casos de uso

- Clasificación de parches histopatológicos: se extraen embeddings de cada parche de una muestra y se entrena un clasificador ligero (regresión logística o MLP) encima para distinguir tejido tumoral de benigno; el encoder especializado aporta representaciones más discriminativas que un modelo genérico.
- Búsqueda de imágenes similares en archivos de patología: indexando los embeddings de un repositorio de portaobjetos, se pueden recuperar casos morfológicamente parecidos para apoyo diagnóstico o docencia.
- Control de calidad de tinciones: comparando embeddings de muestras teñidas con distintas protocolos, se detectan desviaciones sistemáticas en la tinción H&E que podrían afectar al diagnóstico.
- Preprocesado para modelos de visión-lenguaje en patología: los embeddings de Mascaret pueden alimentar la rama visual de un sistema multimodal que genere informes descriptivos a partir de imágenes.
- Detección de artefactos en WSI: entrenando un clasificador sobre los embeddings para identificar parches con burbujas, desenfoque o pliegues de tejido, se filtra el ruido antes del análisis principal.
- Investigación traslacional: uso de las representaciones para agrupar cohortes de pacientes por similitud morfológica y buscar correlaciones con datos clínicos o genómicos.
- Segmentación asistida: combinando los mapas de características con cabeceras de segmentación, se delimitan regiones de interés (tumor, estroma, necrosis) en portaobjetos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 4,5 GB solo para pesos, más memoria para activaciones; en fp16/bf16 se reduce a unos 2,3 GB de pesos.
- GPU recomendadas: NVIDIA A100 o H100 para procesamiento por lotes de portaobjetos completos; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en fp16 para lotes pequeños; en fp32 se recomienda 12 GB o más.
- Opciones de despliegue: transformers con custom_code (requiere confiar en el código del repositorio), endpoints compatibles según la etiqueta del modelo; no se confirma soporte de vLLM, llama.cpp u Ollama, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | Acceso |
|---|---|---|---|---|
| Mascaret (wearewaiv) | 1,14 B | Patología (fine-tune de midnight) | other, restringida | Gated en HF |
| kaiko-ai/midnight | No disponible | Patología | No disponible | Público en HF |
| DINOv2 (ViT-L) | ~300 M | Visión general | Apache 2.0 / research | Público |
| CLIP ViT-L/14 | ~428 M | Visión-lenguaje general | MIT (variantes) | Público |

Mascaret se diferencia de los encoders genéricos por su especialización en tejido histopatológico, a costa de una licencia restrictiva y un tamaño mayor. Frente a su modelo base midnight, la comparación directa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: su uso fuera de imágenes de patología no está validado y probablemente dé resultados pobres.
- Licencia "other" con acceso restringido: es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso comercial; no se garantiza permiso de uso en producción.
- Incluye custom_code: cargar el modelo ejecuta código del repositorio, lo que supone un riesgo de seguridad que debe evaluarse en entornos controlados.
- No es un modelo generativo: no produce texto, diagnósticos ni informes; cualquier salida interpretable requiere cabeceras o clasificadores adicionales entrenados por el usuario.
- Riesgo de sesgo: al entrenarse sobre datasets de patología concretos, puede heredar sesgos de población, tinción o escáner que degraden su rendimiento en cohortes distintas.
- No se dispone de información sobre validación clínica; no debe usarse como herramienta diagnóstica sin evaluación regulatoria y supervisión médica.
- Sin datos publicados de benchmarks en la información disponible, por lo que no es posible comparar su rendimiento de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper asociado (referencia arxiv:2607.22861): https://arxiv.org/abs/2607.22861
