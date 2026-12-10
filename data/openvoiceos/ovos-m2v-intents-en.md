# OpenVoiceOS/ovos-m2v-intents-en

## Resumen

ovos-m2v-intents-en es un clasificador de intenciones para el asistente de voz OpenVoiceOS (OVOS), desarrollado por el propio proyecto OpenVoiceOS. No es un modelo generativo: es un clasificador estático que mapea una frase de usuario a una de 217 etiquetas de intención con el formato `<skill_id>:<intent_name>`, que son las que el pipeline ovos-m2v registra en tiempo de ejecución. Resuelve el enrutamiento de comandos de voz hacia la skill correcta sin necesidad de un LLM generativo.

Técnicamente se apoya en model2vec: la inferencia consiste en una búsqueda de vectores, un promedio y una única capa lineal, de modo que cualquier variante corre en CPU sin GPU. El modelo raíz parte de minishlab/potion-base-32M (32,3 millones de parámetros) y el repositorio incluye además versiones sobre potion-base-8M, 4M y 2M, más copias en float16, int8 y ONNX.

Su relevancia práctica está en el despliegue en hardware modesto: la versión int8 ocupa 34 MB y mantiene una precisión sobre el conjunto gold de 0,8753 frente a 0,8767 del modelo raíz, lo que lo hace apto para dispositivos de bajos recursos dentro del ecosistema OVOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | model2vec (StaticModelForClassification): embedding estático + promedio + capa lineal |
| Parámetros totales | 32.302.592 (modelo raíz, safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | máximo 512 tokens en la ruta ONNX; sin contexto conversacional (clasificación de una sola frase) |
| Tipos de cuantización | float32 (raíz), float16 (`fp16`), int8 (`int8`), más exportaciones ONNX |
| Idiomas soportados | inglés (`en`, datos `en-US`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model2vec), ONNX (`onnx/model.onnx`), tokenizer.json |
| Etiquetas de salida | 217 intenciones con formato `<skill_id>:<intent_name>` |
| Tamaños por variante | raíz 126 MB, fp16 65 MB, int8 34 MB, potion-base-8M 31 MB, 4M 16 MB, 2M 8 MB |
| Modelo base | minishlab/potion-base-32M (y 8M, 4M, 2M) |
| Librería | model2vec |

## Arquitectura y entrenamiento

El modelo es un clasificador de embeddings estáticos: cada token se mapea a un vector preentrenado de potion, los vectores de la frase se promedian y el resultado pasa por una capa lineal que produce las probabilidades sobre las 217 clases. No hay atención ni transformer en tiempo de inferencia, lo que explica su velocidad y su huella mínima. Los embeddings se entrenaron junto con la cabeza clasificadora usando `StaticModelForClassification` de model2vec.

Los datos provienen del dataset OpenVoiceOS/ovos-intents (revisión `v7-preview2`, commit `e03197a`), solo filas `en-US`: 737.362 filas reducidas a 291.585 aplicando un tope de 10.000 filas por etiqueta, muestreo uniforme entre plantillas y repetición de etiquetas con menos de 100 filas. El entrenamiento usó AdamW con learning rate 0,001, entropía cruzada, batch 512, 8 épocas, semilla 13 y una partición de validación del 10% de las plantillas de cada etiqueta elegida por hash del texto (8.020 plantillas y 265.979 filas de entrenamiento; 825 plantillas y 25.578 filas reservadas). La precisión en la partición reservada fue de 0,9985 para potion-base-32M, 0,9925 para 8M, 0,9905 para 4M y 0,9895 para 2M.

## Capacidades

- Clasificación de intenciones de una sola frase en inglés sobre 217 etiquetas del ecosistema OVOS.
- Inferencia en CPU pura: búsqueda de vectores, promedio y una capa lineal, sin necesidad de GPU.
- Ejecución mediante model2vec (`StaticModelPipeline`) o mediante ONNX Runtime con `onnx/model.onnx`, que acepta `input_ids` y `attention_mask` int64 y devuelve `probabilities` float32 de dimensión batch por 217.
- Equivalencia verificada entre las copias ONNX y sus modelos model2vec: mismo resultado top-1 en 1.513 frases.
- Variantes de tamaño para ajustar precisión y huella: de 126 MB (raíz) a 8 MB (potion-base-2M).
- Integración con el pipeline ovos-m2v mediante configuración JSON (`models`, `subfolder`, `revision`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es exclusivamente un clasificador de texto.

## Casos de uso

- Enrutamiento de comandos de voz en OpenVoiceOS: el pipeline ovos-m2v envía cada transcripción al clasificador y este devuelve la skill y la intención destino, con la variante int8 (34 MB) para dispositivos embebidos.
- Asistentes de voz en Raspberry Pi y hardware de bajos recursos: la inferencia en CPU y el tamaño reducido permiten ejecutar el clasificador junto al resto del stack de voz sin GPU dedicada.
- Clasificación por lotes de transcripciones: al ser un modelo estático, procesa grandes volúmenes de frases con bajo coste computacional, útil para etiquetar logs de interacciones.
- Filtrado previo en pipelines híbridos: usar el clasificador como primera etapa para resolver intenciones claras y derivar solo los casos ambiguos a un LLM generativo, reduciendo latencia y coste.
- Despliegue en contenedores ligeros o edge: la exportación ONNX permite servir el modelo con ONNX Runtime en entornos sin la librería model2vec, con un tokenizador propio y sin tokens especiales.
- Sustitución del modelo multilingüe por defecto en instalaciones solo en inglés: configurando `models: {"en": "OpenVoiceOS/ovos-m2v-intents-en"}` se obtiene mejor precisión en inglés (0,8767 frente a 0,8400 del multilingüe sobre las 1.506 filas gold inglesas).
- Migración desde la versión anterior: la revisión `f67cb4bcc411e10658a3cf00db8fdaf203791341` permite cargar el modelo previo (potion-base-8M, 209 etiquetas) para comparar; en las 637 filas gold con etiqueta común, el modelo raíz actual obtiene 0,8823 frente a 0,8226 del anterior.

## Benchmarks y rendimiento

| Modelo | Base | Formato | Tamaño | Gold, todas (1.500 filas) | Gold, sin `needs_manual` (472 filas) |
|---|---|---:|---:|---:|---:|
| raíz | potion-base-32M | float32 | 126 MB | 0,8767 | 0,8581 |
| `fp16` | potion-base-32M | float16 | 65 MB | 0,8767 | 0,8581 |
| `int8` | potion-base-32M | int8 | 34 MB | 0,8753 | 0,8538 |
| `potion-base-8M` | potion-base-8M | float32 | 31 MB | 0,8680 | 0,8475 |
| `potion-base-4M` | potion-base-4M | float32 | 16 MB | 0,8473 | 0,8305 |
| `potion-base-2M` | potion-base-2M | float32 | 8 MB | 0,7940 | 0,7691 |
| ovos-m2v-intents-multilingual (referencia) | no disponible | no disponible | 532 MB | 0,8400 (1.506 filas) | no disponible |

Las frases gold son las locuciones doradas de las propias skills, no generadas a partir de las plantillas de entrenamiento; 1.506 son inglesas y 6 se excluyen por tener etiquetas sin filas de entrenamiento en inglés. El autor advierte que los ajustes se eligieron sobre la mitad de las filas gold, por lo que las cifras son ligeramente optimistas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU. La variante raíz en float32 ocupa 126 MB en memoria, la fp16 65 MB y la int8 34 MB.
- GPU recomendadas: ninguna necesaria. Cualquier GPU serviría solo para acelerar el procesamiento por lotes, pero no aporta ventaja frente a CPU por la naturaleza estática del modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; también en microcontroladores con suficiente RAM para la variante de 8 MB.
- Opciones de despliegue: model2vec (`StaticModelPipeline.from_pretrained`), ONNX Runtime con `onnx/model.onnx` y el pipeline ovos-m2v de OpenVoiceOS.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el diseño (lookup, promedio y una capa lineal) implica coste muy bajo por frase frente a un transformer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión gold (inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovos-m2v-intents-en (raíz) | 32,3 M | 512 tokens (ONNX) | 0,8767 (1.500 filas) | Apache 2.0 | Hugging Face |
| ovos-m2v-intents-en (int8) | 32,3 M (cuantizado) | 512 tokens (ONNX) | 0,8753 (1.500 filas) | Apache 2.0 | Hugging Face |
| ovos-m2v-intents-en (`potion-base-8M`) | no disponible | 512 tokens (ONNX) | 0,8680 (1.500 filas) | Apache 2.0 | Hugging Face |
| ovos-m2v-intents-multilingual | no disponible | no disponible | 0,8400 (1.506 filas) | no disponible en la información | Hugging Face |

No se dispone de datos de otros clasificadores de intenciones comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo se entrenó exclusivamente con filas `en-US`; no cubre otros idiomas.
- Las frases gold de evaluación están escritas por un modelo de lenguaje, según advierte el autor en la model card, lo que puede introducir sesgo en las métricas.
- Las cifras gold son ligeramente optimistas porque los hiperparámetros se eligieron sobre la mitad de esas filas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: frases fuera de las plantillas vistas pueden asignarse a la intención equivocada, especialmente con las variantes de 2M y 4M.
- El conjunto de etiquetas está fijado a las 217 intenciones del ecosistema OVOS; no admite clases nuevas sin reentrenamiento.
- Límite de 512 tokens en la ruta ONNX y clasificación de una sola frase, sin contexto conversacional multi-turno.
- La licencia Apache 2.0 permite uso comercial, pero la utilidad práctica está ligada a las skills de OVOS.
- `subfolder` en la configuración del pipeline se aplica a todos los modelos cargados, por lo que solo debe fijarse cuando todos tengan esa carpeta.
- El modelo anterior (revisión `f67cb4bcc411e10658a3cf00db8fdaf203791341`) usa 209 etiquetas con nombres antiguos, incompatibles con las 217 actuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-en
- Modelo multilingüe de referencia: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-multilingual
- Pipeline OVOS m2v: https://github.com/OpenVoiceOS/ovos-m2v-pipeline
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenVoiceOS/ovos-intents
- Modelo base potion-base-32M: https://huggingface.co/minishlab/potion-base-32M
- Modelo base potion-base-8M: https://huggingface.co/minishlab/potion-base-8M
- Modelo base potion-base-4M: https://huggingface.co/minishlab/potion-base-4M
- Modelo base potion-base-2M: https://huggingface.co/minishlab/potion-base-2M
