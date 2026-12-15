# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step333

## Resumen

Checkpoint de investigación de ajuste fino supervisado (SFT) sobre Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de un baseline de "ThinkSafe-style" en el que el modelo se entrena con trayectorias generadas por sí mismo, filtradas por un juez GRPO (Qwen3.8-27B) que solo conserva los ejemplos puntuados con 1. El objetivo es mejorar el comportamiento de seguridad y el razonamiento en modelos de 4B sin depender de datos anotados manualmente.

Con 4.659.865.088 parámetros (aproximadamente 4,66B) y licencia Apache 2.0, el checkpoint corresponde a la actualización 333 del entrenamiento (época 1, iteración Megatron 332), tras 42.510 ejemplos con batch global 128, learning rate 1e-5 con decaimiento coseno hasta 2e-6 y 2 épocas planificadas. Es un artefacto de investigación, no un modelo listo para producción, y no cuenta con descargas ni likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer denso de ~4,66B parámetros. El entrenamiento consiste en un SFT estilo ThinkSafe (variante del arXiv 2601.23143) donde el propio modelo genera trayectorias con el system prompt del profesor (generation v2 + Model Spec v2), cuatro por prompt, sobre un conjunto "newmix" que incluye prompts benignos. Solo se conservan las trayectorias en las que el juez GRPO argmax (Qwen3.8-27B) otorgó puntuación 1, resultando en 42.510 ejemplos de entrenamiento.

La optimización se realizó con el framework slime sobre Megatron, con learning rate 1e-5 con decaimiento coseno hasta 2e-6, batch global de 128, 2 épocas (666 actualizaciones) y pérdida calculada sobre el razonamiento y la respuesta. Este checkpoint concreto es la actualización 333 (época 1, iteración Megatron 332). No se especifican detalles sobre datos de RLHF/DPO adicionales ni sobre innovaciones arquitectónicas propias.

## Capacidades

- Generación de texto y razonamiento con modo "think" (etiquetas think), dado que la pérdida incluye las secuencias de razonamiento.
- Ajuste orientado a seguridad: el filtrado por juez GRPO busca reforzar respuestas seguras frente a prompts dañinos.
- Manejo de prompts benignos y potencialmente dañinos (el dataset "newmix" incluye ambos).
- Capacidades heredadas de Qwen3.5-4B-Base: generación de código, matemáticas y multilingüismo (no verificadas específicamente en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de LLM: el checkpoint sirve como baseline reproducible para comparar técnicas de safety tuning con datos auto-generados frente a SFT supervisado tradicional.
- Evaluación de jueces automáticos: permite estudiar la fiabilidad de un juez GRPO (Qwen3.8-27B) como filtro de trayectorias en pipelines de datos sintéticos.
- Experimentos de ablación sobre learning rate y épocas: al ser un checkpoint intermedio (step 333 de 666), facilita analizar la evolución del comportamiento de seguridad durante el entrenamiento.
- Generación de datos sintéticos de seguridad: el modelo puede usarse para producir trayectorias de razonamiento seguras que alimenten otros pipelines de SFT.
- Prototipado en entornos de investigación con GPU consumer: con ~4,66B parámetros y pesos safetensors de 9,3 GB (FP16/BF16), es desplegable en GPUs de 24 GB en cuantización de 8 bits o inferior.
- Estudio de taxonomía de fallos: al combinar prompts benignos y dañinos, permite analizar tasas de rechazo y falsos positivos en respuestas de seguridad.
- Base para ajuste posterior: puede servir como punto de partida para RLHF/DPO o para ajustes específicos de dominio una vez validado su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,3 GB en BF16/FP16 (tamaño del repo en safetensors); ~4,7 GB en cuantización de 8 bits; ~2,5-3 GB en cuantización de 4 bits (estimación basada en el número de parámetros, no en mediciones publicadas).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para entrenamiento o inferencia en BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en BF16.
- GPU consumer: cabe en GPUs de 24 GB (RTX 4090, 3090) en BF16; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requiere cuantización de 8 bits; en 12 GB (RTX 3060 12GB, 4070) requiere cuantización de 4 bits.
- Opciones de despliegue: Hugging Face transformers (formato declarado en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque son compatibles en principio con arquitecturas Qwen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step333) | ~4,66B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigación, step 333/666 |
| Qwen/Qwen3.5-4B-Base | ~4,66B | No disponible | Apache 2.0 (según modelo base) | Hugging Face | Modelo base sin ajuste de seguridad |
| Qwen3.8-27B (juez GRPO) | ~27B | No disponible | No disponible | No disponible | Usado como juez en el pipeline, no como alternativa directa |
| Otros modelos de 4B con safety tuning | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (step 333 de 666), no un modelo final ni validado para producción.
- No se han publicado benchmarks de seguridad, utilidad ni capacidades, por lo que su rendimiento real es desconocido.
- El filtrado de datos depende de un juez automático (Qwen3.8-27B); los sesgos o errores del juez se propagan al modelo entrenado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, es esperable un riesgo mayor que en modelos de mayor tamaño.
- Idiomas soportados no especificados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no especificada; no se garantiza el manejo de contextos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el estado de investigación y la ausencia de evaluaciones desaconsejan su uso en producción sin validación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El nombre del checkpoint incluye hiperparámetros (lr, épocas, step) que deben considerarse al reproducir o comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step333
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper de referencia citado en la model card: arXiv 2601.23143 (variante ThinkSafe)
