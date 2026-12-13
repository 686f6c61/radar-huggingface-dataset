# OpenVoiceOS/ovos-m2v-intents-multilingual

## Resumen
ovos-m2v-intents-multilingual es un clasificador de intenciones para el asistente de voz OpenVoiceOS (OVOS), desarrollado por el propio proyecto OpenVoiceOS. No es un modelo generativo: es un clasificador estático que mapea una frase de usuario a una de 221 etiquetas con formato `<skill_id>:<intent_name>`, que son las que el pipeline m2v de OVOS registra en tiempo de ejecución. Es el modelo por defecto de `ovos-m2v-pipeline` y actúa como respaldo para cualquier idioma que no tenga un modelo propio.

La arquitectura es Model2Vec: una tabla de embeddings estática de 500.353 tokens por 256 dimensiones en float32 (unos 530 MB en disco y en memoria), seguida de una media de los vectores de la frase y una única capa lineal. Esto implica que la inferencia sea un simple lookup de vectores, una media y una capa lineal, ejecutable íntegramente en CPU sin GPU. El modelo base es minishlab/potion-multilingual-128M, con 128.090.368 parámetros totales.

Su relevancia práctica está en el despliegue en dispositivos con recursos limitados: el repositorio incluye variantes en fp16 (276 MB), int8 (148 MB) y ONNX (513 MB), además de copias por idioma de entre 2,4 MB y 13 MB con el vocabulario recortado, pensadas para hardware como Raspberry Pi. La licencia es Apache 2.0 y el modelo se entrenó sobre el dataset OpenVoiceOS/ovos-intents.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estaticos + media + capa lineal) |
| Parametros totales | 128.090.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite indicado para la variante ONNX) |
| Tipos de cuantizacion | float32, float16, int8, ONNX float32 |
| Idiomas soportados | 53 locales de entrenamiento y 51 de evaluacion (entre ellos es, pt, ca, da, de, nl, sv, gl, eu, en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model2vec), ONNX |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Model2Vec: una tabla de embeddings estática de 500.353 tokens × 256 dimensiones en float32, sobre la que se calcula la media de los vectores de los tokens de la frase y se aplica una capa lineal que produce las probabilidades sobre 221 etiquetas. No hay atención ni capas transformer en la inferencia, lo que reduce el coste a un lookup, una media y una multiplicación matricial. El modelo base es minishlab/potion-multilingual-128M, destilado por MinishLab.

Los datos de entrenamiento proceden del dataset OpenVoiceOS/ovos-intents, revisión `v7-preview2` (commit `e03197a`), con 4.952.006 filas de entrenamiento, 12.908 filas de evaluación (gold), 221 etiquetas y 53 locales de entrenamiento frente a 51 de evaluación. No se indica en la información disponible si hubo RLHF, DPO u otra fase de alineación; el entrenamiento consiste en ajustar la capa lineal sobre los embeddings estáticos. Las variantes por idioma no reentrenan nada: recortan el vocabulario a los tokens de las frases de entrenamiento de ese idioma y a los 50.000 términos más comunes (20.000 en español; en gallego y euskera solo los tokens de entrenamiento), manteniendo intactos embeddings, etiquetas y capa clasificadora.

## Capacidades
- Clasificación de intenciones en 221 etiquetas con formato `<skill_id>:<intent_name>` para el pipeline de OVOS.
- Inferencia en CPU sin GPU, con coste de lookup de vectores más una capa lineal.
- Soporte multilingüe: 53 locales de entrenamiento y 51 de evaluación, con variantes dedicadas para pt, es, ca, da, de, nl, sv, gl y eu.
- Exportación a ONNX con entradas `input_ids` y `attention_mask` (int64) y salida `probabilities` (float32, batch × 221).
- Variantes cuantizadas fp16 e int8 con precisión prácticamente idéntica a la float32.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso
- Asistente de voz doméstico en Raspberry Pi: cargando la carpeta `int8` (148 MB) o la variante por idioma (8,3 MB en español), el modelo clasifica la intención de la frase del usuario sin GPU y con memoria muy limitada.
- Enrutado de comandos en OpenVoiceOS: el pipeline m2v usa el modelo por defecto para decidir qué skill debe atender una utterance, con 221 etiquetas registradas en tiempo de ejecución.
- Respaldo multilingüe: para idiomas sin modelo propio, este modelo actúa como fallback, cubriendo 51 locales de evaluación.
- Clasificación de intenciones en aplicaciones de terceros: mediante la variante ONNX, se integra en servicios sin la librería model2vec, tokenizando con `onnx/tokenizer.json` sin tokens especiales y limitando a 512 tokens.
- Despliegue en dispositivos embebidos con presupuesto de memoria reducido: las copias por idioma de 2,4 MB (gallego) a 13 MB (portugués) permiten ejecutar la clasificación en hardware con poca RAM.
- Prototipado rápido de asistentes conversacionales: `StaticModelPipeline.from_pretrained(...).predict([...])` permite obtener la etiqueta de intención en una sola llamada, útil para validar flujos antes de integrar un pipeline completo.

## Benchmarks y rendimiento
Los datos disponibles son de precisión sobre el conjunto gold, no de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Variante | Formato | Tamano | Gold, todas (12.908 filas) | Gold, sin `needs_manual` (2.412 filas) |
|---|---|---:|---:|---:|
| raiz | model2vec float32 | 532 MB | 0,8464 | 0,8478 |
| `fp16` | model2vec float16 | 276 MB | 0,8464 | 0,8478 |
| `int8` | model2vec int8 | 148 MB | 0,8458 | 0,8503 |
| `onnx` | ONNX float32 | 513 MB | mismas predicciones que la raiz | no disponible |

| Carpeta por idioma | Idioma | Tamano | Gold, todas | Filas | Modelo completo |
|---|---|---:|---:|---:|---:|
| `pt` | Portugues (pt-PT, pt-BR) | 13 MB | 0,879 | 1.183 | 0,885 |
| `es` | Espanol | 8,3 MB | 0,852 | 1.032 | 0,846 |
| `ca` | Catalan | 12 MB | 0,852 | 608 | 0,854 |
| `da` | Danes | 8,8 MB | 0,854 | 629 | 0,857 |
| `de` | Aleman | 12 MB | 0,834 | 614 | 0,834 |
| `nl` | Neerlandes | 12 MB | 0,849 | 636 | 0,852 |
| `sv` | Sueco | 11 MB | 0,873 | 715 | 0,877 |
| `gl` | Gallego | 2,4 MB | 0,831 | 608 | 0,854 |
| `eu` | Euskera | 2,5 MB | 0,854 | 615 | 0,859 |

El modelo anterior, etiqueta `v7-preview2`, obtiene 0,8155 sobre todas las filas gold.

## Requisitos de hardware
- VRAM: no requiere GPU; la inferencia es en CPU. La variante float32 ocupa unos 530 MB en memoria y la int8 unos 148 MB.
- GPU recomendadas: no aplica; cualquier CPU es suficiente. En caso de usar la variante ONNX, se puede ejecutar con onnxruntime en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, como Raspberry Pi, usando las carpetas por idioma (2,4 MB a 13 MB).
- Opciones de despliegue: `model2vec` con `StaticModelPipeline`, `onnxruntime` con `onnx/model.onnx`, y el pipeline `ovos-m2v-pipeline` (versión 0.36.0a2 o superior para la selección por carpeta de idioma).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un lookup más una capa lineal, se espera un coste muy bajo, pero no se aportan cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precisión gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovos-m2v-intents-multilingual | 128.090.368 | 512 tokens | 0,8464 (todas) | apache-2.0 | Hugging Face |
| ovos-m2v-intents-en | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| minishlab/potion-multilingual-128M | 128M | no disponible | no disponible (modelo base de embeddings) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de clasificación de intenciones en la información proporcionada.

## Limitaciones y advertencias
- Es un clasificador cerrado de 221 etiquetas; no genera texto ni responde preguntas fuera de esas clases.
- El vocabulario recortado en las variantes por idioma puede degradar la precisión ante palabras raras no vistas: en gallego la precisión baja de 0,854 a 0,831 y en euskera de 0,859 a 0,854.
- El límite de 512 tokens en la variante ONNX restringe utterances largas.
- No se documentan sesgos específicos ni tasas de alucinación; al ser clasificación, el riesgo es de etiqueta incorrecta, no de invención de contenido.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset OpenVoiceOS/ovos-intents y del modelo base potion-multilingual-128M.
- La información sobre idiomas soportados no está listada explícitamente en los metadatos de Hugging Face; los idiomas se deducen de las carpetas y de las filas de evaluación de la model card.
- El repositorio ocupa 3,4 GB por incluir todas las variantes; para producción conviene descargar solo la carpeta necesaria con `allow_patterns`.

## Enlaces
- Hugging Face: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-multilingual
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset: https://huggingface.co/datasets/OpenVoiceOS/ovos-intents
- Pipeline: https://github.com/OpenVoiceOS/ovos-m2v-pipeline
- Modelo en inglés: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-en
