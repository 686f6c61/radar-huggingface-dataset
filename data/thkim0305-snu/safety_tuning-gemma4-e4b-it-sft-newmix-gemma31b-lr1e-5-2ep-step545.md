# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step545

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step545 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad y razonamiento denominado "newmix", con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos), a una tasa de aprendizaje de 1e-5 durante 2 épocas.

Se trata de un checkpoint de investigación correspondiente al paso 545 de 968 (iteración Megatron 544, época 1,13 de 2), no al checkpoint final. El entrenamiento se realizó con el framework slime Megatron, con entrenamiento de PLE (probablemente parámetros de embeddings posicionales o similares). El repositorio ocupa 16,0 GB y contiene aproximadamente 7.996.156.490 parámetros según los metadatos del Hub.

Su relevancia es limitada: al ser un checkpoint intermedio de un run de investigación con 0 descargas y 0 likes, no está pensado para uso en producción, sino como material de estudio sobre técnicas de safety tuning y destilación de razonamiento desde un modelo profesor de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), con torres de visión y audio y capas KV compartidas según la model card |
| Parametros totales | 7.996.156.490 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it (revisión 4ecc2ba6), que según la model card incluye torres de visión y audio, así como capas con KV compartidas. Los tensores que el entrenamiento no produjo (torres de visión/audio y claves/valores de las capas KV compartidas) se mantienen como los tensores originales del modelo base, con la misma forma y tipo de dato, exportados mediante gemma4_export_hf.py.

El ajuste fino se realizó con SFT sobre el dataset "newmix" de seguridad y razonamiento, compuesto por 61.863 ejemplos con trayectorias del profesor Gemma-4-31B-it. Se usó el framework slime Megatron con PLE entrenado, learning rate de 1e-5 y 2 épocas. El checkpoint corresponde al paso 545 de 968. No se documentan detalles sobre RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento: el ajuste SFT está orientado a seguridad y razonamiento, con trayectorias destiladas del profesor Gemma-4-31B-it.
- Capacidades de visión y audio: heredadas del modelo base Gemma-4-E4B-it, aunque los tensores correspondientes no se actualizaron durante el entrenamiento.
- Seguridad: el dataset de entrenamiento ("newmix") está etiquetado como safety, por lo que el modelo está orientado a comportamientos seguros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre safety tuning: el checkpoint permite estudiar la evolución del ajuste de seguridad entre el paso 545 y el checkpoint final (paso 968), comparando métricas de seguridad y razonamiento en ambos puntos del entrenamiento.
- Destilación de razonamiento desde un profesor de 31B: sirve como caso de estudio de cómo transferir trayectorias de un modelo grande (Gemma-4-31B-it) a un modelo de ~8B parámetros mediante SFT.
- Evaluación de técnicas de entrenamiento con slime Megatron y PLE: útil para reproducir o analizar la configuración de entrenamiento (lr 1e-5, 2 épocas, 61.863 ejemplos) en experimentos de investigación.
- Análisis de checkpoints intermedios: permite medir si el rendimiento en tareas de seguridad y razonamiento satura antes del final del entrenamiento o sigue mejorando hasta el paso 968.
- Base para experimentos de continuación de entrenamiento: al mantener intactos los tensores de visión/audio y KV compartidas, puede servir como punto de partida para estudios que comparen actualizar o congelar esas componentes.
- Referencia en trabajos académicos sobre safety SFT: el autor lo publica como checkpoint de investigación, por lo que es adecuado como material reproducible en publicaciones o tesis sobre alineamiento y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~8.000 millones de parámetros: en fp16 serían necesarios aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB. Estas cifras son estimaciones generales, no datos del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada (por tamaño, sería viable en GPUs de 24 GB como la RTX 4090 en cuantizaciones reducidas, pero no hay confirmación del autor).
- Opciones de despliegue: el formato es Hugging Face transformers según la model card; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step545 | 7.996.156.490 | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final del mismo run (...-2ep-step968) | no disponible | no disponible | no disponible | gemma | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 545 de 968), no el modelo final; su rendimiento puede ser inferior al del checkpoint final del mismo run.
- Checkpoint de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Los tensores de visión, audio y KV compartidas no se actualizaron durante el entrenamiento, por lo que esas capacidades corresponden al modelo base sin ajuste.
- No se documentan idiomas soportados ni longitud de contexto.
- No se han publicado benchmarks, por lo que no hay datos objetivos de rendimiento ni de seguridad.
- Licencia "gemma": sujeta a los términos de la licencia de Gemma, que imponen restricciones y obligaciones específicas para uso comercial; debe revisarse antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- El ajuste sobre datos de seguridad no garantiza comportamiento seguro en todos los dominios; no hay evaluación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step545
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
