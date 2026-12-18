# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step666

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step666 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por thkim0305-SNU como parte de una línea de trabajo de "safety tuning" con razonamiento autogenerado al estilo ThinkSafe (variante del articulo arXiv 2601.23143). El objetivo es dotar a un modelo base de 4B de parametros de comportamientos de seguridad y razonamiento explicito mediante trayectorias generadas por el propio modelo y filtradas por un juez GRPO (Qwen3.8-27B) que solo conserva las respuestas con puntuacion maxima (score 1).

El checkpoint corresponde a la actualizacion 666 de 999 (epoca 2 de 3), por lo que no es el modelo final: el autor indica que el checkpoint definitivo es el sufijo `-3ep-step999`. Se trata de un checkpoint de investigacion, no de un modelo listo para produccion, y su relevancia radica en documentar la receta de SFT con datos autogenerados y filtrado por juez para estudiar el efecto en seguridad y razonamiento en modelos de 4B.

El modelo tiene 4.659.865.088 parametros segun los metadatos del Hub, un tamano de repositorio de 9,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas no disponibles) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de ~4,66B de parametros. Sobre esa base se aplica un SFT con trayectorias autogeneradas por el propio modelo usando el prompt de sistema del profesor ("generation v2 + Model Spec v2"), con 4 muestras por prompt y un conjunto de prompts "newmix" que incluye prompts benignos. Las trayectorias se conservan solo cuando el juez GRPO (Qwen3.8-27B) asigna una puntuacion de 1 (argmax score 1), lo que da un total de 42.510 ejemplos de entrenamiento.

La receta de optimizacion es: learning rate 1e-5 con decaimiento coseno hasta 2e-6, 999 actualizaciones totales (warmup de 100), batch global de 128 y 3 epocas, con la perdida calculada sobre el razonamiento y la respuesta. El entrenamiento se realizo con el framework slime sobre Megatron. Este checkpoint concreto corresponde a la iteracion 665 de Megatron (actualizacion 666, epoca 2 de 3). El autor no proporciona datos sobre volumen de tokens de entrenamiento, composicion exacta del dataset ni procesos de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento explicito: el entrenamiento incluye perdida sobre la parte de razonamiento, por lo que el modelo produce cadenas de razonamiento antes de la respuesta (etiquetas think, segun la nomenclatura habitual de la familia Qwen).
- Comportamiento orientado a seguridad: el filtrado por juez de seguridad busca alinear las respuestas hacia trayectorias consideradas seguras.
- Ajuste fino sobre Qwen3.5-4B-Base: hereda las capacidades del modelo base (generacion, comprension de instrucciones, codigo y matematicas basicas), aunque la model card no las detalla.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion en safety tuning: el checkpoint sirve para reproducir y analizar la receta ThinkSafe de SFT con trayectorias autogeneradas y filtrado por juez GRPO, comparando el efecto de la epoca 2 frente al checkpoint final `-3ep-step999`.
- Evaluacion de alineacion en modelos de 4B: permite medir como cambia la tasa de respuestas seguras y la calidad del razonamiento en un modelo pequeno tras 42.510 ejemplos filtrados, usando el juez Qwen3.8-27B como referencia.
- Experimentos de destilacion de razonamiento: al entrenarse con perdida sobre razonamiento y respuesta, es util para estudiar si un modelo de 4B puede internalizar cadenas de razonamiento generadas por si mismo con un prompt de sistema de profesor.
- Base para ablaciones de hiperparametros: la nomenclatura del checkpoint (lr 1e-5, 3 epocas, argmax score 1, newmix) facilita comparar frente a variantes con otros learning rates, filtros o mezclas de prompts.
- Analisis de sesgos y riesgos en modelos pequenos: permite auditar si el filtrado por juez introduce sesgos de estilo o contenido en las respuestas de seguridad.
- Prototipado offline de asistentes con rechazo de peticiones inseguras: en entornos de laboratorio, puede probarse como base para clasificar o responder a solicitudes sensibles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9,3 GB solo para pesos (4,66B x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda 12-16 GB para contexto moderado.
- En cuantizacion de 8 bits: ~4,7 GB de pesos; en 4 bits: ~2,3-2,5 GB de pesos (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4080 o superiores para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: Hugging Face transformers (formato indicado por el autor); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta familia en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-...-step666 | ~4,66B | no disponible | Apache 2.0 | Hugging Face (checkpoint intermedio) | SFT de seguridad con trayectorias autogeneradas y juez GRPO |
| Qwen/Qwen3.5-4B-Base | ~4,66B | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face | Modelo base sin ajuste de seguridad |
| Checkpoint final `-3ep-step999` del mismo autor | ~4,66B | no disponible | Apache 2.0 | Hugging Face (referenciado en la model card) | Version final de 3 epocas; deberia preferirse frente a este checkpoint intermedio |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 666 de 999 (epoca 2 de 3); el autor indica que el checkpoint final es `-3ep-step999`, por lo que este no representa el resultado completo del entrenamiento.
- Checkpoint de investigacion: no esta validado para uso en produccion ni se han publicado evaluaciones de seguridad o calidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 4B, cabe esperar tasas de error superiores a modelos mayores.
- Sesgos conocidos: no documentados; el filtrado por un juez unico (Qwen3.8-27B) puede introducir sesgos del juez en las respuestas conservadas.
- Idiomas y contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base impone sus propios terminos que deben verificarse.
- Formato: solo se confirma compatibilidad con Hugging Face transformers; no hay conversiones oficiales a GGUF ni cuantizaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step666
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Articulo de referencia citado en la model card: arXiv 2601.23143 (variante ThinkSafe)
- Checkpoint final referenciado: sufijo `-3ep-step999` del mismo autor (no se proporciona URL directa)
- Repositorio de entrenamiento slime/Megatron: no disponible en la informacion proporcionada
