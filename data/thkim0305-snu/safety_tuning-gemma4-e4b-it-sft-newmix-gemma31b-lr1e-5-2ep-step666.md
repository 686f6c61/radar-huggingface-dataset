# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step666

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step666 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. El ajuste se ha realizado sobre un conjunto de datos de seguridad y razonamiento ("newmix") compuesto por 61.863 ejemplos generados a partir de trayectorias de un modelo profesor Gemma-4-31B-it. Se trata de un checkpoint de investigación en el paso 666 de 968 (iteración Megatron 665, época 1,38 de 2) de un entrenamiento con tasa de aprendizaje 1e-5.

El modelo base es Gemma 4 E4B-it, una variante de 4.000 millones de parámetros efectivos de la familia Gemma 4 de Google, con una arquitectura que combina capas con atención compartida de clave/valor (KV-shared) y torres multimodales de visión y audio. El ajuste se ha llevado a cabo con el framework slime sobre Megatron, entrenando los parámetros PLE (per-layer embeddings). Los tensores que el entrenamiento no ha producido (torres de visión y audio, claves y valores de las capas con KV compartida) se conservan sin cambios respecto al modelo base.

Su relevancia radica en que documenta un experimento de alineación de seguridad mediante SFT con destilación desde un modelo profesor mayor, un patrón habitual en investigación sobre modelos pequeños con capacidades de razonamiento. Al ser un checkpoint intermedio y con cero descargas, debe considerarse material de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, con capas de atencion KV compartida y torres multimodales de vision y audio) |
| Parametros totales | 7.996.156.490 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 16,0 GB) |
| Idiomas soportados | No disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revision 4ecc2ba6) y se ha ajustado mediante SFT sobre un dataset de seguridad y razonamiento denominado "newmix", con 61.863 ejemplos construidos a partir de trayectorias generadas por el modelo profesor Gemma-4-31B-it. El entrenamiento se ha ejecutado con slime sobre Megatron, con tasa de aprendizaje 1e-5 y dos épocas planificadas; este checkpoint corresponde al paso 666 de 968 (iteración Megatron 665, época 1,38). Se ha entrenado el bloque PLE (per-layer embeddings).

Los tensores que el entrenamiento no ha generado, como las torres de visión y audio y las claves y valores de las capas con KV compartida, se han exportado sin cambios desde el modelo base con el script gemma4_export_hf.py, conservando forma y tipo de dato originales. No se mencionan detalles sobre el dataset de preentrenamiento del modelo base, ni sobre el uso de RLHF o DPO en este ajuste. El autor describe explícitamente el artefacto como un checkpoint de investigación intermedio, y señala que existe un checkpoint final correspondiente al paso 968 del mismo entrenamiento.

## Capacidades

- Generacion de texto y razonamiento: el ajuste se orienta a seguridad y razonamiento, con trayectorias destiladas de un modelo profesor de 31B.
- Capacidades multimodales heredadas del modelo base: torres de vision y audio conservadas sin cambios, por lo que el modelo mantiene la interfaz multimodal de Gemma 4 E4B-it.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito: el tag "reasoning" sugiere entrenamiento en cadenas de razonamiento, pero no se detalla el formato ni si emplea etiquetas think.
- Comportamiento de seguridad: el ajuste busca mejorar la respuesta del modelo en escenarios sensibles, aunque no se publican evaluaciones cuantitativas.

## Casos de uso

- Investigacion sobre alineacion de seguridad: el checkpoint permite estudiar la evolucion del comportamiento de seguridad a lo largo del entrenamiento comparando el paso 666 con el paso 968 y con el modelo base.
- Destilacion desde modelos profesor: sirve como referencia para reproducir pipelines de SFT con trayectorias de un modelo mayor (Gemma-4-31B-it) sobre un modelo de 4B efectivos.
- Evaluacion de tecnicas de entrenamiento eficiente: al entrenarse solo el bloque PLE con Megatron y slime, es util para analizar el impacto de congelar el resto de tensores (torres multimodales y KV compartidas).
- Experimentos de razonamiento seguro: puede emplearse en entornos de laboratorio para medir si el SFT de seguridad preserva o degrada capacidades de razonamiento.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Gemma, puede servir como punto de partida para estudios comparativos de continuacion del entrenamiento.
- Analisis de robustez multimodal: al conservar las torres de vision y audio del modelo base, permite comprobar si el ajuste de texto afecta a las capacidades multimodales heredadas.
- Docencia y reproduccion: util en cursos o talleres sobre SFT, destilacion y frameworks de entrenamiento distribuido (Megatron, slime).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de ~8.000 millones de parametros en safetensors ocupa 16,0 GB en el repositorio; en bf16 la inferencia requiere aproximadamente 16 GB de VRAM mas overhead de contexto y activaciones, y en cuantizacion de 8 bits o 4 bits se reduce a rangos aproximados de 8-10 GB y 5-6 GB respectivamente (estimaciones generales, no publicadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB en bf16) y en GPU de datacenter como A100 o H100.
- Opciones de despliegue: el autor indica formato Hugging Face transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step666 | 7.996.156.490 (metadatos Hub) | No disponible | Sin benchmarks publicados | gemma | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (modelo base) | No disponible en la informacion | No disponible | No disponible | gemma | Hugging Face (modelo base referenciado) |
| Checkpoint final del mismo entrenamiento (...-2ep-step968) | No disponible | No disponible | No disponible | gemma | Hugging Face (mencionado por el autor) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros modelos de ~4-8B ajustados para seguridad) mas alla de los artefactos de la misma familia mencionados en la model card.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 666 de 968 (epoca 1,38 de 2), por lo que no es el modelo final del entrenamiento y su rendimiento puede ser inferior al del checkpoint del paso 968.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no se puede verificar que el ajuste mejore realmente la seguridad ni cuanto degrada otras capacidades.
- Sesgos conocidos: no disponibles; hereda los del modelo base Gemma 4 E4B-it, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; los modelos ajustados con trayectorias de razonamiento pueden generar cadenas plausibles pero incorrectas.
- Idiomas y contexto: no se especifican; la ausencia de metadatos de idioma impide garantizar cobertura multilingue.
- Licencia Gemma: impone condiciones de uso (terminos de uso de Gemma) que deben revisarse antes de cualquier uso comercial o redistribucion.
- Tensores no entrenados: las torres de vision y audio y las claves/valores de las capas con KV compartida son los del modelo base, por lo que el ajuste de seguridad solo afecta a una parte de la red.
- Reproducibilidad: el dataset "newmix" y las trayectorias del profesor no se detallan en la model card, lo que dificulta reproducir el entrenamiento.
- Uso en produccion: no recomendado sin evaluacion adicional; el autor lo describe como checkpoint de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step666
- Modelo base: google/gemma-4-E4B-it (revision 4ecc2ba6), referenciado en la model card; no se proporciona URL directa en la informacion disponible.
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
