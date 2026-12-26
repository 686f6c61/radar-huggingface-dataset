# oneiron-dev/platos-probe-consensus-7model-v1

## Resumen

Oneiron Platos Probe Consensus 7model v1 es un artefacto de interpretabilidad mecanística, no un modelo generativo. Lo publica el usuario `oneiron-dev` en Hugging Face y consiste en una sonda lineal ("truth probe") entrenada de forma conjunta sobre las representaciones ocultas de siete modelos abiertos: Qwen2.5 1.5B, Qwen2.5 1.5B Instruct, Qwen2.5 7B, Qwen3 4B Base, Granite 3.1 2B Instruct, SmolLM2 1.7B Instruct y Mistral 7B v0.1. La sonda lee los estados ocultos de un modelo en cuatro profundidades (0,42, 0,50, 0,58 y 0,68) y puntúa si el modelo considera verdadera o falsa una afirmación declarativa en inglés.

El problema que resuelve es la transferencia entre modelos: entrenar una sonda de veracidad requiere normalmente etiquetas verdadero/falso específicas del modelo objetivo. Esta sonda se entrena con los otros modelos y se traslada al modelo evaluado mediante alineamiento de Procrustes calculado sobre 1.024 frases neutras, de modo que el modelo destino no necesita etiquetas propias. En validación leave-one-out sobre los siete modelos, la sonda alcanza 0,779 AUROC en una mezcla de afirmaciones planas y negadas, frente a 0,802 de una sonda entrenada con etiquetas nativas del propio modelo y 0,518 de un control aleatorio.

Es relevante ahora porque reduce el coste de auditar afirmaciones en modelos abiertos de entre 1,5B y 7B parámetros sin necesidad de anotación supervisada por modelo, y porque la versión v3 corrige un fallo crítico de polaridad en negaciones presente en v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre estados ocultos (representaciones de 4 profundidades) con alineamiento de Procrustes; no es un modelo transformer entrenado de cero |
| Parametros totales | No disponible (repo de 0,1 GB; dimensión de proyección reducida r=384) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la sonda consume los 1.024 "public_anchors" de frases neutras y estados ocultos de una sola aserción por inferencia |
| Tipos de cuantizacion | No disponible; artefacto en safetensors de precisión estándar de PyTorch |
| Idiomas soportados | Inglés (afirmaciones declarativas); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`consensus_hub_7model_open_r384.safetensors`), más dos ficheros hub antiguos y un cargador Python (`platos_probe_load`) |

## Arquitectura y entrenamiento

La sonda se construye sobre un hub de proyección compartida: los estados ocultos de cada modelo se extraen en cuatro capas normalizadas (d42, mid50, d58, late68) y se alinean a un espacio común mediante transformaciones de Procrustes ajustadas sobre 1.024 frases neutras anclas. En ese espacio se aplica una proyección de dimensión reducida (r=384) y una cabeza de puntuación en modo `ttpd_2d` que devuelve logits de veracidad; una función adicional (`score_polarity`) estima el signo de polaridad. Para incorporar un octavo modelo basta con ejecutarlo sobre `public_anchors.json`, obtener sus estados ocultos en las cuatro profundidades y ajustar el mapa de Procrustes con `onboard_new_model`, sin etiquetas de verdad.

El entrenamiento emplea conjuntos CounterFact con división disjunta por relación y sujeto ("relation- and subject-disjoint"), alternando afirmaciones planas y negadas, con evaluación leave-one-out (cada modelo se puntúa con la sonda entrenada sobre los otros seis). La versión v3 corrige el fallo de v2 en negaciones con inversión de polaridad: v2 obtenía 0,185 AUROC (12,9 % de exactitud por pares) en negaciones con polaridad invertida, mientras que v3 alcanza 1,000 en ese subconjunto OOD de 40 casos. No se dispone de información sobre volumen total de tokens, composición completa del dataset ni uso de RLHF o DPO, dado que no es un modelo de lenguaje entrenado.

## Capacidades

- Puntuación de veracidad percibida: dado un modelo y una afirmación declarativa en inglés, devuelve un logit de veracidad a partir de sus estados ocultos.
- Estimación de polaridad de la afirmación, útil para separar afirmaciones planas de negaciones.
- Transferencia cross-model sin etiquetas: se aplica a los siete modelos soportados directamente y a un octavo mediante `onboard_new_model` con Procrustes.
- Funciona con representaciones de cuatro profundidades (0,42, 0,50, 0,58, 0,68), lo que permite analizar la localización de la información de veracidad dentro de la red.
- No realiza generación de texto, razonamiento, código, visión ni tool calling.
- Idiomas: únicamente inglés declarativo según la model card; no hay soporte multilingüe documentado.
- Requiere PyTorch y safetensors, más código propio para extraer estados ocultos de los modelos objetivo.
- Detalle operativo: para Qwen2.5, Qwen3, Granite y SmolLM2 hay que anteponer un salto de línea (`\n`) antes de cada afirmación al extraer los estados ocultos porque no añaden token de inicio propio.

## Casos de uso

- Auditoría de modelos abiertos de 1,5B a 7B parámetros: aplicar la sonda a las representaciones ocultas de un modelo ya desplegado para obtener una señal barata de si tiende a considerar verdaderas afirmaciones falsas, sin anotar dataset propio.
- Investigación en interpretabilidad mecanística: estudiar en qué capa (0,42, 0,50, 0,58, 0,68) aparece la separación verdadero/falso y cómo varía entre arquitecturas (Qwen2.5, Qwen3, Granite, SmolLM2, Mistral).
- Selección de modelos para un pipeline de hechos: comparar la puntuación AUROC de la sonda entre candidatos de tamaño similar antes de fijar uno para generación aumentada por recuperación.
- Monitoreo continuo de checkpoints: al publicar un nuevo ajuste fino de un modelo base soportado, recalcular la puntuación de la sonda sobre un conjunto fijo de afirmaciones para detectar degradaciones de calibración de verdad.
- Onboarding de modelos nuevos: usar Procrustes con las 1.024 frases neutras para incorporar un octavo modelo (por ejemplo, variantes Mamba-2 citadas en la release de 15 modelos) y reutilizar la sonda sin reentrenar.
- Investigación sobre negación y polaridad: usar `score_polarity` y las puntuaciones en negaciones con polaridad invertida para estudiar si el modelo trata de forma consistente "X no es Y" frente a "X es Y".
- Base para trabajos de safety: la sonda no está validada para personas ni edición de hechos, pero puede servir como señal auxiliar en experimentos de extracción de conocimiento factual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC leave-one-out, mezcla plana + negada (v3) | 0,779 |
| AUROC sonda nativa con etiquetas propias del modelo | 0,802 |
| AUROC control aleatorio (shuffled) | 0,518 |
| AUROC afirmativas (v3) | 0,800 |
| AUROC negaciones (v3) | 0,770 |
| AUROC OOD de 40 negaciones con polaridad invertida (v3) | 1,000 (frente a 0,185 en v2) |
| AUROC OOD-4 (v3) | 0,937 / 0,911 |
| Resultado por objetivo granit-3.1 y Qwen2.5-1.5B (mezcla) | 0,830 y 0,768, superiores a sus valores nativos 0,797 y 0,749 |
| Dataset | CounterFact con división disjunta por relación y sujeto |
| Objetivos | 7 modelos: Qwen2.5 1.5B, Qwen2.5 1.5B Instruct, Qwen2.5 7B, Qwen3 4B Base, Granite 3.1 2B Instruct, SmolLM2 1.7B Instruct, Mistral 7B v0.1 |

## Requisitos de hardware

- La sonda en sí es mínima: el repositorio ocupa 0,1 GB y la proyección trabaja sobre vectores reducidos a 384 dimensiones, por lo que puede ejecutarse en CPU sin problema.
- El coste real lo marca el modelo del que se extraen los estados ocultos. Para los siete modelos soportados, entre 1,5B y 7B parámetros, se recomienda GPU con al menos 8 GB de VRAM en cuantización de 8 bits o 16 bits para los más pequeños y 16-24 GB para Mistral 7B, Qwen2.5 7B o Qwen3 4B en fp16/bf16.
- GPUs consumer: RTX 4090 (24 GB) cubre con holgura todos los modelos en bf16; RTX 3090/4080 también; RTX 4060 Ti 16 GB sirve para los modelos de hasta 4B en bf16 y para los 7B en cuantización de 8 bits.
- Opciones de despliegue: los modelos base se cargan con Transformers o vLLM para extraer representaciones; el artefacto de la sonda se usa directamente con PyTorch y safetensors mediante el cargador `platos_probe_load`. No aplica llama.cpp ni Ollama para la sonda.
- Latencia y throughput: no disponibles; dependen exclusivamente del modelo del que se extraen los estados y no se publican cifras de la sonda.

## Comparativa con modelos similares

| Aspecto | Platos Probe Consensus 7model v1 | Platos Probe Cross-Paradigm 15model v1 | Sonda entrenada nativa por modelo |
|---|---|---|---|
| Tipo | Sonda de veracidad compartida | Sonda de veracidad compartida (15 modelos, incluye Mamba-2) | Sonda de veracidad específica |
| Cobertura | 7 modelos de 1,5B a 7B | 15 modelos | 1 modelo |
| AUROC mezcla | 0,779 (leave-one-out) | No disponible en la información proporcionada | 0,802 en este experimento |
| Etiquetas necesarias | Ninguna en el objetivo | Ninguna en el objetivo | Sí, del modelo objetivo |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | Depende del autor |
| Onboarding de modelos nuevos | Sí, Procrustes con 1.024 frases neutras | No disponible | Requiere reentrenamiento |

## Limitaciones y advertencias

- Mide lo que el modelo considera verdadero, no si la afirmación es verdadera en el mundo: no es un verificador factual.
- Solo funciona con afirmaciones declarativas en inglés; no hay validación en otros idiomas.
- Rendimiento inferior a una sonda nativa (0,779 frente a 0,802 en leave-one-out), por lo que si se dispone de etiquetas del modelo objetivo conviene entrenar una sonda propia.
- La versión v2 tenía un fallo severo en negaciones con polaridad invertida (0,185 AUROC); debe usarse el fichero `consensus_hub_7model_open_r384.safetensors` con `mode="ttpd_2d"` y evitar los dos ficheros hub antiguos.
- Los modelos Qwen2.5, Qwen3, Granite y SmolLM2 requieren un salto de línea inicial al extraer estados ocultos; omitirlo invalida las puntuaciones.
- El autor declara explícitamente que no hace afirmaciones sobre edición de hechos, transferencia de persona ni sondas de seguridad.
- No es un modelo generativo: no puede usarse para texto, código, diálogo ni agentes, y el pipeline aparece como "no disponible".
- El artefacto es un estudio de investigación con 0 descargas y una fecha de publicación reciente; no hay evidencia de uso productivo ni mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial y modificación, pero sin garantías y con la obligación estándar de conservar avisos de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-consensus-7model-v1
- Fichero de release en JSON: https://huggingface.co/oneiron-dev/platos-probe-consensus-7model-v1/resolve/main/oneiron-release.json
- Release ampliada de 15 modelos: https://huggingface.co/oneiron-dev/platos-probe-cross-paradigm-15model-v1
- Modelos base referenciados: Qwen/Qwen2.5-1.5B, Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen2.5-7B, Qwen/Qwen3-4B-Base, ibm-granite/granite-3.1-2b-instruct, HuggingFaceTB/SmolLM2-1.7B-Instruct, mistralai/Mistral-7B-v0.1 (todos en Hugging Face)
- Repositorio de código de la sonda: no disponible
- Artículo o paper asociado: no disponible
