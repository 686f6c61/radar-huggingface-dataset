# TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3

## Resumen

Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3 es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base google/gemma-3-1b-it. Lo publica el usuario TravelDistillation como parte de una coleccion de experimentos denominada TRaVeL, centrada en dinamicas de entrenamiento y resultados principales de las preguntas de investigacion RQ1/RQ2 sobre Gemma 3 1B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al modelo base para su uso.

El adaptador se ha afinado sobre el dataset data/preference_pairs_RCAEval_2_gemma-3-1b-it_to_gemma-3-4b-it, un conjunto de pares de preferencia generado a partir de comparaciones entre las salidas de Gemma 3 1B y Gemma 3 4B en tareas de evaluacion tipo RCAEval. El nombre del repositorio indica el uso de una funcion de recompensa con componentes macro y micro, ventaja calculada y temperatura de muestreo 0.3 durante la generacion de pares.

La relevancia de esta publicacion es fundamentalmente experimental: sirve para reproducir y analizar el efecto del DPO con distintas configuraciones de recompensa sobre un modelo pequeno de 1B parametros. No hay model card descriptiva, ni resultados de evaluacion, ni documentacion de uso previsto, por lo que su interes practico en produccion es limitado y su valor es principalmente el de un artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base Gemma 3 1B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 en su variante de 1B parametros ajustada para instrucciones. El entrenamiento utiliza PEFT 0.21.2 con LoRA y DPO implementado en TRL, con un learning rate de 5e-05, batch efectivo de 8 (batch de 1 con 8 pasos de acumulacion de gradiente), scheduler coseno con warmup del 10 por ciento, una sola epoca, semilla 42 y el optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08. El entrenamiento se ejecuto con Transformers 5.19.0, PyTorch 2.13.0+cu132, Datasets 5.1.0 y Tokenizers 0.23.3.

El dataset de preferencias se construyo comparando respuestas de Gemma 3 1B frente a Gemma 3 4B en el contexto de RCAEval, y el nombre del experimento sugiere una senal de recompensa compuesta por metricas macro y micro, con calculo de ventaja y generacion a temperatura 0.3. No se documenta el numero de pares de preferencia, la composicion del dataset ni si hubo etapas adicionales de RLHF o filtrado. Tampoco se especifican innovaciones tecnicas adicionales mas alla del propio esquema DPO con LoRA.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada del modelo base Gemma 3 1B IT.
- Ajuste orientado a preferencias: el DPO busca alinear las respuestas del modelo 1B con las del modelo 4B en el dominio de evaluacion RCAEval.
- Razonamiento y respuesta a instrucciones de complejidad baja o media, limitado por el tamano de 1B parametros del modelo base.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este adaptador.

## Casos de uso

- Reproduccion de experimentos de DPO: cargar el adaptador junto a google/gemma-3-1b-it para replicar el pipeline de entrenamiento con los hiperparametros documentados y comparar variantes de recompensa.
- Investigacion sobre alineacion de modelos pequenos: analizar como el DPO con senal macro/micro afecta al comportamiento de un modelo de 1B frente a las salidas de un modelo mayor de 4B.
- Evaluacion de destilacion de preferencias: estudiar si un modelo de 1B puede aproximarse al comportamiento de un 4B en tareas de evaluacion concretas mediante pares de preferencia.
- Generacion de texto ligera en entornos con recursos limitados: al partir de un modelo de 1B, puede ejecutarse en GPU de consumo, aunque la calidad queda acotada por el tamano.
- Prototipado de pipelines de evaluacion automatica: usar el adaptador como generador de respuestas de referencia en tareas RCAEval dentro de un banco de pruebas.
- Docencia y formacion: ejemplo practico de fine-tuning con LoRA y DPO sobre un modelo abierto, con hiperparametros y versiones de framework documentadas.
- Base para ablaciones: punto de partida para comparar con otras variantes de la misma coleccion TRaVeL (distintas temperaturas, funciones de recompensa o esquemas de ventaja).

## Benchmarks y rendimiento

El model-index del autor declara una entrada con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (repo de 2.2 GB, que incluye pesos del adaptador y posiblemente artefactos de entrenamiento), pero requiere cargar el modelo base Gemma 3 1B. En precision completa (bf16) el modelo base ronda los 2 GB de pesos; con overhead de activaciones y KV cache, el consumo tipico se situa en torno a 4-6 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bf16; RTX 3060/4060, RTX 4090, A100 o H100 son suficientes y en muchos casos sobredimensionadas para 1B.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; con cuantizacion a 4 bits podria caber en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama requeririan conversion a GGUF tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3 | 1B (base) + adaptador LoRA | No disponible | Adaptador DPO sobre Gemma 3 1B IT | Gemma | Hugging Face, 26 descargas |
| google/gemma-3-1b-it | 1B | No disponible en la informacion | Modelo instructivo completo | Gemma | Hugging Face, ampliamente usado |
| google/gemma-3-4b-it | 4B | No disponible en la informacion | Modelo instructivo completo | Gemma | Hugging Face, ampliamente usado |

La comparacion con otras variantes de la coleccion TRaVeL no es posible porque no se proporcionan sus especificaciones. Frente al modelo base y al 4B, este adaptador se distingue unicamente por el ajuste DPO sobre pares de preferencia del dominio RCAEval; no hay datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card sustantiva: no se documentan usos previstos, limitaciones, composicion del dataset ni evaluacion, lo que dificulta validar el modelo.
- Sin resultados de benchmarks: no hay evidencia publicada de mejora frente al modelo base.
- Artefacto de investigacion: el nombre y la nota de variante indican que forma parte de una coleccion experimental; no esta pensado como modelo de produccion.
- Riesgo de alucinacion: inherente a los modelos de 1B parametros y no mitigado de forma documentada.
- Sesgos: no documentados; se heredan los del modelo base Gemma 3 1B IT y los del dataset de preferencias, que no se describe.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se especifica el contexto efectivo tras el ajuste.
- Restricciones de licencia: sujeto a los terminos de la licencia Gemma de Google, que impone condiciones de uso, redistribucion y atribucion; conviene revisarlos antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar google/gemma-3-1b-it y cargarlo con PEFT, lo que anade complejidad de despliegue.
- Fecha de creacion futura en los metadatos (2026-11-23): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo de referencia para los pares de preferencia: https://huggingface.co/google/gemma-3-4b-it
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Paper de DPO: https://arxiv.org/abs/2305.18290
