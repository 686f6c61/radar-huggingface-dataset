# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step303

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step303 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, desarrollado por thkim0305-SNU. El ajuste se ha realizado sobre un conjunto de datos de seguridad y razonamiento ("newmix") con trayectorias generadas por el profesor Gemma-4-31B-it, compuesto por 61.863 ejemplos, con una tasa de aprendizaje de 1e-5 y entrenamiento en dos épocas.

Se trata de un checkpoint de investigación correspondiente al paso 303 de 968 (iteración 302 de Megatron, época 0,63 de 2), no al checkpoint final. El modelo tiene aproximadamente 8.000 millones de parámetros (7.996.156.490 según los metadatos del Hub) y un tamaño de repositorio de 16,0 GB. Su relevancia radica en que documenta el proceso de alineación de seguridad con datos de razonamiento destilados de un modelo profesor de mayor tamaño, y sirve como referencia experimental para estudiar el efecto del SFT en seguridad antes de alcanzar el checkpoint final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, con capas KV compartidas y torres de vision/audio heredadas del base) |
| Parametros totales | 7.996.156.490 (aprox. 8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 del modelo google/gemma-4-E4B-it (revisión 4ecc2ba6), de aproximadamente 8.000 millones de parámetros. El ajuste se ha realizado con SFT sobre un dataset de seguridad y razonamiento ("newmix") que incorpora trayectorias del profesor Gemma-4-31B-it (61.863 ejemplos). El entrenamiento utilizó el framework slime con Megatron y se entrenó el módulo PLE (per-layer embeddings). Los tensores que el entrenamiento no produjo —torres de vision y audio, y las claves/valores de las capas con KV compartidas— son los tensores originales del modelo base sin modificar, según la exportación realizada con gemma4_export_hf.py (cada tensor base presente con su forma y tipo originales).

El checkpoint corresponde al paso 303 de 968 (iteración 302 de Megatron, época 0,63 de 2) con learning rate de 1e-5. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del uso de trayectorias de profesor y del ajuste de PLE.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma 4.
- Ajuste específico en seguridad: el entrenamiento SFT sobre datos de seguridad y razonamiento busca mejorar el comportamiento seguro del modelo.
- Capacidades multimodales potenciales (vision y audio) heredadas del modelo base, aunque los tensores de esas torres no fueron modificados durante el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite estudiar cómo evoluciona el comportamiento seguro del modelo a lo largo del entrenamiento (comparando el paso 303 con el checkpoint final del paso 968) y evaluar el efecto de las trayectorias de un profesor de 31B sobre un modelo de 8B.
- Evaluación de destilación de razonamiento: al haberse entrenado con trayectorias de Gemma-4-31B-it, sirve para analizar la transferencia de capacidades de razonamiento desde un modelo profesor grande a uno más pequeño.
- Análisis de checkpoints intermedios: útil para estudiar dinámicas de entrenamiento (época 0,63 de 2) y detectar cuándo aparecen o se degradan comportamientos de seguridad.
- Experimentos de ajuste fino posterior: puede servir como punto de partida para investigaciones adicionales de SFT o preferencia sobre seguridad.
- Evaluación comparativa de seguridad: permite medir métricas de seguridad en un checkpoint no final y contrastarlas con el modelo base y con el checkpoint final.
- Docencia y reproducción de experimentos: documenta una configuración concreta (lr 1e-5, 2 épocas, 61.863 ejemplos, slime/Megatron) reproducible en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 8.000 millones de parámetros, en precisión bf16/fp16 se requieren del orden de 16 GB solo para pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16-24 GB de VRAM en cuantización de 8 o 4 bits (estimación orientativa, no confirmada).
- Opciones de despliegue: el autor indica formato Hugging Face transformers; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-...step303 | aprox. 8B | no disponible | no disponible | gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (base) | aprox. 8B | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final ...-2ep-step968 (misma ejecución) | aprox. 8B | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 303 de 968, época 0,63 de 2), no el modelo final; su comportamiento puede ser inestable o incompleto respecto al checkpoint final.
- Es un checkpoint de investigación; no se documenta su idoneidad para uso en producción.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma, que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinación: no documentado; al derivar de un modelo de lenguaje de 8B, persiste el riesgo habitual de generación de contenido incorrecto.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- Los tensores de vision y audio no fueron entrenados en este ajuste, por lo que su calidad multimodal no está garantizada tras el SFT.
- No se documentan sesgos conocidos ni evaluaciones de seguridad cuantitativas en la información disponible.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step303
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
