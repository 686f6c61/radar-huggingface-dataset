# oneiron-dev/platos-probe-cross-paradigm-15model-v1

## Resumen

`platos-probe-cross-paradigm-15model-v1` es un artefacto de interpretabilidad mecanística publicado por oneiron-dev: no es un modelo generativo, sino una sonda lineal (linear probe) compartida que lee los estados ocultos de un modelo y puntúa si ese modelo considera verdadera o falsa una afirmación declarativa en inglés. La sonda se entrenó sobre 15 modelos abiertos —12 Transformers y 3 Mamba-2— y se transfiere a un modelo nuevo sin necesidad de etiquetas de verdad propias de ese modelo.

El resultado central es la transferencia entre paradigmas arquitectónicos: entrenada solo con los 12 Transformers, la sonda sigue funcionando sobre los modelos Mamba-2, uno de los cuales no tiene capas de atención. En validación leave-one-model-out sobre un conjunto mixto de CounterFact (afirmaciones planas y negadas, con relaciones y sujetos disjuntos), la sonda alcanza 0,805 AUROC frente a 0,488 del control aleatorio y 0,825 de una sonda entrenada con las etiquetas del propio modelo.

El repo pesa 0,2 GB y contiene la sonda en safetensors (138 MB para la versión rank-384), un cargador en Python y 1.024 frases neutras de anclaje. Es relevante ahora porque propone una alternativa a entrenar sondas por modelo, con la promesa de evaluar representaciones de verdad en arquitecturas SSM sin coste de etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal con proyección Procrustes; opera sobre estados ocultos de modelos Transformer y Mamba-2 (SSM) |
| Parametros totales | No disponible (artefacto de sonda: 138 MB en safetensors, rango 384) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se ejecuta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (afirmaciones declarativas en inglés; CounterFact en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`consensus_hub_15model_open_r384.safetensors`, 138 MB), más `public_anchors.json` y cargador `platos_probe_load.py` |

Modelos base de la sonda (15): Qwen2.5-1.5B, Qwen2.5-1.5B-Instruct, Qwen2.5-7B, Qwen2.5-7B-Instruct, Qwen3-4B-Base, Qwen3-8B-Base, Qwen3-8B, granite-3.1-2b-instruct, granite-4.0-h-micro, SmolLM2-1.7B-Instruct, SmolLM3-3B, Mistral-7B-v0.1, OLMo-2-1124-7B-Instruct, Bamba-9B-v2 y `AntonV/mamba2-2.7b-hf`.

## Arquitectura y entrenamiento

La sonda es un hub de consenso de rango 384 que consume estados ocultos extraídos en cuatro profundidades (`d42`, `mid50`, `d58`, `late68`) y produce logits de verdad con un modo de puntuación `ttpd_2d`, además de una señal de polaridad para distinguir afirmaciones negadas. La alineación entre modelos se hace con Procrustes sobre 1.024 frases neutras (`public_anchors.json`), lo que permite incorporar un 16.º modelo sin etiquetas de verdad: basta ejecutarlo sobre esas 1.024 frases y aplicar la transformación de onboarding.

El entrenamiento se hizo con etiquetas de verdad y falsedad procedentes de CounterFact, en una partición mixta de afirmaciones planas y negadas con relaciones y sujetos disjuntos, para evitar fuga de entidades. La evaluación es leave-one-model-out sobre 15 modelos. No se detallan en la información disponible el número exacto de ejemplos de entrenamiento, la composición completa del dataset ni si hubo ajuste fino posterior con RLHF o DPO (conceptos que tampoco aplican a una sonda). La versión inicial en el repo (`consensus_hub_15model_rank256.safetensors`, rango 256) fallaba en afirmaciones negadas y ha sido sustituida por la de rango 384.

## Capacidades

- Puntuar si un modelo dado considera verdadera o falsa una afirmación declarativa en inglés, a partir de sus estados ocultos.
- Transferencia entre modelos y entre paradigmas: funciona sobre 12 Transformers y 3 Mamba-2 con una única sonda.
- Transferencia específica Transformer a Mamba-2: entrenada solo con los Transformers, rinde sobre los modelos SSM, incluido uno sin capas de atención.
- Onboarding de un modelo nuevo (16.º en adelante) mediante alineación Procrustes con 1.024 frases neutras, sin etiquetas de verdad.
- Detección de polaridad (afirmación frente a negación) con `score_polarity`.
- Extracción de estados a cuatro profundidades mediante código propio del usuario; el repo incluye el cargador y las utilidades de proyección, no el pipeline de extracción.
- No realiza generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente una herramienta de análisis.

## Casos de uso

- Auditoría de coherencia interna en modelos de preguntas y respuestas: ejecutar la sonda sobre las afirmaciones que el modelo respalda y comparar la puntuación con la corrección factual, para detectar representaciones de verdad poco fiables antes de desplegar.
- Evaluación comparativa de arquitecturas: aplicar la misma sonda a modelos Transformer y SSM de tamaños similares (por ejemplo Qwen2.5-1.5B frente a Mamba-2 2.7B) para comparar cómo codifican la verdad en profundidades equivalentes sin reentrenar sondas por modelo.
- Investigación en interpretabilidad mecanística: usar la sonda como línea base rápida para estudiar si la dirección de verdad coincide entre familias y profundidades, o para localizar divergencias entre `d42`, `mid50`, `d58` y `late68`.
- Monitorización de negaciones en sistemas de verificación: `score_polarity` permite distinguir si el modelo representa una afirmación o su negación, útil en pipelines de validación de hechos generados.
- Onboarding de modelos nuevos en un laboratorio: incorporar un modelo recién publicado con 1.024 frases neutras y obtener puntuaciones de verdad sin anotar manualmente miles de etiquetas.
- Docencia y prototipado de sondas: el ejemplo con tensores aleatorios del repo muestra las formas de entrada y salida, lo que sirve para montar un taller de interpretabilidad con PyTorch y safetensors.
- Detección de regresiones tras ajuste fino: comparar las puntuaciones de la sonda antes y después de un fine-tuning para ver si el modelo conserva la representación de verdad o la degrada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC leave-one-model-out (15 modelos, CounterFact mixto plano y negado) | 0,805 |
| AUROC sonda entrenada con etiquetas del propio modelo | 0,825 |
| AUROC control con etiquetas permutadas (shuffled null) | 0,488 |
| Transferencia Transformer a Mamba-2 (entrenada solo con 12 Transformers) | Funciona; cifra exacta no disponible |

## Requisitos de hardware

- El artefacto descargado ocupa 0,2 GB; la sonda en sí son 138 MB. No requiere GPU para almacenarse ni para ejecutar las operaciones de proyección, que son matrices pequeñas.
- El coste real de cómputo lo marca el modelo base elegido: hay que ejecutar los modelos de 1,5B a 9B sobre las 1.024 frases de anclaje y sobre las frases a puntuar para extraer estados ocultos en cuatro profundidades.
- Modelos de 1,5B a 2,7B: caben en GPU de consumo (RTX 4090, RTX 3090) en fp16 sin problema; Mamba-2 2.7B requiere kernels `mamba-ssm` CUDA o, en su defecto, mantener `chunk_size` del SSD en 16 o menos.
- Modelos de 7B a 9B (Mistral-7B, Qwen2.5-7B, Qwen3-8B, OLMo-2-7B, Bamba-9B, granite-4.0-h-micro): una A100 40 GB, H100 o dos GPUs de 24 GB.
- Opciones de despliegue: no aplica a la sonda (no hay motor de inferencia). Para extraer estados se usan PyTorch, safetensors y la librería de cada modelo; vLLM, llama.cpp, Ollama o TGI no intervienen en la ejecución de la sonda.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Cobertura | Metrica principal | Etiquetas necesarias | Licencia |
|---|---|---|---|---|
| `oneiron-dev/platos-probe-cross-paradigm-15model-v1` | 15 modelos (12 Transformer, 3 Mamba-2) | 0,805 AUROC LOMO en CounterFact mixto | No para nuevos modelos | Apache-2.0 |
| `oneiron-dev/platos-probe-consensus-7model-v1` | 7 modelos | No disponible en la información proporcionada | No para nuevos modelos | Apache-2.0 (según la card) |
| Sonda lineal entrenada por modelo (línea base del autor) | 1 modelo | 0,825 AUROC | Sí, etiquetas de verdad del propio modelo | Depende del usuario |
| Control con etiquetas permutadas | 1 modelo | 0,488 AUROC | No | Depende del usuario |

## Limitaciones y advertencias

- La sonda lee lo que el modelo toma por verdadero en afirmaciones declarativas en inglés; no verificada contra el mundo real.
- No hay declaración ni garantía sobre uso como sonda de edición o de seguridad: el autor lo excluye explícitamente.
- Solo inglés y solo CounterFact en inglés: no hay evidencia de funcionamiento multilingüe.
- Si un modelo no añade token de inicio propio, hay que anteponer `\n` a cada afirmación al extraer estados ocultos; de lo contrario, las puntuaciones pueden degradarse.
- En modelos Mamba-2 sin kernels CUDA `mamba-ssm`, mantener `chunk_size` del SSD en 16 o menos.
- Hay que usar `consensus_hub_15model_open_r384.safetensors`; el archivo antiguo de rango 256 falló en afirmaciones negadas.
- La sonda es ligeramente peor que una sonda propia entrenada con etiquetas del modelo (0,805 frente a 0,825): si se dispone de anotación, conviene entrenar una específica.
- El usuario debe implementar por su cuenta la extracción de estados ocultos; el repo no lo suministra.
- 14 de los 15 modelos base son Apache-2.0, pero `AntonV/mamba2-2.7b-hf` es MIT: revisar términos si se reutiliza el modelo base, aunque la sonda en sí es Apache-2.0.
- Descargas y likes registrados: 0 en el momento de la consulta; el proyecto es reciente (creado el 7 de diciembre de 2026) y su validación externa es limitada.
- No hay datos disponibles sobre sesgos, tasas de alucinación ni estabilidad numérica en producciones ajenas al laboratorio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-cross-paradigm-15model-v1
- Metadatos en JSON: https://huggingface.co/oneiron-dev/platos-probe-cross-paradigm-15model-v1/resolve/main/oneiron-release.json
- Release de 7 modelos: https://huggingface.co/oneiron-dev/platos-probe-consensus-7model-v1
- Modelo base Mamba-2: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Modelo base Bamba-9B-v2: https://huggingface.co/ibm-ai-platform/Bamba-9B-v2
