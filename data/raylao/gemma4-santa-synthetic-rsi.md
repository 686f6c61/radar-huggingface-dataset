# raylao/gemma4-santa-synthetic-rsi

## Resumen

Gemma 4 Santa synthetic verifier rejection-sampling RSI es un ajuste fino (fine-tuning) del modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario raylao y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está diseñado específicamente para resolver puzles sintéticos de tipo "register programs" en el contexto de la White Circle Halo Competition, una competición de razonamiento estructurado. No se trata de un modelo de propósito general, sino de una especialización orientada a una tarea concreta de resolución de puzles mediante programas de registro.

El entrenamiento se realizó en dos etapas: primero un ajuste LoRA sobre trayectorias (trajectory SFT) durante 120 pasos con semilla 42, y después un muestreo por rechazo (rejection sampling) con un verificador sobre prompts sintéticos nuevos, seguido de un segundo entrenamiento LoRA de 24 pasos sobre el modelo fusionado de la etapa 1. El modelo base es un Mixture of Experts (MoE) de 26B parámetros totales con aproximadamente 4B activos, según la nomenclatura A4B del identificador.

La relevancia de este modelo es acotada: demuestra una mejora sustancial en la tasa de resolución de puzles sintéticos respecto al modelo base (de 6/384 a 72/384 en evaluación greedy con semillas 42/43/44), pero no está pensado para uso general, atención al cliente ni generación de código en producción. Es un artefacto de investigación para una competición concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basado en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (aproximadamente 25,8B) |
| Parametros activos | aproximadamente 4B (según nomenclatura A4B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamaño del repositorio | 51,6 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/gemma-4-26B-A4B-it, un transformer de tipo Mixture of Experts con 25,8B parámetros totales y aproximadamente 4B activos por token. La información disponible no detalla la composición del dataset original de Gemma 4 ni los detalles de su preentrenamiento, por lo que esos datos se consideran no disponibles.

El ajuste fino se estructura en dos etapas documentadas en la model card. La etapa 1 consiste en un entrenamiento LoRA de tipo trajectory SFT (supervised fine-tuning sobre trayectorias de resolución) durante 120 pasos con semilla 42. La etapa 2 aplica rejection sampling con un verificador sobre prompts sintéticos nuevos, es decir, se generan soluciones candidatas, se filtran con un verificador automático y se entrena un segundo LoRA de 24 pasos sobre el modelo fusionado de la etapa 1. Este esquema de rejection sampling con verificador es una forma de aprendizaje por refuerzo implícito o RSI (recursive self-improvement) acotado a la tarea de puzles. No se documenta el uso de RLHF, DPO ni datos de preferencias humanas.

La innovación técnica destacable es el pipeline de rejection sampling con verificador sobre puzles sintéticos, que permite mejorar la tasa de resolución sin necesidad de datos etiquetados manualmente. Los resultados reportados en la model card muestran una tasa de resolución greedy en held-out de 6/384 para el modelo base, 60/384 para la etapa 1 y 72/384 para la etapa 2, sobre semillas 42/43/44 con 128 filas cada una.

## Capacidades

- Resolución de puzles sintéticos de tipo register programs, tarea específica para la que fue entrenado.
- Generación de texto y razonamiento multi-paso orientado a la resolución de puzles estructurados.
- Razonamiento con verificación: el pipeline de entrenamiento incorpora un verificador que filtra soluciones, lo que sugiere capacidad de generar candidatos y seleccionar los correctos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni de multi-step reasoning general más allá de la tarea de puzles.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Capacidades especiales: no se documenta thinking mode, visión ni audio.
- Tasa de coincidencia exacta (exact-match rate) reportada como 0, lo que indica que el modelo no reproduce soluciones exactas memorizadas sino que resuelve de forma aproximada o parcial.

## Casos de uso

- Investigación en rejection sampling con verificador: el modelo sirve como caso de estudio de cómo aplicar rejection sampling sobre un modelo MoE para mejorar una tarea de razonamiento estructurado, comparando las tasas de resolución entre etapa 1 y etapa 2.
- Evaluación de técnicas de fine-tuning LoRA en dos etapas: útil para reproducir el pipeline de trajectory SFT seguido de rejection sampling y medir el impacto de cada etapa sobre un held-out controlado.
- Generación de soluciones candidatas para puzles sintéticos: el modelo puede generar múltiples candidatos que un verificador externo filtre, aprovechando su entrenamiento específico en register programs.
- Benchmarking de modelos base frente a ajustados: permite comparar la tasa de resolución del modelo base (6/384) frente al ajustado (72/384) en condiciones controladas de semilla y filas.
- Estudio de especialización estrecha en modelos grandes: útil para analizar cómo un modelo de 25,8B parámetros totales se especializa en una tarea concreta con pocos pasos de entrenamiento (120 + 24).
- Reproducibilidad de experimentos de competición: el modelo documenta semillas, pasos y tamaño de held-out, lo que facilita la replicación en el contexto de la White Circle Halo Competition.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son las tasas de resolución greedy en held-out sobre semillas 42/43/44 con 128 filas cada una (384 filas totales):

| Modelo | Resueltos (greedy, held-out) | Tasa |
|---|---|---|
| google/gemma-4-26B-A4B-it (base) | 6/384 | 1,56% |
| Etapa 1 (LoRA trajectory SFT, 120 pasos) | 60/384 | 15,63% |
| Etapa 2 (rejection sampling + LoRA, 24 pasos) | 72/384 | 18,75% |

La tasa de coincidencia exacta (exact-match rate) se reporta como 0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8B parámetros totales y pesos en safetensors (probablemente bf16/fp16), se requieren aproximadamente 52 GB solo para los pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, alrededor de 26 GB; en 4 bits, alrededor de 13-15 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100 80GB, H100 80GB para inferencia en precisión completa; A100 40GB o RTX 6000 Ada para cuantización 8 bits; RTX 4090 (24 GB) posiblemente viable en cuantización 4 bits, aunque no confirmado.
- ¿Cabe en consumer GPU? En cuantización 4 bits podría caber en GPUs de 24 GB como la RTX 4090 o la RTX 3090, pero no hay confirmación del autor ni pesos cuantizados publicados.
- Opciones de despliegue: al ser un modelo MoE basado en Gemma 4, podría desplegarse con vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF, pero no se documentan opciones de despliegue en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raylao/gemma4-santa-synthetic-rsi | 25,8B | ~4B (no confirmado) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 25,8B | ~4B (no confirmado) | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otras alternativas de la misma categoría (puzles sintéticos o rejection sampling con verificador). La comparación más directa es con el modelo base, que obtiene 6/384 frente a 72/384 del modelo ajustado en la tarea específica.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está entrenado exclusivamente para puzles sintéticos de register programs; su rendimiento en tareas generales no está documentado y probablemente sea inferior al del modelo base.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al derivar de Gemma 4 hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; la tasa de exact-match de 0 sugiere que el modelo no reproduce soluciones exactas y podría generar soluciones plausibles pero incorrectas.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados, lo que impide garantizar su uso en entornos multilingües o con contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-26B-A4B-it puede tener su propia licencia (no disponible en la información) que podría imponer restricciones adicionales.
- Caveat para producción: con 0 descargas y 0 likes, el modelo no ha sido validado por la comunidad; no se recomienda su uso en producción sin una evaluación independiente.
- No se incluyen puzles Santa puntuados ni de práctica; solo puzles sintéticos, lo que limita la generalización a datos reales de la competición.
- Pipeline no disponible en Hugging Face, lo que dificulta su integración directa en frameworks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raylao/gemma4-santa-synthetic-rsi
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
