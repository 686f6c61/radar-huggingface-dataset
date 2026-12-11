# rdji20/Llama-3-8B-Expectation

## Resumen

Llama-3-8B-Expectation es un release de investigación exploratorio construido sobre Meta-Llama-3-8B-Instruct. No es un modelo nuevo ni un fine-tuning convencional: el autor (rdji20) entrena únicamente dos filas de la matriz de embeddings de entrada y las mismas dos filas de la matriz de salida (16.384 números en total, 64 KB), dejando el resto del modelo congelado. El objetivo es que el modelo genere, tras cada respuesta, una predicción oculta del siguiente mensaje del usuario, delimitada por los tokens especiales `<user_synthetic>` (id 128100) y `</user_synthetic>` (id 128101).

El problema que aborda es la simulación de usuarios en conversaciones multi-turno: en lugar de que un LLM continúe el diálogo como usuario sin más, se le enseña a anticipar la intención del interlocutor humano. La técnica sigue el enfoque de Minnow (Wang, Jiang, Linzen y Lake, 2025), que consiste en aprender tokens nuevos manteniendo el modelo base congelado. El repositorio solo contiene esas filas y un script cargador; los pesos completos se descargan del repositorio de Meta.

Es relevante ahora como prueba de concepto de bajo coste (6,4 horas en una A40) para investigación sobre anticipación de intenciones en diálogo, no como componente de producción. La arquitectura subyacente es la de Llama 3 8B (transformer decoder-only, 8.000 millones de parámetros, contexto de 8.192 tokens según la especificación de Llama 3), aunque el autor no detalla estas cifras en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct, congelado) con dos filas de embedding entrenadas |
| Parámetros totales | ~8.000 millones (modelo base); 16.384 valores entrenados (dos filas de 4.096 en input y dos en output) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Llama 3 8B) |
| Tipos de cuantización | no disponible (los pesos entrenados son bf16; el modelo base admite las cuantizaciones habituales de Llama 3) |
| Idiomas soportados | inglés (entrenado y evaluado solo en inglés; WildChat-1M en inglés) |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (64 KB de filas entrenadas) + script `expectation.py` cargador; requiere descargar el modelo base de Meta |
| Tokens especiales | `<user_synthetic>` = 128100, `</user_synthetic>` = 128101 (reutilizan slots reservados de Llama 3) |
| Memoria en inferencia | ~16 GB en bf16 para los ~8B parámetros |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B Instruct sin modificar: transformer decoder-only con atención causal estándar. La innovación no está en la arquitectura sino en el procedimiento de entrenamiento: se congelan todos los pesos y solo se actualizan las filas correspondientes a dos tokens especiales nuevos en la tabla de embeddings de entrada y en la capa de salida (proyección al vocabulario). Las filas se inicializan con la media de los embeddings existentes, siguiendo el método de Minnow et al. (2025).

Los datos provienen de WildChat-1M (conversaciones en inglés), dividido por usuario para evitar fuga entre train y test. Cada ejemplo es una conversación hasta una respuesta del asistente, seguida del mensaje real del usuario como objetivo. Se usaron 33.856 ejemplos de entrenamiento, 1 época, batch de 8, learning rate 1e-3, 4.232 pasos, en una RunPod A40 durante 6,4 horas. La función de pérdida es la de next-token estándar aplicada sobre `<user_synthetic>`, el mensaje del usuario, `</user_synthetic>` y `<|eot_id|>`. El formato de conversación es el chat de Llama 3 sin mensaje de sistema, terminando con la respuesta del asistente abierta (sin `<|eot_id|>` final).

## Capacidades

- Generación de una predicción del siguiente mensaje del usuario tras cada respuesta del asistente, delimitada por los tokens `<user_synthetic>` y `</user_synthetic>`.
- Anticipación de intención del usuario en conversaciones multi-turno (medida con juez LLM y evaluación humana).
- Inferencia greedy (`sample=False`) y muestreo (`sample=True`) de la predicción.
- Reutiliza todas las capacidades del modelo base Llama 3 8B Instruct (generación de texto, razonamiento, código) para producir la respuesta previa, aunque el release se centra en la predicción del turno del usuario.
- No se documenta soporte de tool calling, agentes, visión ni audio específico para este release.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Investigación sobre simulación de usuarios: generar respuestas plausibles de un usuario sintético para evaluar sistemas de diálogo o entrenar agentes conversacionales, usando la predicción como aproximación al siguiente turno humano.
- Evaluación de asistentes conversacionales: comparar la predicción del modelo con la respuesta real del usuario para medir si el asistente anticipa correctamente la intención y detectar desalineaciones.
- Generación de datos sintéticos de diálogo: producir turnos de usuario de bajo coste para aumentar datasets de entrenamiento, con la cautela de que el 45% de las predicciones repiten el mensaje anterior.
- Estudio de anticipación de intenciones: analizar la sorpresa del modelo ante la respuesta real como señal (aunque la model card indica que el modelo base sin entrenar muestra una separación similar).
- Prototipado de sistemas de "usuario simulado" en pipelines de RLHF o evaluación automática, donde se necesita un interlocutor que reaccione de forma plausible.
- Docencia y experimentación con técnicas de entrenamiento de tokens especiales con modelo congelado (método Minnow), sirviendo como ejemplo reproducible de bajo coste.

## Benchmarks y rendimiento

Resultados sobre 140 conversaciones de test reservadas (20 en cada una de 7 categorías de continuación del usuario). Comparación con el modelo original sin entrenar y con la estrategia de copiar el mensaje anterior del usuario:

| Medida | Este modelo | Modelo original | Copiar mensaje anterior |
|---|---|---|---|
| Solapamiento de palabras (F1) | 0,32 | 0,16 | 0,36 |
| BERTScore (reescalado) | 0,24 | 0,01 | 0,29 |
| Juez LLM, escala de intención 0–3 (140 ejemplos) | 1,64 | 0,98 | 1,53 |
| Valoración humana, misma escala (50 ejemplos, un evaluador) | 1,52 | 1,04 | 1,76 |

Observaciones de la model card: los tokens enseñan anticipación (mejoran al modelo sin entrenar en todas las medidas), pero la anticipación es modesta (53% de las predicciones valoradas como al menos parcialmente anticipatorias por el juez, 42% por el humano). Frente a copiar el mensaje anterior es un empate: mejor cuando el usuario cambia de tema o hace seguimiento, peor cuando repite o reformula. El modelo abre el token de expectativa tras cada respuesta y lo cierra en el 82% de los casos.

## Requisitos de hardware

- VRAM estimada: ~16 GB en bf16 para los ~8B parámetros del modelo base.
- GPU recomendadas: A40 (usada en entrenamiento), A100, H100 para inferencia cómoda; RTX 4090 (24 GB) suficiente en bf16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB o menos requiere cuantización del modelo base.
- Opciones de despliegue: el release proporciona un script Python (`expectation.py`) con `load` y `anticipate` basado en transformers y safetensors; el modelo base puede servirse con vLLM, TGI o llama.cpp, pero la lógica de los tokens especiales requiere el cargador del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia, el propio release se compara contra el modelo base sin entrenar y contra la estrategia de copiar el mensaje anterior, pero no contra otros modelos de simulación de usuarios.

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Llama-3-8B-Expectation | ~8B (16.384 valores entrenados) | no disponible | Tokens especiales para predecir el siguiente turno del usuario | Llama 3 Community License |
| Meta-Llama-3-8B-Instruct | ~8B | no disponible en la ficha | Modelo base de chat | Llama 3 Community License |
| Alternativas de simulación de usuarios | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: entrenado y evaluado con WildChat-1M en inglés; no se garantiza comportamiento en otros idiomas.
- Las predicciones a menudo repiten el mensaje anterior del usuario (45% de los casos), lo que limita su utilidad como usuario sintético cuando el usuario repite o reformula.
- Evaluación pequeña: 140 ejemplos de test y valoraciones humanas de 50 ejemplos por un único evaluador; los resultados tienen alta varianza.
- La anticipación es modesta: aproximadamente la mitad de las predicciones se consideran al menos parcialmente anticipatorias.
- No está destinado a tomar decisiones sobre usuarios reales; es un release de investigación exploratorio, no un producto.
- Requiere aceptar la licencia de Meta Llama 3 y descargar el modelo base; el uso comercial está sujeto a la Acceptable Use Policy de Meta.
- Riesgo de alucinación inherente al modelo base; las predicciones del siguiente turno pueden ser plausibles pero incorrectas.
- La sorpresa ante la respuesta real no añade señal significativa frente al modelo sin entrenar según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/rdji20/Llama-3-8B-Expectation
- Repositorio con métodos y resultados completos: https://github.com/rdji20/synthetic-user-llm
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Referencia del método (Minnow, Wang, Jiang, Linzen y Lake, 2025): no disponible enlace directo en la información proporcionada.
