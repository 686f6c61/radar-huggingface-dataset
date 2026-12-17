# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step182

## Resumen

Checkpoint intermedio de ajuste fino supervisado (SFT) sobre `google/gemma-4-E4B-it` (revision `4ecc2ba6`), desarrollado por `thkim0305-SNU`. Corresponde al paso 182 de 968 (iteracion 181 de Megatron, epoca 0,38 de 2) de un entrenamiento de seguridad y razonamiento con datos `newmix` y trayectorias generadas por el profesor Gemma-4-31B-it (61.863 ejemplos), a una tasa de aprendizaje de 1e-5 con el framework slime Megatron, entrenando los parametros PLE (per-layer embeddings).

El modelo es un derivado experimental orientado a investigacion, no un lanzamiento de produccion. Su interes reside en documentar el efecto del ajuste de seguridad y razonamiento sobre la familia Gemma 4 en un punto intermedio del entrenamiento, lo que permite comparar la evolucion frente al checkpoint final (`...-2ep-step968`). Los tensores que el entrenamiento no produjo (torres de vision y audio, y las claves/valores de las capas con KV compartidas) permanecen como los tensores originales del modelo base, con la misma forma y tipo de dato.

El repositorio ocupa 16,0 GB y los metadatos del Hub indican 7.996.156.490 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (PLE, per-layer embeddings); capas con KV compartidas |
| Parametros totales | 7.996.156.490 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y conserva su arquitectura: un transformer con embeddings por capa (PLE) y capas con claves y valores compartidas. El ajuste se realizo mediante SFT supervisado sobre el conjunto `newmix` de seguridad y razonamiento, compuesto por 61.863 ejemplos con trayectorias generadas por el modelo profesor Gemma-4-31B-it. El entrenamiento se ejecuto con slime Megatron, entrenando los parametros PLE, con tasa de aprendizaje 1e-5 durante 2 epocas. El checkpoint publicado corresponde al paso 182 de 968 (iteracion 181, epoca 0,38), por lo que es un estado intermedio del mismo run que produjo el checkpoint final `...-2ep-step968`.

Los tensores no generados durante el entrenamiento (torres de vision y audio, y claves/valores de las capas con KV compartidas) se exportaron sin cambios desde el modelo base mediante `gemma4_export_hf.py`, preservando forma y tipo de dato originales. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento, heredados de la familia Gemma 4.
- Ajuste especifico en seguridad y razonamiento supervisado (tags `safety`, `sft`, `reasoning`).
- Capacidades multimodales (vision y audio) presentes en los tensores del modelo base, aunque no se especifica si el ajuste las preserva o las modifica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste de seguridad: el checkpoint permite estudiar la evolucion de las metricas de seguridad en el paso 182 frente al checkpoint final y al modelo base, comparando curvas de entrenamiento.
- Evaluacion de trayectorias de profesor: al haberse entrenado con trayectorias de Gemma-4-31B-it, sirve para analizar la transferencia de razonamiento de un modelo profesor de 31B a un modelo de ~8B.
- Analisis de ablacion de hiperparametros: con lr 1e-5 y 2 epocas documentados, se puede comparar contra otros runs de la misma familia para aislar el efecto de la tasa de aprendizaje.
- Reproduccion de pipelines SFT con slime Megatron: el checkpoint y su exportacion con `gemma4_export_hf.py` sirven como referencia para validar flujos de entrenamiento y exportacion a transformers.
- Estudio de capas con KV compartidas y PLE: al conservar los tensores no entrenados del modelo base, permite inspeccionar que parametros se actualizan realmente durante el SFT.
- Base para experimentos de seguridad en entornos controlados: util como punto de partida para pruebas de red-teaming y evaluacion de sesgos antes de considerar un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~8.000 millones de parametros, en bf16 rondaria los 16 GB de pesos, y en cuantizacion de 4 bits unos 4-5 GB, aunque estos valores son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: formato Hugging Face transformers; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix (este) | 7.996.156.490 | no disponible | gemma | Hugging Face, checkpoint de investigacion |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | gemma | Hugging Face |
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-...-2ep-step968 | no disponible | no disponible | gemma | Hugging Face, checkpoint final del mismo run |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 182 de 968, epoca 0,38 de 2): no representa el estado final del entrenamiento y su calidad puede ser inferior a la del checkpoint final.
- Marcado explicitamente como "research checkpoint": no esta pensado para uso en produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: licencia `gemma`, con las condiciones de uso que establece dicha licencia; no se detallan restricciones adicionales en la informacion proporcionada.
- Los tensores de vision, audio y las claves/valores de las capas con KV compartidas no fueron entrenados, por lo que su comportamiento multimodal no esta validado tras el SFT.
- No se han publicado benchmarks que respalden mejoras de seguridad o razonamiento frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step182
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
