# scifi10/larger-clap-general

## Resumen

CLAP (Contrastive Language-Audio Pretraining) es un modelo de representación multimodal audio-texto que funciona de forma análoga a CLIP pero en el dominio del sonido. El checkpoint `scifi10/larger-clap-general` es una redistribución del modelo `laion/larger_clap_general` de LAION, entrenado sobre pares (audio, texto) de audio general, música y habla. Proyecta características de audio y de texto a un espacio latente compartido, de modo que la similitud entre ambas modalidades se mide mediante producto escalar.

El modelo resuelve tareas de clasificación de audio zero-shot y extracción de embeddings multimodales sin necesidad de entrenamiento específico por tarea. No es un modelo generativo de texto: no produce respuestas ni razonamiento, sino puntuaciones de similitud y vectores densos. La arquitectura combina un SWINTransformer sobre espectrogramas log-Mel para la rama de audio y un codificador RoBERTa para la rama de texto.

Es relevante para pipelines de etiquetado automático de audio, búsqueda semántica por texto sobre archivos sonoros y sistemas de recuperación audio-texto. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres: SWINTransformer (audio, entrada log-Mel) + RoBERTa (texto), proyección a espacio latente compartido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch estándar; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (la rama de texto usa RoBERTa; el autor no declara cobertura idiomática) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (state dict, `pytorch_model.bin`/safetensors no confirmado) |

## Arquitectura y entrenamiento

El modelo sigue el diseño CLAP de dos torres. La rama de audio procesa espectrogramas log-Mel mediante un SWINTransformer y extrae un vector de características. La rama de texto codifica la descripción con RoBERTa y produce otro vector. Ambas ramas se proyectan a un espacio latente de dimensión idéntica y se entrenan con una pérdida contrastiva sobre pares (audio, texto), de forma que audio y descripciones correspondientes quedan próximos en ese espacio.

El entrenamiento se realizó sobre audio general, música y habla, según indica la model card. El checkpoint referencia el artículo "Large-scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation" (arXiv 2211.06687), que introduce fusión de características y aumento de pares keyword-to-caption. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Clasificación de audio zero-shot: asigna etiquetas textuales arbitrarias a un clip de audio y devuelve puntuaciones de similitud.
- Extracción de embeddings de audio (`get_audio_features`) para indexación y búsqueda.
- Extracción de embeddings de texto en el mismo espacio latente, lo que permite recuperación audio-texto cruzada.
- Cálculo de similitud audio-texto mediante producto escalar de las proyecciones.
- Procesamiento de audio general, música y habla según la composición declarada del entrenamiento.
- Integración con `transformers` mediante `ClapModel`, `ClapProcessor` y el pipeline `zero-shot-audio-classification`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Etiquetado automático de archivos de audio: se pasan etiquetas candidatas en texto y el modelo puntúa cada clip, útil para catalogar librerías de sonido sin anotación manual.
- Búsqueda semántica por texto sobre archivos sonoros: se indexan embeddings de audio y se consulta con descripciones en lenguaje natural, aprovechando el espacio latente compartido.
- Moderación y filtrado de contenido sonoro: clasificación zero-shot de clips frente a categorías definidas por el operador, sin reentrenamiento.
- Detección de eventos acústicos en monitorización: identificación de sonidos concretos (alarmas, cristales, voces) mediante etiquetas textuales en pipelines de vigilancia.
- Organización de bibliotecas musicales: agrupación y recuperación de pistas por descripción textual de género, instrumentación o mood.
- Análisis de grabaciones de habla: clasificación de segmentos por tipo de contenido o contexto sin un clasificador supervisado dedicado.
- Generación de datasets de entrenamiento: uso de las puntuaciones de similitud para filtrar y curar pares (audio, texto) de forma automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB, por lo que la inferencia en FP32 requiere aproximadamente 1-2 GB de memoria, incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; también funciona en CPU, como demuestra el ejemplo de la model card.
- Opciones de despliegue: `transformers` (PyTorch), pipeline `zero-shot-audio-classification`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| scifi10/larger-clap-general | SWINTransformer + RoBERTa (dos torres) | Audio-texto | Apache 2.0 | Hugging Face |
| laion/larger_clap_general | SWINTransformer + RoBERTa (dos torres) | Audio-texto | Apache 2.0 | Hugging Face |
| laion/clap-htsat-unfused | HTSAT + RoBERTa (dos torres) | Audio-texto | Apache 2.0 | Hugging Face |
| openai/clip-vit-base-patch32 | ViT + transformer de texto | Imagen-texto | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. El checkpoint de `scifi10` es una redistribución del modelo de LAION; la diferencia funcional respecto al original no está documentada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo puntuaciones de similitud y embeddings.
- Riesgo de alucinación en sentido estricto no aplica, pero las puntuaciones zero-shot pueden ser poco fiables ante etiquetas ambiguas o audio fuera de la distribución de entrenamiento.
- Sesgos potenciales derivados del dataset de pares (audio, texto) de LAION, no documentados en la información disponible.
- Cobertura idiomática de la rama de texto no declarada; el rendimiento en castellano no está verificado.
- Sin datos publicados de benchmarks, por lo que la calidad relativa frente a otros checkpoints CLAP no puede evaluarse con cifras.
- El autor del repositorio (`scifi10`) no es el autor original del modelo; conviene verificar la integridad de los pesos antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero debe citarse el artículo original según solicita la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scifi10/larger-clap-general
- Modelo original de referencia: https://huggingface.co/laion/larger_clap_general
- Artículo (arXiv 2211.06687): https://arxiv.org/abs/2211.06687
- DOI: https://doi.org/10.48550/arXiv.2211.06687
