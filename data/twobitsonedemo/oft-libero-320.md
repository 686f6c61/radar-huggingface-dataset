# TwoBitsOneDemo/oft-libero-320

## Resumen

oft-libero-320 es un checkpoint de un modelo vision-language-action (VLA) para control robótico, desarrollado por TwoBitsOneDemo. Se trata de una versión cuantizada de OpenVLA-OFT (Optimized Fine-Tuning), concretamente del checkpoint `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, que a su vez deriva de OpenVLA-7B. El modelo predice acciones de un brazo robótico a partir de observaciones visuales e instrucciones en lenguaje natural, y está evaluado sobre el benchmark LIBERO de manipulación.

La innovación principal es la compresión agresiva: pesos en 2 bits (w2) y activaciones de entrada en 4 bits (a4) aplicados a 224 proyecciones del bloque de lenguaje, manteniendo los 32 bloques de lenguaje completos, los tensores compartidos y la cabeza de acción. El paquete ocupa 4,5 GB e incluye procesador y tokenizador. Según el autor, las tres etapas de entrenamiento usaron 320 observaciones cada una, de ahí el sufijo "320".

Es relevante para quienes investigan despliegue de VLA en hardware con recursos limitados: demuestra que es posible cuantizar severamente un modelo de 7B orientado a robótica y conservar un rendimiento razonable en simulación (74,67% de episodios exitosos en LIBERO). La información disponible es escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer; derivada de OpenVLA-7B con fine-tuning OFT; cuantización w2a4 en 224 proyecciones del bloque de lenguaje |
| Parametros totales | no disponible (modelo base de 7B; el checkpoint cuantizado ocupa 4,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos 2 bits (w2), activaciones de entrada 4 bits (a4) en 224 proyecciones de lenguaje |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 2 Community License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (bundle empaquetado con procesador y tokenizador) |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre OpenVLA-7B, que combina un codificador visual con un backbone de lenguaje de 7B y una cabeza de acción que emite comandos motores discretizados. La variante OFT (Optimized Fine-Tuning) introduce mejoras de eficiencia en el ajuste fino respecto al OpenVLA original. En este checkpoint, 224 proyecciones del bloque de lenguaje se han cuantizado a 2 bits en pesos y 4 bits en activaciones de entrada, mientras que se conservan íntegros los 32 bloques de lenguaje, los tensores compartidos y la cabeza de acción.

El autor indica que las tres etapas de entrenamiento utilizaron 320 observaciones cada una. No se detalla la composición del dataset, el número de tokens ni si hubo RLHF o DPO; al ser un fine-tuning de un modelo base ya entrenado, la información sobre preentrenamiento corresponde al modelo original y no se reproduce aquí. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (vision-language-action).
- Manipulación de objetos en entornos simulados del benchmark LIBERO (suites Spatial, Object, Goal y Long).
- Comprensión de instrucciones en inglés para especificar objetivos de manipulación.
- Integración con el runtime TwoBitsOneDemo para preparación del bundle e inferencia por lotes a partir de ficheros de observación.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, generación de código, matemáticas, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de manipulación en simulación: ejecutar las suites de LIBERO (Spatial, Object, Goal, Long) con el runtime del autor para reproducir el 74,67% de episodios exitosos reportado y comparar variantes de cuantización.
- Investigación en cuantización extrema de VLA: usar el checkpoint como referencia para estudiar el impacto de w2a4 en 224 proyecciones sobre la precisión de políticas robóticas, dado que el autor publica resultados por suite.
- Despliegue en hardware con memoria limitada: el paquete de 4,5 GB permite cargar la política en GPUs de gama media donde un VLA de 7B en precisión completa no cabría, facilitando prototipos de laboratorio.
- Reproducción de experimentos académicos: el repositorio incluye SHA256SUMS, manifiesto de artefactos y fichero de resultados por episodio, lo que permite verificar la integridad y auditar las métricas.
- Base para fine-tuning posterior: al conservar los 32 bloques de lenguaje y la cabeza de acción, puede servir como punto de partida para ajustar la política a nuevas tareas de manipulación con pocas observaciones.
- Docencia y divulgación sobre VLA: el flujo de descarga, preparación e inferencia documentado en el repositorio permite montar prácticas reproducibles sobre control robótico con modelos de lenguaje.

## Benchmarks y rendimiento

Resultados de evaluación en LIBERO reportados por el autor (episodios exitosos sobre 150 por suite):

| Suite | Episodios exitosos | Tasa |
|---|---|---|
| Spatial | 125/150 | 83,33% |
| Object | 120/150 | 80,00% |
| Goal | 83/150 | 55,33% |
| Long | 120/150 | 80,00% |
| Total | 448/600 | 74,67% |

No se han publicado en la información disponible comparaciones directas con otros modelos ni resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete de pesos ocupa 4,5 GB, por lo que se requiere al menos esa cantidad más el overhead del runtime, el codificador visual y la cabeza de acción.
- GPU recomendadas: no especificadas por el autor; por el tamaño del bundle, cabría en GPUs consumer con 8-12 GB de VRAM, aunque no se confirma en la documentación disponible.
- Despliegue: runtime propio TwoBitsOneDemo (scripts `prepare_model.py` e `infer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-320 (este) | base 7B, cuantizado w2a4 | no disponible | 448/600 (74,67%) | Llama 2 Community | Hugging Face |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| OpenVLA-7B | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; las instrucciones en otros idiomas no están cubiertas.
- El rendimiento es desigual entre suites: la suite Goal cae al 55,33%, frente al 83,33% de Spatial, lo que sugiere fragilidad en objetivos de largo horizonte.
- Los resultados provienen de evaluación en simulación registrada; no hay evidencia de transferencia a robots reales.
- La cuantización w2a4 puede degradar la precisión de la política respecto al modelo base; no se publica comparación directa con el checkpoint sin cuantizar.
- Licencia Llama 2 Community: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse el aviso de atribución y los avisos de terceros incluidos en el repositorio.
- El modelo base es un fine-tuning de OpenVLA-7B; hereda sus sesgos y limitaciones, no documentados en esta ficha.
- Riesgo de alucinación en la interpretación de instrucciones ambiguas, no cuantificado por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-320
- Paper: https://arxiv.org/abs/2611.41603
- Código e instalación: https://github.com/Qiuxu00/TwoBitsOneDemo
- Guía de inferencia y benchmark: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-320/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
