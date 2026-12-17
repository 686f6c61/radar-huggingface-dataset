# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step424

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step424 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. El entrenamiento se realizó sobre un conjunto de datos de seguridad y razonamiento denominado newmix, con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos), a una tasa de aprendizaje de 1e-5 y durante 2 épocas. Este checkpoint corresponde al paso 424 de 968 (iteración Megatron 423, época 0,88 de 2).

El modelo tiene como objetivo mejorar el comportamiento en tareas de seguridad y razonamiento respecto al base, mediante datos sintéticos generados por un modelo profesor de mayor tamaño. Es relevante como ejemplo de destilación de trayectorias de razonamiento desde un modelo de 31B hacia uno de aproximadamente 8B, y como artefacto de investigación intermedio que permite estudiar la evolución del ajuste fino. Se distribuye en formato safetensors para Hugging Face transformers, con los tensores de visión, audio y las claves/valores de las capas con KV compartido sin modificar respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer, familia E4B; detalles internos no disponibles) |
| Parametros totales | 7.996.156.490 (aproximadamente 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors (Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E4B-it (revisión 4ecc2ba6), perteneciente a la familia Gemma 4 de Google. La arquitectura concreta (número de capas, cabezas de atención, mecanismo de atención, capas con KV compartido, torres de visión y audio) no está detallada en la información disponible; la model card menciona la existencia de torres de visión y audio y de capas con KV compartido, cuyos tensores se mantienen sin cambios respecto al base.

El entrenamiento se realizó con el framework slime sobre Megatron, con entrenamiento de PLE (probablemente positional/parameter-level embeddings, no detallado). Se usaron 61.863 ejemplos de datos de seguridad y razonamiento (newmix) con trayectorias del profesor Gemma-4-31B-it, tasa de aprendizaje 1e-5 y 2 épocas. El checkpoint publicado corresponde al paso 424 de 968 (iteración Megatron 423, época 0,88 de 2). No se indica si hubo RLHF, DPO u otras etapas posteriores al SFT.

## Capacidades

- Generación de texto y razonamiento, heredadas del base Gemma-4-E4B-it y reforzadas con trayectorias de razonamiento del profesor.
- Comportamiento orientado a seguridad, al haberse ajustado sobre datos de seguridad y razonamiento.
- Capacidades multimodales potenciales (visión y audio) heredadas del base, aunque los tensores de esas torres no fueron modificados durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el ajuste con trayectorias de razonamiento sugiere cierta capacidad, pero no se documenta.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre destilación de razonamiento: el checkpoint permite estudiar cómo evoluciona el modelo entre el paso 424 y el paso 968 final, comparando métricas de seguridad y razonamiento en cada etapa.
- Evaluación de seguridad en modelos pequeños: sirve como base para medir la eficacia de datos de seguridad generados por un profesor de 31B sobre un modelo de 8B en tareas de moderación y rechazo de contenidos dañinos.
- Análisis de checkpoints intermedios: útil para investigar fenómenos de olvido catastrófico, sobreajuste o degradación de capacidades multimodales al ajustar solo con datos de texto.
- Reproducción de experimentos de SFT: el autor documenta hiperparámetros (lr 1e-5, 2 épocas, 61.863 ejemplos) que permiten reproducir o extender el entrenamiento con el framework slime/Megatron.
- Base para ajustes posteriores: al ser un checkpoint intermedio, puede servir como punto de partida para experimentos de RLHF, DPO o ajuste específico de dominio sobre seguridad.
- Estudio de eficiencia de entrenamiento: permite comparar el coste y el rendimiento de destilar trayectorias de un profesor de 31B hacia un modelo de 8B frente a entrenar con datos humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 8B parámetros en fp16/bf16 se requieren del orden de 16 GB de VRAM; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones genéricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16/bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16/bf16 con margen limitado y para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16/bf16 y en GPUs de 8-12 GB con cuantización de 4 bits (estimación genérica).
- Opciones de despliegue: Hugging Face transformers (formato nativo del checkpoint); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix (este) | ~8B | no disponible | sin benchmarks publicados | gemma | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | no disponible | gemma | Hugging Face (modelo oficial de Google) |
| Gemma-4-31B-it (profesor) | ~31B | no disponible | no disponible | gemma | Hugging Face (modelo oficial de Google) |
| Checkpoint final ...-2ep-step968 | ~8B | no disponible | no disponible | gemma | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 424 de 968), no el modelo final; su rendimiento puede ser inferior al del checkpoint final ...-2ep-step968.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas, por lo que no hay evidencia objetiva de mejora frente al base.
- Los tensores de visión y audio no fueron entrenados, por lo que las capacidades multimodales pueden estar degradadas o desalineadas respecto al ajuste de texto.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste con trayectorias sintéticas de un profesor, puede heredar sesgos y errores del profesor Gemma-4-31B-it.
- Sesgos conocidos: no documentados; se esperan los del base Gemma 4 y los del dataset newmix, no descrito en detalle.
- Restricciones de licencia: licencia "gemma", sujeta a los términos de uso de Google Gemma; es necesario revisar las condiciones de uso comercial antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados, lo que indica que es un artefacto de investigación sin validación comunitaria.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito, por lo que no se recomienda asumir estas capacidades en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step424
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo profesor (referenciado en la model card): Gemma-4-31B-it (no se proporciona URL en la información disponible)
- Checkpoint final de la misma ejecución: ...-2ep-step968 (referenciado en la model card; URL no disponible)
