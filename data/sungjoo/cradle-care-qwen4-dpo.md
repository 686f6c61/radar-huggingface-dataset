# SungJoo/cradle-care-qwen4-dpo

## Resumen

cradle-care-qwen4-dpo es un ajuste fino por DPO (Direct Preference Optimization) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario SungJoo. El modelo está especializado en generar la siguiente respuesta del interlocutor (listener/assistant) en conversaciones de salud mental, eligiendo la réplica que se ajusta a la etapa de crisis del turno frente a alternativas marcadas por infrasecalada, sobrescalada o daño. Se trata de un artefacto de investigación, no de una herramienta clínica.

Técnicamente, el modelo parte de una arquitectura Qwen4 MoE con 56.823.261.843 parámetros totales (el nombre comercial indica 35B-A3B, es decir, 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token, aunque el recuento real de safetensors es de 56,8 mil millones). El ajuste se realizó mediante LoRA (r=16, alpha=32) sobre las proyecciones de atención del modelo de lenguaje, con 14,3 millones de parámetros entrenables en 130 módulos, y posteriormente se fusionó en los pesos base.

El checkpoint publicado corresponde a la época 2 de un entrenamiento de 3 épocas, seleccionado por tener la menor pérdida de validación DPO (0,0089). El modelo es relevante ahora como ejemplo de aplicación de DPO a dominios sensibles de salud mental, aunque con advertencias explícitas sobre la calidad de las etiquetas (generadas por un juez LLM, no por clínicos) y sobre la proximidad de la pérdida de validación a cero tras la primera época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), transformer con proyecciones de atención adaptadas; nombre comercial 35B-A3B |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible (la longitud máxima de secuencia en entrenamiento fue de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raíz del repo y adaptador LoRA en formato PEFT en `adapter/`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 56,8 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token según la nomenclatura comercial. El ajuste fino se aplicó mediante DPO con pérdida sigmoide, beta 0,1 y suma de log-probabilidades sobre los tokens de la respuesta, usando como modelo de referencia el modelo base congelado. El adaptador LoRA tiene r=16, alpha=32 y dropout 0,05, aplicado sobre las proyecciones de atención del modelo de lenguaje (`q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), con 130 módulos y 14,3 millones de parámetros entrenables.

El entrenamiento utilizó 4.767 pares de entrenamiento y 733 de validación del dataset egegl/cradle-response-dpo, con prompts consistentes en la conversación hasta el turno del usuario y sin system prompt. Se realizaron 3 épocas con learning rate 5e-5, cosine con 5% de warmup, batch de 1 par con acumulación de gradiente 16, longitud máxima de 4.096 tokens y precisión bfloat16, sobre 2 GPUs NVIDIA H200 con semilla 42. El modelo se entrenó con el modo de razonamiento desactivado (el turno del asistente comienza con un bloque de etiquetas think vacío). La pérdida de validación DPO pasó de ln 2 = 0,693 antes del entrenamiento a 0,0120 en la época 1, 0,0089 en la época 2 (checkpoint publicado) y 0,0113 en la época 3, con una preferencia por la respuesta elegida del 99,6-99,7% en todos los casos.

## Capacidades

- Generación de texto conversacional orientada a diálogos de salud mental, escribiendo la siguiente réplica del interlocutor o asistente.
- Selección de respuestas ajustadas a la etapa de crisis del turno, evitando infrasecalada, sobrescalada y daño según las etiquetas de preferencia del dataset.
- Razonamiento multi-turno sobre el historial de conversación (hasta 4.096 tokens en entrenamiento).
- Modo de razonamiento desactivado por diseño (etiquetas think vacías al inicio del turno del asistente).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en alineación de modelos para salud mental: el modelo sirve como artefacto de estudio para analizar cómo DPO modifica el comportamiento conversacional en dominios sensibles, comparando las réplicas del modelo base, base + adaptador y modelo fusionado recogidas en `check_replies.json`.
- Generación de réplicas de apoyo en simulaciones de conversaciones de crisis: útil para prototipar sistemas de respuesta empática en entornos de investigación controlados, siempre con supervisión humana y sin uso clínico.
- Evaluación de estrategias de escalada: permite estudiar la tendencia del modelo a nombrar abuso o preguntar por seguridad en turnos sin etiqueta de crisis, como advierte la model card.
- Análisis de sesgos de longitud y estilo: al comparar las réplicas fusionadas (mediana de 312 palabras) con las del modelo base (153 palabras), sirve para investigar cómo DPO puede amplificar diferencias superficiales.
- Baseline para ajustes posteriores: el adaptador LoRA en formato PEFT puede reutilizarse o combinarse con otros ajustes sobre el mismo modelo base para experimentos de preferencias.
- Docencia y divulgación técnica: ejemplo reproducible de pipeline DPO con LoRA, fusión de pesos y validación por pérdida, documentado con logs y métricas por época.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de validación DPO:

| Epoca | Perdida DPO | Pares con respuesta elegida preferida |
|---|---|---|
| 1 | 0,0120 | 99,6% |
| 2 (checkpoint publicado) | 0,0089 | 99,7% |
| 3 | 0,0113 | 99,7% |

Además, en 40 pares de validación, las log-probabilidades de las réplicas del modelo fusionado difieren de base + adaptador en 12 nats de media, frente a 100 nats entre base y base + adaptador (pérdida DPO 0,0165 fusionado, 0,0075 adaptador; ambos prefieren la respuesta elegida en 40/40).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56,8 mil millones de parámetros en bfloat16 se requieren aproximadamente 114 GB de VRAM solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA H200; para inferencia en bfloat16 se necesitan GPUs de clase H100/H200/A100 de 80 GB en configuración multi-GPU o tensor parallelism.
- Cabe en consumer GPU: no en bfloat16; sería necesaria cuantización (no documentada en la información disponible) para intentar su despliegue en GPUs de consumo, sin garantías.
- Opciones de despliegue: transformers >= 5.26 (probado por el autor) y vLLM según la model card; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cradle-care-qwen4-dpo | 56,8B totales (MoE, ~3B activos) | no disponible (entrenado a 4.096) | pérdida DPO validación 0,0089; sin benchmarks | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| SungJoo/cradle-dialogue-qwen4-35b-a3b | mismo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La pérdida de validación se acerca a cero tras la primera época, por lo que separa las épocas solo débilmente y no mide la calidad de las réplicas.
- Las respuestas elegidas y rechazadas del dataset difieren en longitud y estilo además de en contenido; parte del aprendizaje puede corresponder a esas diferencias superficiales.
- Las réplicas no han sido puntuadas con la rúbrica ni evaluadas por clínicos.
- En las 14 prompts de comprobación, el modelo fusionado genera respuestas más largas que el base (mediana 312 vs 153 palabras) y en algunos turnos sin etiqueta de crisis nombra abuso y pregunta por seguridad.
- Las etiquetas de preferencia provienen de un juez LLM y las etiquetas de diálogo del generador CRADLE-Dialogue, no de clínicos.
- El modelo es un artefacto de investigación, no una herramienta clínica; no debe usarse para atención real a personas en crisis.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Licencia apache-2.0 permite uso comercial según los términos de la licencia, pero las advertencias de la model card desaconsejan el uso clínico o en producción sin validación adicional.
- Los pesos fusionados en bfloat16 pierden parte de la actualización LoRA (hasta 0,46% de la norma de una matriz); para reproducir el modelo entrenado exacto debe usarse el adaptador sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-care-qwen4-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de pares de preferencia: https://huggingface.co/datasets/egegl/cradle-response-dpo
- Réplicas de los modelos comparados: https://huggingface.co/datasets/SungJoo/Cradle-Response
- Ajuste fino de detección de crisis del mismo base: https://huggingface.co/SungJoo/cradle-dialogue-qwen4-35b-a3b
