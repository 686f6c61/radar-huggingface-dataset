# skypro1111/lilstressor-uk-discdepth

## Resumen

`lilstressor-uk-discdepth` es un modelo compacto de acentuación léxica del ucraniano (detección de la sílaba tónica, pipeline `token-classification`) desarrollado por el usuario `skypro1111`. Resuelve un problema muy concreto del procesado del habla y del texto en ucraniano: asignar el acento correcto a cada palabra, incluidos homógrafos que solo se distinguen por el acento y por el contexto oracional. Con 23,28 M de parámetros, está diseñado para integrarse en pipelines de TTS, ASR post-procesado y anotación lingüística.

La versión `v21` introduce una arquitectura denominada Discourse-Depth: un núcleo compacto de 8 capas efectivas en modo rápido (`8L_fast`, fichero `model.onnx`) y hasta 12 capas efectivas mediante la reutilización recurrente de las capas intermedias `[L2..L5] × 2` (`model_12l.onnx`, salida temprana adaptativa `ee0.05`). Incorpora un módulo de atención jerárquica entre oraciones (`SentenceTopicBus`, ~0,25 M de parámetros) que aporta contexto discursivo sin entradas adicionales, y funciona de forma totalmente neuronal: sin diccionarios, sin parsers morfológicos y sin token `<unk>`.

Es relevante porque combina un tamaño lo bastante pequeño para inferencia en CPU con un rendimiento declarado por el autor del 95,59 % de puntuación compuesta en UK-StressBench v1.0.2 y 79,58 de Macro-F1 oficial en la tarea UNLP 2025 de acentuación del ucraniano, acercándose a modelos maestros de 350-410 M en homógrafos frecuentes (99,82 de Macro-F1). Se distribuye bajo licencia Apache 2.0, con etiquetado en ONNX y pesos PyTorch, y soporta únicamente ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (Discourse-Depth), con módulo jerárquico entre oraciones `SentenceTopicBus`, DiffRoPE, LocalConv y SwiGLU |
| Parametros totales | 23,28 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo opera por palabras y oraciones; no se declara una ventana numérica de tokens) |
| Tipos de cuantizacion | No disponible como listado explícito; se distribuyen variantes ONNX (`model.onnx` / 8L_fast y `model_12l.onnx`) y pesos PyTorch |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (carpeta de 0,4 GB) y PyTorch |

## Arquitectura y entrenamiento

El modelo parte de codificadores de carácter a nivel de palabra (`CharWordEncoder` y `HashNgramEmbedder`) y de una fusión por palabra (`WordFuse`, con `d_model=384`). El tronco se organiza en tres bloques: un bloque inicial `Stem` con las capas `[L0, L1]` (DiffRoPE + LocalConv + SwiGLU), un bloque intermedio de capas `[L2, L3, L4, L5]` y un bloque final `Tail` con `[L6, L7]` que alimenta la cabeza de clasificación de sílaba tónica (`StressHead`).

La innovación principal es la profundidad recurrente: en la primera pasada se ejecutan las capas `[L2..L5]`, cuyas representaciones se condensan mediante `SentenceTopicBus` (atención palabra→oración→palabra) y se propagan a `Tail` para producir una salida rápida de 8 capas (`8L_fast`). En la segunda pasada, las mismas capas `[L2..L5]` se reutilizan con inyección condicionada (`mid_loop_gate` + `mid_loop_embed`) y una actualización residual `tanh(mid_loop_alpha)`, y se vuelve a pasar por `SentenceTopicBus`, `Tail` y `StressHead` para obtener la salida efectiva de 12 capas. El entrenamiento emplea supervisión profunda sobre la primera vuelta (`loop1_aux`) y salida temprana adaptativa (`ee0.05`, que alterna entre el modo de 8 y el de 12 capas).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus, el uso de RLHF/DPO ni la receta de destilación desde los modelos maestros. El dataset asociado es `skypro1111/uk-stress-dataset`, descrito como dataset de entrenamiento abierto con garantía de "zero-leakage" respecto al benchmark.

## Capacidades

- Predicción de la sílaba tónica a nivel de palabra (POSITIVE/negativa de acento) con salida de tipo `token-classification`.
- Desambiguación de homógrafos acentuales (`homographs`) usando contexto intraoracional y entre oraciones.
- Aprovechamiento de contexto discursivo entre oraciones mediante `SentenceTopicBus` (modo 12L / `ee0.05`).
- Manejo de tokens fuera de vocabulario (OOV) y de nombres propios declarado con un 97,95 % de exactitud.
- Funcionamiento en CPU a velocidad comparable al modelo denso de 8 capas (`Dense 8L`) en modo `8L_fast`, según el autor.
- Robustez declarada frente a ruido (99,58 % de exactitud en la prueba de robustez del 8L_fast).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-turno conversacional.
- No soporta visión ni audio; el objetivo funcional es la anotación de acento para TTS/ASR.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: la salida del modelo proporciona la sílaba tónica necesaria para colocar la prominencia prosódica y reducir errores de pronunciación en voces neuronales, incluidos los homógrafos.
- Post-procesado de ASR: al transcribir ucraniano, los homógrafos acentuales generan ambigüedad léxica; el modelo reanota el acento y permite normalizar la transcripción antes de alimentar un índice o un motor de diálogo.
- Búsqueda y recuperación de texto: indexar por palabra acentuada mejora la coincidencia de consultas con acento explícito y reduce falsos negativos en corpus ucranianos sin acentuar.
- Anotación lingüística de corpus: generar etiquetado automático de acento en datasets de investigación (los 2 921 enunciados de UK-StressBench y otros corpus) usando el modo `8L_fast` en CPU para volumen alto.
- Integración en editores y herramientas de corrección ortográfica: la detección de acento diferencial en homógrafos permite sugerir la lectura correcta en un editor que de otro modo no dispondría de diccionario acentual.
- Evaluación de modelos maestros: el modelo actúa como referencia compacta contra la que comparar fine-tunings de `Modern-LiBERTa-Large` y `RoBERTa-WECHSEL-Large` en el mismo task, sin depender de un maestro de 410 M para pruebas de regresión.
- Despliegue en entornos sin GPU: con 23,28 M de parámetros y variante ONNX, puede ejecutarse en dispositivos embebidos o servidores de CPU donde un maestro de 350-410 M sería inviable por latencia o memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en `UK-StressBench v1.0.2` (skypro1111/uk-stressbench):

| Metrica | Modo / configuracion | Valor | Verificado |
|---|---|---:|---|
| Composite Score | 8L_fast ONNX | 95,59 | false |
| Composite Score | Adaptive ee0.05 | 95,60 | false |
| Head Homographs Macro-F1 | 8L_fast | 99,82 | false |
| Longtail Homographs Macro-F1 | 12L | 99,06 | false |
| Short Phrases Accuracy | 8L_fast | 99,69 | false |
| Discourse Cross-Sentence Strict Pair | ee0.05 / 12L | 75,76 | false |
| Unambiguous Word Accuracy | ee0.05 / 12L | 99,94 | false |
| OOV & Names Accuracy | no disponible | 97,95 | false |
| Robustness (Noise) Accuracy | 8L_fast | 99,58 | false |

Resultados declarados por el autor en el benchmark UNLP 2025 Ukrainian Word Stress:

| Metrica | Modo / configuracion | Valor | Verificado |
|---|---|---:|---|
| Official Macro-F1 | 8L_fast | 79,58 | false |
| PR#3 Macro-F1 | 8L_fast | 85,62 | false |
| Heteronym Accuracy | ee0.05 / 12L | 92,48 | false |
| Unambiguous Word Accuracy | ee0.05 / 12L | 99,59 | false |

Según la model card, el avance respecto a las versiones anteriores en la misma familia es de +0,67 puntos porcentuales en UK-StressBench y +0,95 en UNLP sobre `Dense 8L`, y de +5,44 puntos porcentuales en UK-StressBench y +21,82 puntos porcentuales en pares entre oraciones frente a `v17`. Todos los resultados están marcados como no verificados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: al no declarar cuantización int8/int4, la estimación por tamaño de pesos es de ~93 MB en fp32 y ~47 MB en fp16, a los que sumar el estado de activaciones del `SentenceTopicBus` y de las capas intermedias; la información disponible no da una cifra de VRAM oficial.
- GPU recomendadas: no se indica ninguna; el modelo está pensado para CPU y compite en velocidad con el denso de 8 capas en modo rápido (según el autor, incluso ligeramente más rápido en 1 hilo de CPU).
- Cabe en cualquier GPU de consumo con muy holgura (RTX 3060, RTX 4090, etc.), aunque no es el objetivo declarado.
- Opciones de despliegue: OnnxRuntime (formato principal, `model.onnx` y `model_12l.onnx`), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La única referencia cualitativa es la paridad o mejora de velocidad en CPU de `8L_fast` respecto a `Dense 8L` en un solo hilo.
- Tamaño del repositorio: 0,4 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | UKSB v1.0.2 | Head / Long / Short | DiscP (pares) | UNLP Official (PR#3) | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| `lilstressor-uk-discdepth` (este) | Discourse-Depth recurrente | 23,28 M | 95,59 % (ee0.05: 95,60 %) | 99,82 / 98,65 (12L: 99,06) / 99,69 % | 75,15 % (ee0.05: 75,76 %) | 79,58 % (85,62 %) | Apache 2.0 |
| `lilstressor-uk` | Dense 8L | 22,61 M | 94,93 % | 99,12 / 98,44 / 98,45 % | 73,94 % | 78,63 % (84,88 %) | No disponible en la información |
| `modern-liberta-large-uk-stressor` (maestro 1) | Modern-LiBERTa-Large | 410,1 M | 98,28 % | 99,82 / 98,72 / 99,07 % | 92,12 % | 81,78 % | No disponible en la información |
| `roberta-wechsel-large-uk-stressor` (maestro 2) | RoBERTa-WECHSEL-Large | 356,7 M | 98,23 % | 99,82 / 99,06 / 99,69 % | 91,52 % | 82,67 % | No disponible en la información |
| `xlmr-large-uk-stressor` | XLM-R Large | 560 M | 93,59 % (v1.0) | 99,16 / 97,40 / 99,07 % | 74,55 % | 84,85 % (90,90 %) | No disponible en la información |
| `lapa-12b-uk-stressor-lora` | Lapa-12B + LoRA bidi | 12 B | 93,69 % (v1.0) | 97,88 / 97,08 / 99,38 % | 78,79 % | 82,79 % (88,95 %) | No disponible en la información |

La comparativa muestra que el modelo compacto iguala a los maestros de 350-410 M en homógrafos frecuentes (99,82) y se queda a 2,7-3,4 puntos porcentuales en UKSB, con una brecha mayor en pares entre oraciones (75,76 frente a 91,52-92,12 de los maestros). En el benchmark UNLP, el `xlmr-large-uk-stressor` mantiene un Macro-F1 oficial superior (84,85) pese a ser de una generación anterior, lo que conviene tener presente.

## Limitaciones y advertencias

- Todos los resultados de benchmark están marcados como `verified: false`: son cifras declaradas por el autor y no han sido comprobadas de forma independiente.
- Sesgos conocidos: no se documentan análisis de sesgo lingüístico ni evaluación por variedad dialectal del ucraniano.
- Riesgo de alucinación: al ser un modelo de etiquetado, no genera texto libre; el riesgo se manifiesta como asignación errónea de acento en palabras OOV, nombres propios y homógrafos poco frecuentes, con una exactitud declarada del 97,95 % en OOV y nombres.
- Limitación idiomática: soporta solo ucraniano (`uk`), sin cobertura multilingüe.
- Limitación de contexto: el `SentenceTopicBus` opera entre oraciones, pero la configuración más exigente (Discourse Cross-Sentence Strict Pair, `ee0.05`/12L) baja al 75,76 % de exactitud, por lo que el rendimiento en desambiguación entre oraciones es sensiblemente inferior al intraoracional.
- Repositorio con 0 descargas y 0 likes en el momento de creación, lo que indica ausencia de validación comunitaria y de soporte activo.
- No se declara compatibilidad de la variante `model_12l.onnx` con todos los runtimes ONNX ni con exportadores de plataformas móviles; conviene verificarla antes de un despliegue en producción.
- La licencia es Apache 2.0, sin restricción declarada para uso comercial, pero la model card no detalla las condiciones del dataset de entrenamiento asociado (`skypro1111/uk-stress-dataset`), que conviene revisar por separado.
- Al no haber resultados oficiales de latencia ni throughput, el rendimiento en CPU debe medirse en el entorno objetivo antes de fijar presupuestos de producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Modelo denso de referencia: https://huggingface.co/skypro1111/lilstressor-uk
- Maestro Modern-LiBERTa-Large: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Maestro RoBERTa-WECHSEL-Large: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Maestro XLM-R Large: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Adaptador Lapa-12B LoRA: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Exportación en inglés de la model card: https://huggingface.co/skypro1111/lilstressor-uk-discdepth/blob/main/README.en.md
- Benchmark UNLP 2025 Ukrainian Word Stress: referenciado en la model card con el identificador `unlp2025`; no se aporta URL directa en la información disponible.
