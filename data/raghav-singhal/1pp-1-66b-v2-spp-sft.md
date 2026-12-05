# Raghav-Singhal/1pp-1.66b-v2-spp-sft

## Resumen

1pp-1.66b-v2-spp-sft es un modelo de lenguaje de 1.661 millones de parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio EPFL DLAB. Se trata de la variante SPP{T0} de la escalera de escalado 1PP, un artefacto de investigación que reproduce el baseline del paper SPP sobre el corpus crudo de 1PP (documentos DCLM-edu originales), seguido de un ajuste fino supervisado (SFT) sobre conversaciones.

El modelo parte de un transformer decoder de estilo Llama con 24 capas, dimensión oculta 2.048, FFN de 8.192 con SwiGLU y atención con 16 cabezas y 4 cabezas KV, entrenado sobre 31.777 pasos (66,64B posiciones de token) con enmascaramiento de atención entre documentos. La innovación central es la inserción de reflexiones en primera persona generadas por un modelo de reflexión SPP{T0} dentro de los documentos de entrenamiento, marcadas con el token `<assistant>` (id 49153), con una máscara de atención que impide que el texto posterior a la reflexión la vea.

Es relevante ahora como referencia reproducible para estudiar cómo la aumentación de datos con reflexiones en primera persona afecta al entrenamiento y al SFT, no como asistente de propósito general. El autor lo declara explícitamente: es un artefacto de investigación, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.048, FFN 8.192 SwiGLU, 16 cabezas / 4 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 1.661.052.928 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder causal denso de 24 capas con atención multi-cabeza agrupada (16 cabezas de consulta, 4 de clave/valor, dimensión de cabeza 128), normalización RMSNorm, activación SwiGLU en la FFN y RoPE con base 10.000. El vocabulario es el de SmolLM2 (49.152 tokens) más dos tokens añadidos: `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153); `<|endoftext|>` actúa como token de fin de documento. La secuencia máxima es de 4.096 tokens.

El preentrenamiento cubre 31.777 pasos sobre el flujo alineado por pasos del modelo crudo (66,64B posiciones de token), con batch global de 512 × 4.096 tokens y enmascaramiento de atención entre documentos. El optimizador es Muon (escalado por forma, LR matricial 0,005) combinado con Adam para el resto de parámetros (LR 1,7e-3 en embeddings y capa de salida, 3e-3 en normas), warmup de 2.000 pasos, decaimiento lineal en los últimos 3.177 pasos hasta 1/100, weight decay 0,1, init std 0,0089 y precisión bf16. La condición SPP{T0} inserta reflexiones en primera persona (máximo 256 tokens) en 7.738.994 documentos (todos los marcados por un clasificador de seguridad gte más un número igual de no marcados), con el marcador `<assistant>` precediendo cada reflexión; el modelo se entrena sobre los tokens de la reflexión pero no sobre el marcador, y el texto posterior no puede atender a la reflexión. El SFT se realizó durante una época sobre una mezcla de 400k conversaciones (98,5k multiturno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`), con la misma pila (Megatron, Muon, sin turno de sistema, pérdida solo en turnos del asistente), LR matricial 0,002, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat específico (marcador `<assistant>` al inicio de cada turno del asistente, sin turno de sistema).
- Generación de reflexiones en primera persona: al añadir `<assistant>` tras el texto de un documento, el modelo escribe una reflexión; no hay token que marque el final de la reflexión.
- Razonamiento multi-turno dentro del contexto de 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la conversación.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre aumentación de datos: reproducir y analizar el efecto de las reflexiones en primera persona (condición SPP{T0}) frente al modelo crudo `1pp-1.7b-raw-base`, usando las pérdidas de validación publicadas como referencia.
- Estudio de máscaras de atención: evaluar cómo el enmascaramiento que impide al texto posterior atender a la reflexión afecta a la perplejidad y a la coherencia del modelo en documentos largos.
- Baseline de comparación en la escalera 1PP: servir como punto de referencia SFT para experimentos de escalado con otras condiciones (Filtered, raw) dentro de la misma colección.
- Evaluación de recetas de SFT: el modelo comparte receta y conversaciones con los modelos SFT de la escalera raw y 1PP, lo que permite aislar el efecto del preentrenamiento con reflexiones.
- Análisis de formato de chat no estándar: útil para estudiar el impacto del marcador `<assistant>` frente a ChatML en el rendimiento conversacional.
- Docencia y experimentación académica: modelo pequeño (1,66B) que cabe en GPU de consumo y permite reproducir experimentos de preentrenamiento con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación.

| Conjunto | Pérdida (por token) |
|---|---|
| Texto de documento | 2,395 |
| Texto del asistente | 2,472 |
| Texto del usuario | 2,531 |

Pérdida SFT en held-out (tokens del asistente, 1.998 conversaciones): 1,928. Verificación de pesos HF frente a Megatron: pérdida HF 1,9242 frente a referencia Megatron 1,9281 (diferencia absoluta 0,0038).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- En cuantización de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (no se publican cuantizaciones oficiales, pero el tamaño lo permite con herramientas estándar).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o RTX 4090 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs con 8 GB en cuantización de 8 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM, TGI (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se convierte a GGUF (no publicado oficialmente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-1.66b-v2-spp-sft | 1,66B | 4.096 | Apache 2.0 | Hugging Face | Baseline SPP{T0} con SFT; solo inglés |
| 1pp-1.7b-raw-base | ~1,7B | 4.096 | No disponible | Hugging Face | Modelo crudo de referencia de la misma escalera, sin reflexiones SPP |
| SmolLM2-1.7B | 1,7B | 8.192 (según model card pública) | Apache 2.0 | Hugging Face | Vocabulario compartido; asistente generalista con benchmarks publicados |

La comparación con SmolLM2-1.7B es pertinente por compartir tokenizer y tamaño, pero no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente no apto como asistente de propósito general.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto limitado a 4.096 tokens, insuficiente para documentos o conversaciones largas.
- El formato de chat es no estándar (marcador `<assistant>` sin salto de línea y sin turno de sistema); usar ChatML produce resultados fuera de distribución.
- La atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la vea, algo que el entrenamiento nunca hizo; esto puede degradar la coherencia en documentos con reflexiones.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de veracidad ni de seguridad.
- Sesgos conocidos: no documentados; el corpus DCLM-edu y la mezcla SFT pueden introducir sesgos no evaluados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.
- Sin benchmarks publicados (MMLU, HumanEval, GSM8K u otros), lo que impide comparar su calidad frente a alternativas.
- El clasificador de seguridad que marcó el 4,6% de los documentos no garantiza la ausencia de contenido dañino en el corpus restante.

## Enlaces

- Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1.66b-v2-spp-sft
- Modelo crudo de referencia: https://huggingface.co/Raghav-Singhal/1pp-1.7b-raw-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (wandb): https://wandb.ai/raghav_singhal/1pp-training
- Logs de SFT (wandb): https://wandb.ai/raghav_singhal/1pp-sft
