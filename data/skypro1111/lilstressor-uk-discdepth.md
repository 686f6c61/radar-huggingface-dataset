# skypro1111/lilstressor-uk-discdepth

## Resumen

`lilstressor-uk-discdepth` es un modelo de clasificación de tokens (token classification) especializado en la detección de la sílaba tónica en palabras del ucraniano, incluyendo homógrafos y casos que requieren contexto entre frases. Lo desarrolla el autor `skypro1111` y se publica bajo licencia Apache 2.0 con pesos en formato ONNX. Con 23,28 millones de parámetros, su propósito es servir como componente de acentuación para sistemas de texto a voz (TTS), pipelines de procesamiento lingüístico y herramientas de corrección o anotación del ucraniano.

La versión `v22_pure` combina una arquitectura de profundidad recurrente en las capas intermedias (`[L2..L5] × 2`, lo que da 12 capas efectivas) con un mecanismo de bus jerárquico entre frases denominado `SentenceTopicBus`, pensado para resolver la acentuación de homógrafos cuyo estrés depende del discurso circundante. El modelo es completamente neuronal: no usa diccionarios, analizadores morfológicos ni tokens desconocidos, y ofrece un modo adaptativo de salida temprana que conmuta entre 8 y 12 capas.

Su relevancia actual radica en que, con un tamaño muy reducido (alrededor de 33 veces menor que el conjunto de modelos profesores de 767 millones de parámetros usado para destilación), declara superar a esos profesores en el conjunto UNLP 2025 y en palabras fuera de vocabulario, manteniendo latencias de decenas de milisegundos en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente en profundidad (recurrent-depth) con bus jerárquico entre frases `SentenceTopicBus`; capas intermedias `[L2..L5] × 2` (12 capas efectivas) y salida temprana adaptativa 8L/12L |
| Parametros totales | 23,28 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en ONNX; el autor menciona modos `8L_fast` y `12L` con salida temprana adaptativa) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería `onnx`); el autor menciona también PyTorch en las etiquetas del repositorio |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens de tipo transformer con una innovación estructural: la profundidad recurrente. Las capas intermedias `[L2..L5]` se aplican dos veces, de modo que el modelo opera con 12 capas efectivas sobre un número menor de capas distintas, lo que reduce el coste de parámetros frente a un modelo denso equivalente. Sobre esa base se añade el `SentenceTopicBus`, una vía jerárquica que transporta información entre frases para desambiguar homógrafos cuyo acento depende del contexto discursivo. El entrenamiento incluye supervisión profunda (`loop1_aux`) y un mecanismo de salida temprana adaptativa que permite ejecutar en modo `8L_fast` o en modo completo de 12 capas con umbral `ee0.05`.

Según la model card, la versión `v22_pure` se entrenó desde un preentrenamiento nuevo (`v22_world_stage1`) y un conjunto de datos de espectro completo (`v22_clean`), con destilación desde un conjunto de profesores de 767 millones de parámetros (`modern-liberta-large-uk-stressor` y `roberta-wechsel-large-uk-stressor`, combinados con pesos 0,65 y 0,35). El modelo es puramente neuronal: no emplea diccionarios, analizadores morfológicos ni tokens `<unk>`. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Predicción de la sílaba tónica en palabras ucranianas mediante clasificación de tokens.
- Resolución de homógrafos (heterónimos) cuyo acento cambia según el significado o el contexto.
- Desambiguación con contexto entre frases gracias al bus `SentenceTopicBus` (evaluado en el conjunto Discourse Cross-Sentence Strict Pair).
- Manejo de palabras fuera de vocabulario (OOV) y nombres propios sin recurrir a diccionarios.
- Robustez frente a ruido en la entrada (evaluada en el conjunto de robustez).
- Modo de salida temprana adaptativa que permite elegir entre 8 y 12 capas efectivas según latencia o precisión.
- Integración como componente de pipelines TTS y de anotación lingüística.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo proporciona la posición del acento para cada palabra antes de la conversión texto-a-voz, evitando errores de pronunciación en homógrafos que un diccionario estático no resolvería.
- Anotación lingüística de corpus: etiquetado automático de la sílaba tónica en textos ucranianos para construir o ampliar datasets de entrenamiento de modelos de voz.
- Corrección ortográfica y de acentuación: verificación de la acentuación en textos editados o generados, señalando palabras con acento incorrecto o ambiguo.
- Herramientas educativas de aprendizaje del ucraniano: generación de ejercicios o material didáctico con la acentuación marcada automáticamente, incluidos casos de homógrafos.
- Procesamiento de nombres propios y palabras OOV: el modelo declara un 99,77 % de precisión en OOV y nombres, lo que lo hace adecuado para textos con topónimos, apellidos o neologismos.
- Despliegue en entornos con recursos limitados: con 23,28 M de parámetros y latencias de 23,4 ms (1 hilo) y 13,9 ms (4 hilos) en CPU, puede ejecutarse en servidores sin GPU o en dispositivos embebidos dentro de un pipeline de TTS en tiempo real.
- Análisis de discurso en documentos largos: el bus entre frases permite resolver homógrafos cuyo acento depende de oraciones anteriores, útil en la preparación de locuciones o audiolibros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Benchmark | Metrica | Valor |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score (8L_fast ONNX) | 96,18 % |
| UK-StressBench v1.0.2 | Composite Score (Adaptive ee0.05 / 12L ONNX) | 96,36 % |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 99,47 % |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 97,81 % |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 99,69 % |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair (ee0.05 / 12L) | 81,21 % |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,90 % |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 99,77 % |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 99,58 % |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 83,00 % |
| UNLP 2025 Ukrainian Word Stress | PR#3 Macro-F1 (Doublet-Aware) | 89,21 % |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 93,57 % |
| UNLP 2025 Ukrainian Word Stress | Unambiguous Word Accuracy (8L_fast) | 99,48 % |

La model card compara además este modelo con el conjunto de profesores de 767 M de parámetros (`modern-liberta-large-uk-stressor` + `roberta-wechsel-large-uk-stressor`), que obtiene 82,72 % en UNLP 2025 y 99,55 % en OOV, frente al 83,00 % y 99,77 % declarados para `lilstressor-uk-discdepth`. Según el autor, el modelo también supera a la versión de producción `lilstressor-uk` en UNLP 2025 (83,00 % frente a 82,42 % en Disc Pair y resultados equivalentes en el resto), aunque esta última es más rápida en CPU (24,5/12,4 ms frente a 30,2/16,8 ms en modo 12L).

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en CPU y el repositorio ocupa 0,7 GB.
- GPU recomendadas: no disponible; no se especifican GPU concretas. El autor reporta latencias en CPU (Xeon) de 23,4 ms con 1 hilo y 13,9 ms con 4 hilos en modo `8L_fast`, y de 30,2 ms / 16,8 ms en modo 12L.
- Cabe en GPU de consumo: sí, por tamaño (23,28 M de parámetros), aunque no hay datos específicos de VRAM ni de GPU de consumo en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato principal); el autor menciona también PyTorch en las etiquetas. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador de tokens de este tamaño.
- Latencia y throughput: latencias declaradas en CPU Xeon de 23,4 ms (1 hilo) y 13,9 ms (4 hilos) en modo `8L_fast`; 30,2 ms (1 hilo) y 16,8 ms (4 hilos) en modo 12L. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Composite UKSB | UNLP 2025 Macro-F1 | OOV | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lilstressor-uk-discdepth` (este modelo) | 23,28 M | 96,36 % (12L) / 96,18 % (8L_fast) | 83,00 % (PR#3: 89,21 %) | 99,77 % | Apache 2.0 | ONNX, Hugging Face |
| `lilstressor-uk` | 22,61 M | 96,37 % | No disponible en la informacion | 99,77 % | Apache 2.0 | ONNX, Hugging Face |
| `modern-liberta-large-uk-stressor` (profesor) | 410,1 M | 98,88 % | No disponible en la informacion | 99,32 % | No disponible | GPU (bf16) |
| `roberta-wechsel-large-uk-stressor` (profesor) | 356,7 M | 98,44 % | No disponible en la informacion | 98,86 % | No disponible | GPU (bf16) |

El modelo se posiciona como una alternativa de investigación frente a `lilstressor-uk` (producción, más rápida en CPU) y frente a los profesores grandes, que obtienen mejor Composite en UKSB pero peor resultado en UNLP 2025 y en OOV según los datos del autor.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index; conviene reproducirlos antes de usarlos como referencia en producción.
- El modelo solo cubre ucraniano; no se declara soporte multilingüe.
- La longitud de contexto no está especificada, lo que dificulta planificar su uso en documentos muy largos.
- El rendimiento en el conjunto Discourse Cross-Sentence Strict Pair es notablemente inferior al resto (81,21 %), por lo que la desambiguación entre frases no es fiable en todos los casos.
- Al ser un clasificador de tokens, no genera texto ni mantiene conversaciones; su uso está limitado a la predicción de la sílaba tónica.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de posibles sesgos léxicos o de dominio.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del dataset de entrenamiento.
- El repositorio ocupa 0,7 GB, un tamaño considerable para un modelo de 23,28 M de parámetros, presumiblemente por incluir múltiples variantes ONNX; conviene revisar qué archivos se descargan.

## Enlaces

- Hugging Face: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Repositorio GitHub del modelo: https://github.com/skypro1111/lilstressor-uk-discdepth
- Modelo de producción relacionado: https://huggingface.co/skypro1111/lilstressor-uk
- Repositorio GitHub del modelo de producción: https://github.com/skypro1111/lilstressor-uk
- Demo en Hugging Face Space: https://huggingface.co/spaces/skypro1111/lilstressor-uk
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Profesor 1: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Profesor 2: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
