# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step484

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step484 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario thkim0305-SNU. Se trata de un experimento de investigacion orientado al entrenamiento en seguridad y razonamiento (safety-reasoning), entrenado sobre un conjunto de datos llamado "newmix" con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos).

El checkpoint corresponde al paso 484 de 968 (iteracion Megatron 483, epoca 1,00 de 2) de un entrenamiento con tasa de aprendizaje 1e-5 usando el framework slime con Megatron y entrenamiento de embeddings posicionales (PLE). Existe un checkpoint final asociado (...-2ep-step968). El modelo tiene 7.996.156.490 parametros segun los metadatos del Hub y un tamano de repositorio de 16,0 GB.

Su relevancia es acotada: se trata de un checkpoint de investigacion sin descargas ni likes, no una version de produccion. Resulta de interes para quienes estudian el ajuste fino de seguridad con destilacion de trayectorias de razonamiento desde un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, con capas KV compartidas y torres de vision/audio en el modelo base) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revision 4ecc2ba6) y se ajusta mediante SFT sobre 61.863 ejemplos de datos de seguridad y razonamiento ("newmix"), con trayectorias generadas por el profesor Gemma-4-31B-it. El entrenamiento se realizo con el framework slime sobre Megatron, con tasa de aprendizaje 1e-5, durante 2 epocas; este checkpoint captura el punto medio (paso 484, epoca 1,00). Se entreno el modulo PLE (embeddings posicionales).

Segun la model card, los tensores que el entrenamiento no produjo (torres de vision y audio, y k/v de las capas con KV compartida) se conservan como tensores del modelo base sin cambios, con la forma y el tipo de dato originales (exportacion mediante gemma4_export_hf.py). El checkpoint es de investigacion y esta pensado como parte de una ejecucion cuyo resultado final es el checkpoint ...-2ep-step968.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Gemma 4 E4B-it.
- Ajuste especifico en seguridad y razonamiento ("safety-reasoning") mediante SFT con trayectorias de un profesor de 31B.
- Capacidades multimodales potenciales (vision y audio) presentes en el modelo base, aunque las torres correspondientes no fueron entrenadas en este ajuste.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento: el tag "reasoning" sugiere entrenamiento con trayectorias de razonamiento; no se detalla si usa etiquetas think.

## Casos de uso

- Investigacion en ajuste fino de seguridad: el checkpoint permite analizar la evolucion del comportamiento de seguridad a mitad de entrenamiento (epoca 1 de 2) frente al checkpoint final, comparando metricas de rechazo y utilidad.
- Destilacion de razonamiento desde modelos grandes: sirve como ejemplo reproducible de SFT con trayectorias de un profesor de 31B sobre un modelo de ~8B parametros.
- Evaluacion de tecnicas de entrenamiento con Megatron/slime: util para validar configuraciones de entrenamiento (lr 1e-5, 2 epocas, PLE entrenado) en modelos de la familia Gemma 4.
- Linea base intermedia en estudios de seguridad: permite medir si el ajuste de seguridad introduce regresiones en capacidades generales respecto al modelo base google/gemma-4-E4B-it.
- Prototipado de asistentes con filtros de seguridad: en entornos de laboratorio, para probar respuestas ante prompts sensibles antes de desplegar el checkpoint final.
- Analisis de artefactos de exportacion: el checkpoint documenta que tensores no entrenados (vision, audio, k/v compartidas) se mantienen del modelo base, util para validar pipelines de exportacion a Hugging Face transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~8.000 millones de parametros en precision completa (fp16/bf16) requiere del orden de 16 GB de VRAM solo para pesos, mas memoria para el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (16,0 GB) sugiere que los pesos en bf16 caben en GPUs de 24 GB (por ejemplo, RTX 4090) si el contexto es moderado, pero no hay datos oficiales.
- Opciones de despliegue: el formato es Hugging Face transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step484 | 7.996.156.490 | no disponible | no disponible | gemma | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final ...-2ep-step968 (misma ejecucion) | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 484 de 968), no una version final; su comportamiento puede ser inestable o incompleto respecto al checkpoint final.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas; no hay evidencia de mejora medible frente al modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base google/gemma-4-E4B-it.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia "gemma": el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma; deben revisarse antes de cualquier uso en produccion.
- Las torres de vision y audio y las k/v de las capas KV compartidas no fueron entrenadas y se conservan del modelo base, por lo que las capacidades multimodales no estan ajustadas.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step484
- Modelo base: google/gemma-4-E4B-it (revision 4ecc2ba6), referenciado en la model card; no se proporciona URL directa en la informacion disponible.
- Checkpoint final de la misma ejecucion: ...-2ep-step968, mencionado en la model card; no se proporciona URL directa en la informacion disponible.
