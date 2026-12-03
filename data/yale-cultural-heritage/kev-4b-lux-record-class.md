# yale-cultural-heritage/kev-4b-lux-record-class

## Resumen

kev-4b · LUX records es un adaptador PEFT LoRA sobre `Qwen/Qwen3.5-4B-Base` (continuado desde el adaptador `jaredpalmer/kev-4b`) especializado en clasificar registros de LUX, la plataforma de descubrimiento de colecciones de la Universidad de Yale. Dado un registro descrito como texto (nombres, notas, clasificaciones, padres, fechas y lugares), el modelo estima a qué clase pertenece: persona, grupo, lugar, concepto, evento u obra u objeto. El problema que aborda es el de los registros mal clasificados en LUX, que heredan su tipo del fichero de autoridad de procedencia: una batalla que llega como encabezamiento de materia de la Library of Congress acaba entre los conceptos, un idioma entre los lugares, un artista entre los conceptos.

El modelo no genera texto libre: responde a una pregunta tipo *Choice* con una distribución de probabilidad sobre seis opciones, siguiendo el paradigma de los modelos kev. Se entrenó exclusivamente con registros sintéticos (11.612 en esta segunda ronda, de los cuales 7.054 se añadieron tras evaluar la primera versión sobre registros reales de LUX). Los registros reales se usaron únicamente para puntuar el modelo y para identificar los errores de la primera ronda, no para entrenar.

Es relevante por su enfoque de dominio muy específico (patrimonio cultural, registros de autoridad, datos enlazados) y por su metodología de entrenamiento con datos sintéticos auditados sin modelo, lo que lo convierte en un caso interesante para quienes trabajan en clasificación de metadatos y control de calidad de catálogos. La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador PEFT LoRA r16 / α32 y cabeza de puntero ajustada (kev) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los registros de LUX están en inglés, pero no se declara soporte multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) y `head.pt` (checkpoint kev con cabeza de puntero y temperatura) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B-Base` (revisión `1001bb4d…`) y aplica un adaptador LoRA de rango 16 y alpha 32, continuado desde el adaptador publicado `jaredpalmer/kev-4b`. Sobre esa base, el framework kev añade una cabeza de puntero que convierte los estados ocultos en una distribución sobre las opciones de la pregunta, con una temperatura reajustada de T = 1,906 ajustada sobre preguntas *Choice*. La decisión se formula como una pregunta (`Which class of record is this?`) con seis opciones descritas textualmente, y el modelo devuelve una probabilidad por opción.

El entrenamiento se realizó con `system1-finetune-bench` sobre 11.612 registros sintéticos generados por `gemini-3.8-flash` y verificados sin modelo (forma del nombre, campos admisibles por clase, fechas, repeticiones). Los registros cubren 78 *kinds*, es decir, una clase en una de las formas en que LUX la almacena (por ejemplo, una batalla como encabezamiento de materia, una conferencia como la entrada el fichero de nombres, o una localidad de recolección tal como la escribe un museo de historia natural), ponderadas hacia las formas que LUX tiende a clasificar mal y con pares de aspecto similar al otro lado de la frontera entre clases. La primera ronda usó 4.576 registros y está disponible en la etiqueta `g1`; la segunda añadió 7.054, en su mayoría nombres escuetos. El texto de entrada omite deliberadamente el tipo del registro, su URI y sus enlaces a otros ficheros de autoridad, precisamente las señales que causan la clasificación errónea original.

## Capacidades

- Clasificación de registros de LUX en seis clases: `person`, `group`, `place`, `concept`, `event`, `work_or_object`.
- Salida probabilística calibrada por opción (temperatura ajustada a T = 1,906), no una etiqueta única sin incertidumbre.
- Procesamiento de registros textualizados con un esquema fijo de campos: nombre principal, hasta 8 nombres alternativos, hasta 3 notas de 300 caracteres, hasta 8 clasificaciones, hasta 4 padres, hasta 4 personas, fechas y lugares normalizados, y coordenadas.
- Manejo de fechas de varios tipos (`born`, `died`, `formed`, `dissolved`, `began`, `ended`, `active`, `made`) y lugares (`born at`, `died at`, `formed at`, `dissolved at`, `took place at`, `active at`, `lived at`, `made at`).
- Integración como workflow de decisión en el motor chai (`workflow-record-class.json`).
- Cliente de LUX incluido (`lux_record.py`) para recuperar y renderizar registros reales desde la API, con caché y límite de una petición por segundo.
- No soporta generación de texto libre, tool calling, agentes ni visión: es un modelo de decisión de una sola pregunta con opciones fijas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de calidad del catálogo de LUX: ejecutar el modelo sobre los registros existentes y marcar como revisables aquellos en los que la clase predicha difiere de la clase asignada, priorizando los casos de mayor probabilidad en la clase alternativa.
- Detección de registros mal tipificados por herencia de fichero de autoridad: identificar batallas archivadas como conceptos, idiomas archivados como lugares o artistas archivados como conceptos, usando las descripciones de clase con las que se entrenó el modelo.
- Enriquecimiento de metadatos en pipelines de ingesta: clasificar registros nuevos antes de asignarles un tipo definitivo, como paso previo a la validación humana.
- Investigación sobre datos sintéticos para dominios especializados: el modelo sirve como caso de estudio reproducible de entrenamiento exclusivamente sintético con evaluación sobre datos reales, dado que la primera ronda (`g1`) y la segunda están publicadas y comparadas.
- Clasificación de registros de otras instituciones con esquemas de autoridad similares (Library of Congress, ficheros de nombres, autoridades de museos), siempre que se transformen al formato textual esperado.
- Prototipado de asistentes de catalogación: mediante `workflow-record-class.json` y `classify_lux_record.py`, un catalogador puede consultar la clase sugerida de un registro por su dirección o como texto pegado, con la probabilidad asociada.
- Control de consistencia entre clases hermanas: al disponer de pares de formas de aspecto similar en el entrenamiento, el modelo ayuda a distinguir un tipo de evento de un tema sobre un evento, o una localidad de recolección de un lugar geográfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el archivo `s1bench-metrics.json` contiene los resultados zero-shot y ajustados del entrenamiento, y que la tabla de resultados compara la primera y la segunda ronda sobre registros reales, incluida la métrica `real-third-unjudged` (concordancia con la clase asignada por LUX), pero los valores numéricos no se incluyen en la información proporcionada. No se deben inferir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo base de 4B en precisión de 16 bits requiere aproximadamente 8 GB solo para los pesos, más el adaptador LoRA (0,3 GB de repositorio) y la cabeza de puntero; en cuantización de 8 bits o 4 bits las necesidades bajan, pero no se han publicado cifras oficiales para este adaptador.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar ejecución en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100) para lotes grandes, pero esto no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 16-24 GB en precisión reducida, pero no hay confirmación oficial.
- Opciones de despliegue: el modelo se carga con el código propio de kev y PEFT; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El pipeline declarado es `text-classification` con librería `peft`.
- Latencia y throughput: no disponibles. El cliente de LUX incluido limita a una petición por segundo contra la API de LUX, lo que condiciona la evaluación por lotes sobre registros reales, pero no la inferencia local.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de registros de patrimonio cultural ni resultados frente a alternativas. El único punto de comparación documentado es la primera ronda del propio modelo (etiqueta `g1`, 4.576 registros sintéticos), frente a la segunda ronda (11.612 registros), sin cifras numéricas en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: aunque los registros fueron verificados sin modelo, la distribución sintética puede no cubrir toda la variabilidad de los registros reales de LUX, especialmente en campos poco representados.
- El modelo solo distingue seis clases agregadas, no los dieciséis tipos de registro de LUX; la correspondencia entre ambas taxonomías debe gestionarse externamente.
- La entrada omite el tipo, el URI y los enlaces a ficheros de autoridad; si el texto se construye incorrectamente (por ejemplo, incluyendo el tipo), la predicción pierde validez.
- Riesgo de alucinación: al ser un modelo de elección con opciones fijas, no genera texto libre, pero puede asignar alta probabilidad a una clase incorrecta en registros ambiguos o con campos escasos (los nombres escuetos, añadidos en la segunda ronda, son precisamente el caso difícil).
- Idiomas: no se declara soporte multilingüe; los registros en idiomas distintos del inglés pueden degradar el rendimiento.
- Sesgos conocidos: no documentados en la información disponible; la ponderación de los datos hacia las formas que LUX clasifica mal puede sobrerepresentar ciertos tipos de error.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B-Base y el adaptador previo `jaredpalmer/kev-4b` pueden tener sus propias condiciones que deben verificarse.
- Para producción: conviene usar el modelo como señal de revisión (marcar discrepancias con la clase asignada), no como sustituto de la validación humana, dado que no hay benchmarks publicados en la información disponible.
- La temperatura de calibración (T = 1,906) se ajustó sobre preguntas *Choice*; recalibrar si se cambia el conjunto de opciones o las descripciones.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yale-cultural-heritage/kev-4b-lux-record-class)
- [Primera ronda del modelo (etiqueta g1)](https://huggingface.co/yale-cultural-heritage/kev-4b-lux-record-class/tree/g1)
- [Modelo base kev-4b](https://huggingface.co/jaredpalmer/kev-4b)
- [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- [LUX, plataforma de colecciones de Yale](https://lux.collections.yale.edu)
- [system1-finetune-bench](https://github.com/yale-ch/system1-finetune-bench)
- [chai-engine](https://github.com/yale-ch/chai-engine)
