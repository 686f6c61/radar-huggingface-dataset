# todo1111/drawing-ocr-reader-z30

## Resumen

drawing-ocr-reader-z30 es un modelo de OCR especializado en recortes de planos de ingenieria, desarrollado por el usuario todo1111. Se trata de un ajuste fino (LoRA r16 fusionado en los pesos) del modelo base Qwen/Qwen3.5-2B, con 2.213.241.664 parametros. Su tarea concreta es leer un recorte de plano y devolver un JSON con la forma `{"type": ..., "text": ...}`, clasificando cada elemento (tolerancias, GD&T, datum, diametros, etc.) y transcribiendo su texto.

El modelo es relevante porque aborda un nicho muy especifico: la extraccion estructurada de anotaciones tecnicas en planos de ingenieria, un paso critico en pipelines de digitalizacion CAD y control de calidad. La version z30 reduce la pregunta a una sola linea (frente a los 2.448 caracteres de z29a), mejora la precision en simbolos GD&T y datum, y mantiene un formato de salida fijo y verificable.

La licencia Apache 2.0 y el tamano compacto (2B) permiten desplegarlo en hardware modesto, aunque el modelo esta entrenado exclusivamente con datos sinteticos generados a partir de piezas de Zero-to-CAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-2B) con LoRA r16 fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con preguntas en ingles y salidas JSON) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 4.4 GB |
| Tipo de ajuste | LoRA r16 fusionado en los pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA de rango 16, cuyos adaptadores se fusionan en los pesos finales. El entrenamiento se realizo exclusivamente con planos sinteticos generados a partir de piezas de Zero-to-CAD: tres lotes del generador v28 y tres lotes del generador v30, sumando 26.790 lineas, durante una epoca. Se aplico aumento de datos de letra pequena con probabilidad 0.6 y escalado entre el 30% y el 100%.

Las innovaciones destacables de la version z30 respecto a z29a incluyen: la reduccion de la pregunta a una unica linea (antes 2.448 caracteres / 702 tokens), la disminucion de tolerancias de un solo lado (Φ70 -0.003) a aproximadamente 1 de cada 10 recortes, la inclusion de dimensiones sin tolerancia en letra pequena (Φ10, 42.5, R3, con Φ como dia y R como radius), la conversion de la mayoria de tolerancias en letra pequena a valores 0.x (solo un 10% en 0.0x) y la representacion de tolerancias geometricas escritas con texto (PARALLELISM 0.1 | C, STRAIGHTNESS 0.02) en cerca del 30% de las casillas. Se mantienen las heuristicas de `unreadable` basadas en la altura de la letra y el recorte de cuadros de datum.

## Capacidades

- Lectura de recortes de planos de ingenieria y devolucion de JSON estructurado con campos `type` y `text`.
- Clasificacion de anotaciones en categorias como tol (tolerancias), gdt (tolerancias geometricas), datum, dia (diametros) y unreadable.
- Transcripcion de tolerancias numericas, incluidas de un solo lado y valores 0.x.
- Reconocimiento de tolerancias geometricas escritas en texto (PARALLELISM, STRAIGHTNESS) y de cuadros de datum.
- Deteccion de elementos ilegibles mediante heuristicas de altura de letra y recorte.
- Diferenciacion de caracteres individuales confundibles.
- No dispone de tool calling, function calling, modo de razonamiento, vision general ni capacidades de agente; el modelo trabaja con una unica pregunta fija en ingles y salida JSON.
- El modelo debe usarse con el pensamiento desactivado y temperature 0.

## Casos de uso

- Digitalizacion de planos de ingenieria: el modelo lee recortes individuales de anotaciones y devuelve JSON con tipo y texto, lo que permite poblar bases de datos estructuradas a partir de planos escaneados.
- Control de calidad en fabricacion: integrado en un pipeline que recorta cada anotacion de un plano y valida tolerancias (tol, gdt, dia) contra especificaciones de inspeccion.
- Extraccion de tolerancias geometricas: identifica cuadros GD&T escritos en texto y los convierte en campos estructurados para sistemas de gestion de calidad.
- Reconocimiento de datum: clasifica y transcribe referencias de datum con alta precision (100% en la validacion sintetica de z30).
- Migracion a CAD: alimenta un conversor que reconstruye dimensiones y tolerancias de planos antiguos en formato digital.
- Deteccion de elementos ilegibles: marca anotaciones como `unreadable` para revision manual, reduciendo el riesgo de errores silenciosos en la digitalizacion.
- Validacion de pipelines de OCR: sirve como modelo de referencia en pruebas de extraccion de anotaciones sobre planos sinteticos.

## Benchmarks y rendimiento

Resultados en validacion sintetica con el generador v30 (50 imagenes), porcentaje de acierto en tipo y texto simultaneamente (recorte limpio / recorte degradado):

| Categoria | z28b | z29a | z30 (este modelo) |
|---|---|---|---|
| Global | 93.2 / 91.6 | 93.8 / 93.3 | 94.5 / 93.6 |
| tol | 87.9 / 89.3 | 90.1 / 90.2 | 91.0 / 91.5 |
| gdt | 92.0 / 93.1 | 91.5 / 93.1 | 97.7 / 95.6 |
| datum | 98.0 / 97.4 | 98.0 / 96.1 | 100 / 100 |
| dia | 86.3 / 84.4 | 84.3 / 86.7 | 92.2 / 91.1 |

Errores especificos contabilizados (limpio / degradado):

| Error | z28b | z29a | z30 |
|---|---|---|---|
| Tolerancia de un solo lado creada | 0 / 0 | 4 / 2 | 0 / 0 |
| Tolerancia inventada en dimension sin tolerancia | 2 / 2 | 4 / 2 | 2 / 1 |
| Valor 0.0x creado | 9 / 4 | 4 / 4 | 3 / 5 |
| Elemento legible marcado como unreadable | 21 / 20 | 4 / 5 | 1 / 7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.213.241.664 parametros, en FP16 rondaria unos 4,4 GB de pesos, y en cuantizacion de 4 bits aproximadamente 1,2-1,5 GB.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas en cuantizacion reducida.
- Opciones de despliegue: no disponible en la informacion; al ser un modelo safetensors de Qwen3.5-2B, seria compatible con frameworks estandar para transformers, vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B tiene 2B parametros y licencia Apache 2.0, pero no se han publicado datos comparativos de rendimiento frente a otros OCR de planos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drawing-ocr-reader-z30 | 2.213.241.664 | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 (segun modelo base) | Hugging Face |
| Alternativas OCR de planos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con planos sinteticos de Zero-to-CAD; el rendimiento sobre planos reales no esta validado y puede degradarse.
- La validacion se realizo con solo 50 imagenes del generador v30, por lo que las metricas tienen alta varianza.
- El modelo espera una pregunta fija en ingles, literal: `Read the middle item of this drawing crop. Output JSON {"type","text"}.`; desviarse de ese formato puede degradar la salida.
- Debe usarse con el pensamiento desactivado y temperature 0; no se garantiza el comportamiento con otras configuraciones.
- Riesgo de alucinacion en tolerancias: en la validacion se inventaron tolerancias en dimensiones sin tolerancia (2/1 casos) y valores 0.0x (3/5 casos).
- En recortes degradados se marco como `unreadable` un elemento legible en 7 de 50 casos.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B impone sus propios terminos que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Zero-to-CAD (mencionado como fuente de datos sinteticos): no disponible como enlace en la informacion proporcionada.
