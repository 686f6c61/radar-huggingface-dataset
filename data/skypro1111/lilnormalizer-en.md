# skypro1111/lilnormalizer-en

## Resumen

lilnormalizer-en (v3) es un normalizador de texto inglés para síntesis de voz (TTS) desarrollado por skypro1111. Su función es convertir texto no estándar (cifras, fechas, horas, divisas, unidades, direcciones, IPv4, URL, correos, emojis, numerales romanos, etc.) en su forma verbalizable, que es lo que un motor TTS necesita pronunciar correctamente. No es un modelo de lenguaje generativo general: es un pipeline neuronal puro de carácter para una tarea concreta de normalización.

El modelo tiene 13.039.846 parámetros repartidos en tres partes (encoder, planificador de morfología y decodificador) y se entrenó sin preprocesado por expresiones regulares ni tokens desconocidos. Se distribuye con pesos PyTorch (52,23 MB) y exportaciones ONNX (encoder, spans y decoder_step) que permiten inferencia en CPU sin PyTorch y ejecución 100 % local en navegador mediante WebAssembly SIMD con onnxruntime-web.

Es relevante para quienes construyen pipelines de TTS o de lectura en voz alta en inglés y quieren evitar la fragilidad y el mantenimiento de reglas regex, además de poder desplegar la normalización en el cliente (navegador) con un tamaño de repositorio de 0,1 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal a nivel de carácter en 3 partes: Transformer encoder de 6 capas con posición relativa + CRF lineal BIOES + clasificador de spans de 28 clases; planificador de morfología a nivel de span; decoder autorregresivo de caracteres de 6 capas con KV-cache |
| Parametros totales | 13.039.846 (Parte 1: 5,59 M; Parte 2: 0,74 M; Parte 3: 6,70 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de contexto de ±48 caracteres alrededor de cada span detectado en la Parte 3; los spans se detectan sobre la secuencia completa de caracteres |
| Tipos de cuantizacion | No disponible (los artefactos publicados son FP32: encoder ONNX, spans ONNX y decoder_step ONNX; checkpoint PyTorch de inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (el dataset de entrenamiento y evaluación es CC-BY-4.0) |
| Formato de pesos | PyTorch (pytorch/best.pt, 52,23 MB), ONNX (encoder.onnx, spans.onnx, decoder_step.onnx; opset 17, FP32) y ejecución en navegador vía WebAssembly SIMD con onnxruntime-web |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres partes a nivel de carácter, sin tokenizador externo ni expresiones regulares. La Parte 1 (5,59 M parámetros) es un encoder Transformer de 6 capas con posiciones relativas, seguido de un CRF lineal con etiquetado BIOES y un clasificador de spans de 28 clases; las palabras planas fuera de los spans detectados se copian literalmente. La Parte 2 (0,74 M parámetros) es un planificador a nivel de span que predice número y modo de lectura (cardinal, ordinal, dígito a dígito, letra a letra, hora en formato de 24 horas, verbalización de símbolos, eliminación, etc.). La Parte 3 (6,70 M parámetros) es un decoder autorregresivo de caracteres de 6 capas con KV-cache, condicionado a una ventana de ±48 caracteres alrededor de cada span detectado.

El entrenamiento no usa preprocesado por regex ni tokens desconocidos. El conjunto de datos consta de 412.230 filas en la versión v3, construido de forma iterativa: 356.841 filas base en v1 (70.000 pasos), más 40.389 correcciones de auditoría y de lenguas cruzadas en v2 (20.000 pasos con warm-start) y 15.000 correcciones quirúrgicas en v3 (15.000 pasos con warm-start), con un 0 % de fuga del conjunto de evaluación según el autor. Los tipos de span cubiertos incluyen divisas, fechas, horas, unidades atributivas y predicativas, años de cuatro cifras frente a recuentos, límites entre dos frases del tipo unidad + dígito, numerales romanos frente al pronombre "I", rangos de unidades compuestas, álgebra de letras, direcciones postales, IPv4, URL, correos, teléfonos, emojis, hashtags y alargamientos. No se documenta en la información disponible el uso de RLHF o DPO; el registro de métricas de entrenamiento está en pytorch/metrics.jsonl (0 a 15.000 pasos).

## Capacidades

- Normalización de texto para TTS en inglés: conversión de cifras, divisas, porcentajes, fechas, horas y números ordinales a su forma verbalizable.
- Detección de spans mediante etiquetado BIOES con CRF y clasificación en 28 clases; copia literal del texto fuera de los spans.
- Planificación de modo de lectura: cardinal, ordinal, dígito a dígito, letra a letra, hora 24 h, verbalización de símbolos y eliminación de elementos no verbalizables.
- Desambiguación de unidades atributivas frente a predicativas (por ejemplo, "a 1,200 sq ft studio" frente a "15 ft").
- Desambiguación de años de cuatro cifras frente a recuentos ("Summer 2025" frente a "2025 fans"), de numerales romanos frente al pronombre "I" ("Type II" frente a "I") y de abreviaturas (fps, mi, in, hr, approx., etc., meses abreviados, 9/11).
- Manejo de límites entre dos frases con el patrón unidad + dígito sin tragarse el punto.
- Normalización de rangos de unidades compuestas ("50-100 Mbps", "11.0 m/s") y de álgebra de letras ("x² + y² = z²").
- Normalización de direcciones postales ("Dr. Chang" en "Lakeview Dr. SW"), IPv4, URL, correos electrónicos y teléfonos.
- Normalización de emojis, hashtags y alargamientos (multi-span).
- Ejecución en tres entornos: PyTorch, ONNX en CPU sin PyTorch y WebAssembly SIMD 100 % local en navegador con onnxruntime-web.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de una sola tarea de normalización de texto.

## Casos de uso

- Pipeline de TTS en producción: antes de enviar texto a un sintetizador (por ejemplo, un motor neuronal de voz), lilnormalizer-en transforma cifras, fechas, divisas y unidades en palabras pronunciables; al ser un pipeline de carácter específico de la tarea, evita las reglas regex frágiles y se ejecuta en CPU.
- Lectura en voz alta en el navegador: con las exportaciones ONNX y onnxruntime-web, la normalización ocurre íntegramente en el cliente mediante WebAssembly SIMD, sin enviar el texto a un servidor, algo adecuado para aplicaciones de accesibilidad o lectura de documentos confidenciales.
- Normalización de direcciones y datos de contacto: maneja "Dr. Chang" en "Lakeview Dr. SW", IPv4, URL, correos y teléfonos, útil en lectores de correo o asistentes de voz que leen fichas de contacto y direcciones.
- Generación de audiolibros y locución de noticias: los patrones de año frente a recuento ("Summer 2025" frente a "2025 fans"), horas en formato 24 h y abreviaturas de meses y unidades permiten una lectura correcta en textos periodísticos con datos numéricos densos.
- Verbalización de contenido técnico y científico: rangos de unidades compuestas ("50-100 Mbps", "11.0 m/s") y álgebra de letras ("x² + y² = z²") son útiles en tutoriales, vídeos técnicos y material educativo locutado.
- Sistemas embebidos y de bajo consumo: con 13,04 M parámetros y artefactos ONNX de 21,45 MB (encoder), 7,76 MB (spans) y 25,01 MB (decoder), cabe en dispositivos sin GPU y en entornos donde no se puede desplegar un LLM.
- Limpieza de datos para entrenamiento de TTS: normalizar y auditar corpus ingleses antes de entrenar un modelo de voz, usando el dataset de referencia y las métricas publicadas como criterio de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluación | Métrica | Valor |
|---|---|---|
| Conjunto de validación (2.000 frases) | Sentence Exact Match | 97,40 % |
| Conjunto de validación (2.000 frases) | Span Boundary F1 | 98,90 % |
| gold_eval_en (500 frases de referencia sin solapamiento) | Exact Match | 90,60 % |
| benchmark_en_v1 (240 frases adversarias multidominio) | Strict Exact Match | 75,00 % |

Progresión publicada por el autor entre versiones:

| Versión | Datos de entrenamiento | val (2k) | gold_eval_en (500) | benchmark_en_v1 (240) |
|---|---|---:|---:|---:|
| v1 | 356.841 filas base (70k pasos) | 97,61 % | 69,60 % | 51,25 % |
| v2 | +40.389 correcciones (20k warm-start) | 97,60 % | 83,80 % | 66,25 % |
| v3 | +15.000 correcciones quirúrgicas (412.230 total, 15k warm-start) | 97,40 % | 90,60 % | 75,00 % |

Paridad de exportación declarada por el autor: las exportaciones ONNX presentan max_diff=7,63e-6 (encoder), 3,43e-5 (spans) y 1,34e-5 (decoder_step) frente a PyTorch, y 12 de 12 sondas multi-span difíciles producen resultados idénticos entre PyTorch y ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 13,04 M parámetros (52,23 MB en pesos FP32); no requiere GPU para inferencia y puede ejecutarse íntegramente en CPU. No se publican mediciones de memoria pico.
- GPU recomendadas: no se especifican; cualquier GPU sirve para PyTorch, pero el diseño del modelo está orientado a CPU y navegador.
- Cabe en GPU de consumo: sí, con un margen amplio, al ser un modelo de decenas de megabytes; no es necesario ningún acelerador dedicado.
- Opciones de despliegue: PyTorch, ONNX Runtime en CPU sin dependencia de PyTorch y onnxruntime-web con WebAssembly SIMD en navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los modelos comparables más comunes en esta tarea (normalizadores basados en reglas o en bibliotecas de TTS) no tienen datos de benchmarks ni especificaciones en la información proporcionada, por lo que no es posible construir una tabla comparativa con cifras verificables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lilnormalizer-en (v3) | 13,04 M | Span + ventana de ±48 caracteres | Apache-2.0 | PyTorch y ONNX en Hugging Face |
| Alternativas de normalización basada en reglas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo cubre inglés ("en"); no se ha entrenado ni evaluado para otros idiomas, aunque el autor publica variantes independientes para ucraniano, español y polaco.
- Todas las métricas son declaradas por el autor y están marcadas como no verificadas; la evaluación más exigente (benchmark adversario de 240 frases) baja al 75,00 % de coincidencia exacta estricta, lo que indica errores apreciables en casos difíciles.
- La ventana de contexto de la Parte 3 es de ±48 caracteres alrededor de cada span; spans o contextos más amplios podrían superar esa ventana.
- Riesgo de errores de desambiguación en casos ambiguos (por ejemplo, numerales romanos frente a letras, años frente a recuentos, abreviaturas) por la naturaleza determinista del planificador de lectura.
- No es un modelo generativo general: no sirve para generación libre, razonamiento, código, visión ni tool calling, pese a la etiqueta pipeline_tag "text-generation" de la ficha de Hugging Face (es una etiqueta de catálogo, no una capacidad real).
- Licencia Apache-2.0 para el modelo, con uso comercial permitido; el dataset asociado skypro1111/lilnormalizer-en-dataset usa CC-BY-4.0, por lo que exige atribución si se redistribuye.
- En el momento de la consulta el repositorio no tiene descargas ni "likes" registrados y su tamaño es de 0,1 GB; conviene validar la versión sobre los propios datos antes de usarlo en producción.
- No se dispone de datos de cuantización, latencia ni throughput, por lo que cualquier planificación de rendimiento debe medirse en el entorno real de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-en
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-en-dataset
- Demo interactiva multilingüe en navegador (WASM): https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=en
- Variante en ucraniano: https://huggingface.co/skypro1111/lilnormalizer-uk
- Variante en español: https://huggingface.co/skypro1111/lilnormalizer-es
- Variante en polaco: https://huggingface.co/skypro1111/lilnormalizer-pl
