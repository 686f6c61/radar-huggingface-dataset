# puretensor/Jais-3-0.9B-NVFP4A16

## Resumen

Jais-3-0.9B-NVFP4A16 es una versión cuantizada a 4 bits del modelo base inception42/Jais-3-0.9B, publicada por PureTensor. Se trata de un checkpoint experimental de cuantización NVFP4A16 (pesos en 4 bits, activaciones en 16 bits) generado con GPTQ y la librería llm-compressor, pensado para reducir el peso en disco de 2,16 GB (BF16) a 0,89 GB. El modelo pertenece a la familia Jais-3, orientada a árabe e inglés, y está etiquetado como conversacional.

La relevancia de esta ficha radica en que documenta un caso poco habitual: el modelo base es tan pequeño (0,9B) y presenta una anomalía de calibración tan marcada en la posición del primer token que las recetas estándar de GPTQ pierden entre 11 y 25 puntos o fallan directamente. PureTensor aplica una variante con estadísticas de calibración limitadas (capped first-token statistics) y publica los resultados comparados con BF16, incluyendo pruebas pareadas de significancia estadística.

Es un lanzamiento de prueba, no afiliado ni respaldado por los autores del modelo original, con licencia Apache 2.0 y soporte para vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 28 bloques (según la model card); arquitectura exacta del base no disponible |
| Parametros totales | No disponible (el recuento del Hub es "sin verificar"; no se infiere de él) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16: 4 bits E2M1 en pesos, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; activaciones en BF16 |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint BF16 inception42/Jais-3-0.9B. La cuantización se aplicó a los pesos de todas las capas `Linear` de los 28 bloques transformer; quedaron en BF16 los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones. El método empleado es GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estático, más una limitación (cap) de las estadísticas de calibración por token.

La calibración usó 2.048 muestras de hasta 2.048 tokens cada una: 1.024 pares de instrucción y respuesta en árabe (primeras filas de `arbml/CIDAR`) y 1.024 de `mlabonne/open-perfectblend`. Cada segunda fila se pasó como texto crudo sin plantilla de chat ni token de inicio de secuencia; el resto, con formato de chat. Herramientas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovación técnica destacable es el diagnóstico de por qué la receta estándar falla: en este modelo, una capa MLP temprana recibe en la posición del primer token una entrada cuya norma al cuadrado es millones de veces mayor que la de cualquier otra posición, de modo que ese único token concentra más de un 99,9 % de las estadísticas de calibración de la capa. La capa afectada depende del inicio del texto (bloque 1 si hay token de inicio de secuencia, bloque 3 si no). Como el tokenizador del modelo no añade el token de inicio de secuencia, las completaciones crudas y los benchmarks estándar operan en el otro régimen. Un calibrado solo con texto en formato de chat nunca ve ese régimen y se degrada al evaluar.

## Capacidades

- Generación de texto en árabe e inglés, con etiqueta de pipeline `text-generation`.
- Modelo conversacional: la plantilla de chat del base requiere un campo de razonamiento en los turnos del asistente; en calibración y evaluación se pasó un `reasoning_content` vacío.
- Razonamiento y conocimiento general: evaluado en MMLU (inglés) y ArabicMMLU (árabe).
- Razonamiento matemático de nivel escolar: evaluado en GSM8K.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a árabe e inglés según las etiquetas del modelo.
- Capacidades especiales (visión, audio, modo think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en árabe: el modelo puede gestionar conversaciones con plantilla de chat en árabe e inglés, aprovechando su carácter conversacional y su licencia Apache 2.0 para despliegue comercial. La longitud de contexto no está documentada, por lo que conviene validar el rendimiento en conversaciones largas antes de producción.
- Despliegue en hardware con VRAM limitada: con pesos de 0,89 GB en disco, es adecuado para entornos donde el BF16 de 2,16 GB no cabe o donde se busca reducir el ancho de banda de memoria en inferencia con vLLM.
- Evaluación de pipelines de cuantización: sirve como caso de estudio para validar recetas GPTQ en modelos pequeños con anomalías de calibración en el primer token, comparando KL divergence y pruebas pareadas frente a BF16.
- Clasificación y respuesta a preguntas en árabe: con 44,92 de precisión en ArabicMMLU, puede usarse en tareas de comprensión lectora y conocimiento general en árabe donde no se requiera precisión de estado del arte.
- Generación de texto en inglés en entornos educativos o de prototipado: los 44,74 de MMLU y 42,46 de exact match en GSM8K permiten prototipos de resolución de problemas matemáticos sencillos, siempre con verificación humana.
- Investigación sobre cuantización NVFP4: el checkpoint permite reproducir el análisis de divergencia KL por conjunto de datos (WikiText-2, chat, árabe) documentado por el autor y comparar regímenes con y sin token de inicio de secuencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados por el Hub):

| Benchmark | Métrica | Valor |
|---|---|---|
| ArabicMMLU | accuracy | 44,92 |
| MMLU | accuracy | 44,74 |
| GSM8K | exact match | 42,46 |

Comparación frente a BF16 publicada en la model card:

| Benchmark | BF16 | Este checkpoint | Cambio | Prueba pareada |
|---|---:|---:|---:|---|
| ArabicMMLU (14.455 preguntas) | 47,00 | 44,92 | -2,08 | 1.251 perdidas, 950 ganadas, p = 2e-10 |
| GSM8K (1.319 problemas) | 45,49 | 42,46 | -3,03 | 164 perdidas, 124 ganadas, p = 0,02 |
| MMLU (14.042 preguntas) | 47,24 | 44,74 | -2,50 | 1.066 perdidas, 715 ganadas, p = 9e-17 |
| WikiText-2 perplexity (131.072 tokens) | 15,37 | 16,08 | +0,71 | — |

Divergencia KL frente a BF16 (distribución completa del siguiente token, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | Percentil 99 KL | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (inglés) | 131.072 | 0,079 | 0,60 | 85,8 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 243.954 | 0,070 | 0,62 | 88,0 % |
| Árabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 72.413 | 0,101 | 0,93 | 84,2 % |
| WikiText-2 sin token de inicio de secuencia | 130.944 | 0,083 | 0,68 | 85,4 % |

Comparación de recetas de calibración medida por el autor en el mismo harness:

| Calibración | MMLU | ArabicMMLU | GSM8K | KL sin token de inicio |
|---|---:|---:|---:|---:|
| BF16 de referencia | 47,24 | 47,00 | 45,49 | 0 |
| GPTQ estándar, todo en formato chat | 23,74 | 30,80 | 0,08 | 2,07 |
| GPTQ estándar, cada segunda fila en texto crudo | 33,88 | 36,01 | 20,92 | 0,136 |
| Round-to-nearest, sin calibración | 43,63 | 40,97 | 31,99 | 0,141 |
| Estadísticas limitadas con texto crudo alterno | 44,74 | 44,92 | 42,46 | — |

Una segunda compilación de la misma receta con filas de calibración distintas (no publicada) obtuvo 44,86 en MMLU, 44,01 en ArabicMMLU y 43,37 en GSM8K. Los benchmarks se ejecutaron con lm-evaluation-harness 0.4.13 en las configuraciones por defecto de `arabicmmlu`, `mmlu` y `gsm8k`, sin plantilla de chat y con extracción flexible en GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El archivo de pesos ocupa 0,89 GB (frente a 2,16 GB en BF16); a ello hay que sumar la memoria de activaciones, caché KV y overhead del runtime, que no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada. El formato NVFP4 requiere soporte de hardware específico; no se detalla qué generaciones de GPU lo soportan.
- ¿Cabe en GPU de consumo? No disponible. El tamaño de pesos es compatible con GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: vLLM (etiqueta explícita) y transformers con `custom_code`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jais-3-0.9B-NVFP4A16 (este) | No disponible (base 0,9B) | No disponible | MMLU 44,74; ArabicMMLU 44,92; GSM8K 42,46 | Apache 2.0 | Hugging Face, 175 descargas |
| inception42/Jais-3-0.9B (BF16) | No disponible (base 0,9B) | No disponible | MMLU 47,24; ArabicMMLU 47,00; GSM8K 45,49 | No disponible en la información proporcionada | Hugging Face |
| Otros modelos de ~0,9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible frente a BF16: -2,50 puntos en MMLU, -2,08 en ArabicMMLU y -3,03 en GSM8K, con pruebas pareadas estadísticamente significativas (p = 9e-17, 2e-10 y 0,02 respectivamente).
- Es un lanzamiento de prueba, no afiliado ni respaldado por los autores del modelo base; no debe tratarse como versión oficial de Jais-3.
- El tokenizador no añade el token de inicio de secuencia, lo que crea dos regímenes de comportamiento distintos (con y sin ese token) y puede degradar resultados si el pipeline de producción no replica el régimen de calibración.
- La plantilla de chat requiere un campo de razonamiento en los turnos del asistente; omitirlo o rellenarlo incorrectamente puede afectar la generación.
- Riesgo de alucinación: no documentado específicamente, pero los valores de MMLU y GSM8K (en torno al 42-45 %) indican capacidad limitada para tareas de conocimiento y matemáticas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cobertura lingüística restringida a árabe e inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las herramientas de cuantización pueden tener condiciones adicionales no detalladas.
- El formato NVFP4 puede no ser compatible con todos los runtimes; la model card solo menciona vLLM y transformers con `custom_code`.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-0.9B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- Paper referenciado (arxiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arxiv:2402.17762): https://arxiv.org/abs/2402.17762
- Paper referenciado (arxiv:2611.10224): https://arxiv.org/abs/2611.10224
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración en inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
