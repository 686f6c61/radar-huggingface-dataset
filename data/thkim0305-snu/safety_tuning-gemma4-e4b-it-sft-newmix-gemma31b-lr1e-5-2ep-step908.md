# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step908

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step908 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. Se trata de un experimento de investigacion orientado a alinear el modelo hacia respuestas seguras y con razonamiento explicito, entrenado sobre un conjunto de datos de seguridad y razonamiento ("newmix") generado con trayectorias de un modelo profesor Gemma-4-31B-it (61.863 ejemplos).

El checkpoint corresponde al paso 908 de 968 de entrenamiento (iteracion 907 de Megatron, epoca 1,88 de 2), con una tasa de aprendizaje de 1e-5 y un pipeline de entrenamiento basado en Megatron y slime, donde se entrenaron los parametros PLE (Per-Layer Embeddings). Es relevante como material de investigacion para estudiar la transferencia de capacidades de razonamiento de modelos grandes a modelos pequenos mediante destilacion de trayectorias, aunque no es un modelo listo para produccion: es un checkpoint intermedio y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer, con capas KV-compartidas y torres de vision/audio en el modelo base) |
| Parametros totales | 7.996.156.490 (aproximadamente 8,0 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it (revision 4ecc2ba6), un transformer de aproximadamente 8.000 millones de parametros que incluye capas con KV compartidas y torres de vision y audio. El checkpoint ha sido ajustado mediante SFT sobre un dataset de seguridad y razonamiento ("newmix") compuesto por 61.863 ejemplos con trayectorias generadas por el modelo profesor Gemma-4-31B-it.

El entrenamiento se realizo con Megatron (pipeline slime) durante 2 epocas, con learning rate de 1e-5, y se entrenaron los parametros PLE (Per-Layer Embeddings). Este checkpoint es el paso 908 de 968; existe un checkpoint final en el paso 968 del mismo run. Los tensores que el entrenamiento no produjo (torres de vision y audio, claves y valores de las capas con KV compartido) se conservan sin cambios respecto al modelo base, exportados mediante gemma4_export_hf.py con la forma y el dtype originales.

## Capacidades

- Generacion de texto y razonamiento: el ajuste SFT se centro en trayectorias de razonamiento del profesor Gemma-4-31B-it, por lo que se espera capacidad de razonamiento explicito (etiquetas think) y respuestas con trazas de pensamiento.
- Seguridad y moderacion: el dataset de entrenamiento es de seguridad, orientado a reducir respuestas daninas y mejorar el rechazo seguro.
- Capacidades heredadas del base: al ser un ajuste sobre google/gemma-4-E4B-it, conserva la arquitectura multimodal del base (torres de vision y audio sin modificar), aunque no hay evidencia en la informacion disponible de que el SFT haya reforzado esas capacidades.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el entrenamiento con trayectorias de razonamiento sugiere cierta capacidad, pero no esta documentada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en destilacion de razonamiento: usar este checkpoint para analizar como las trayectorias de un profesor de 31B se transfieren a un modelo de 8B mediante SFT, comparando el paso 908 con el checkpoint final (paso 968) y con el base.
- Evaluacion de seguridad en modelos pequenos: servir como punto de partida para medir tasas de rechazo seguro y falsos positivos en tareas de moderacion, dado que el dataset de entrenamiento es especificamente de seguridad.
- Estudio de entrenamiento de PLE: al haberse entrenado solo los parametros PLE, el checkpoint permite aislar el efecto de este subconjunto de parametros en el comportamiento del modelo.
- Baseline para experimentos de alineacion: comparar contra el base google/gemma-4-E4B-it para cuantificar la ganancia de seguridad y el posible coste en capacidad general.
- Analisis de checkpoints intermedios: estudiar la dinamica de entrenamiento (epoca 1,88 de 2) y la evolucion de metricas entre pasos.
- Prototipado academico de asistentes con razonamiento explicito: en entornos de investigacion, probar respuestas con trazas de pensamiento para tareas de analisis de seguridad, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en precision bf16/fp16 para los ~8.000 millones de parametros; alrededor de 8-9 GB en cuantizacion de 8 bits y 4-5 GB en 4 bits (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente en bf16 para un solo modelo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: al estar en formato Hugging Face transformers, es compatible con transformers, vLLM y TGI; para cuantizacion ligera seria necesario convertir a GGUF y usar llama.cpp u Ollama (no se proporcionan conversiones).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step908 | ~8,0B | no disponible | gemma | Hugging Face (checkpoint intermedio) | SFT de seguridad con trayectorias de Gemma-4-31B-it |
| google/gemma-4-E4B-it (base) | ~8,0B | no disponible | gemma | Hugging Face (oficial) | Modelo base multimodal sin ajuste de seguridad |
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-2ep-step968 | ~8,0B | no disponible | gemma | Hugging Face (checkpoint final del mismo run) | Version final del entrenamiento |
| Gemma-4-31B-it (profesor) | ~31B | no disponible | gemma | Hugging Face (oficial) | Modelo profesor que genero las trayectorias |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 908 de 968), no el modelo final; su calidad puede ser inferior a la del checkpoint del paso 968.
- Es un modelo de investigacion, no validado para produccion.
- No hay resultados de benchmarks publicados; el rendimiento real es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de ~8B suelen presentar mayor tasa de alucinacion que los de mayor tamano.
- Sesgos conocidos: no documentados; hereda los sesgos del base google/gemma-4-E4B-it y del dataset de seguridad utilizado.
- Idiomas: no se especifican; se desconoce si el SFT ha degradado capacidades multilingues del base.
- Licencia gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen restricciones de uso prohibido y obligaciones de atribucion.
- Las torres de vision y audio y las claves/valores de las capas KV-compartidas no se entrenaron; su comportamiento multimodal no ha sido validado tras el SFT.
- No se proporcionan cuantizaciones ni conversiones a GGUF; el despliegue en hardware limitado requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step908
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
