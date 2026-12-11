# Ranjeet/genesis-gemma-e021-adapter

## Resumen

Genesis-gemma-e021-adapter es un adaptador LoRA de rango 8 desarrollado por el usuario Ranjeet (equipo @ranjeetds) para el modelo base google/gemma-4-E2B-it. Se trata de un artefacto de investigación creado para la competición White Circle Halo, en la pista `ft-gemma`, y su propósito declarado es una tarea muy concreta de extracción de columnas en ficheros CSV: extraer una columna nombrada como una única lista ordenada, preservando los valores vacíos explícitos y aplicando un valor de relleno a los campos ausentes.

El adaptador se entrenó con White Circle Halo 1.3.0 y se presenta como la primera semilla de entrenamiento cualificada, seleccionada por criterio cronológico. Existe un segundo adaptador entrenado de forma independiente que el autor conserva como evidencia de replicación. Ambos checkpoints usan LoRA de rango 8 sobre las proyecciones query y value, con BF16 y semilla 13877 en el caso del adaptador propuesto.

La relevancia de este artefacto es limitada y muy específica: no es un modelo de propósito general ni pretende serlo. El propio autor advierte que para un parseo de CSV de calidad producción debe usarse un lector determinista, y que el estudio no establece retención técnica amplia ni de formato libre. Es, por tanto, un objeto de interés para quienes sigan la competición o investiguen adaptadores LoRA sobre tareas estructuradas de extracción de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-E2B-it) |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones query y value del modelo base google/gemma-4-E2B-it. El entrenamiento se realizó con White Circle Halo 1.3.0 sobre la revisión del modelo base `4adf15748de9e1a0097b6274cee9c15836c41c37`, en precisión BF16 y con semilla 13877. El autor indica que se entrenó un segundo adaptador de forma independiente como evidencia de replicación, con una semilla distinta.

La tarea de entrenamiento es de extracción estructurada: dado un CSV, extraer una columna nombrada como una lista ordenada, preservando los valores vacíos explícitos y aplicando un valor de relleno especificado por el llamante a los campos ausentes. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema LoRA.

## Capacidades

- Extracción de una columna nombrada de un CSV como lista ordenada, preservando valores vacíos explícitos.
- Aplicación de un valor de relleno especificado por el llamante a los campos ausentes.
- Generación de texto y razonamiento heredados del modelo base Gemma-4-E2B-it (no evaluados de forma específica en el adaptador).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Extracción de columnas en pipelines de datos de investigación: el adaptador puede usarse para extraer una columna concreta de un CSV como lista ordenada, respetando vacíos explícitos, en flujos donde el parseo se valida después con un lector determinista.
- Prototipado de tareas de extracción estructurada sobre Gemma: sirve como punto de partida para experimentar con adaptadores LoRA de bajo rango en tareas de manipulación de tablas.
- Evaluación comparativa de adaptadores en competiciones: útil como referencia en la pista `ft-gemma` de White Circle Halo para comparar semillas y configuraciones de entrenamiento.
- Estudio de replicación de entrenamientos: el par de adaptadores (semilla principal y semilla de replicación) permite analizar la variabilidad de resultados entre semillas en tareas de extracción.
- Análisis de robustez frente a estructuras CSV diversas: el autor reporta métricas sobre seis estructuras CSV más amplias, lo que permite estudiar dónde falla el modelo (confusión entre líneas físicas y registros, delimitadores, comillas embebidas).
- Docencia e investigación sobre límites de los LLM en parseo de datos: el adaptador y sus resultados ilustran por qué conviene usar parsers deterministas en producción y qué tipo de errores comete un LLM en esta tarea.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Base | Diferencia |
|---|---|---|---|
| Panel fresco in-contract (96 casos, decodificacion greedy emparejada) | 46/96 exact | 74/96 exact | no disponible como porcentaje |
| Replicacion fresca con segunda semilla (panel propio de 96 casos) | 29/96 exact | 65/96 exact | no disponible como porcentaje |
| OpenBookQA (320 casos, etiquetas de eleccion forzada) | 238/320 | 236/320 | +0,625 pp (diferencia inferior unilateral del 95 %: −1,25 pp) |
| GSM8K (320 casos, etiquetas de eleccion forzada) | 118/320 | 120/320 | −0,625 pp (diferencia inferior unilateral del 95 %: −3,75 pp) |
| Seis estructuras CSV amplias (96 casos) | 0/96 exact | 0/96 exact | respuestas aceptadas por parser: 93 frente a 32 |

Los paneles in-contract comparten estructura de filas con el entrenamiento, según advierte el autor. Las diferencias inferiores unilaterales del 95 % en OpenBookQA y GSM8K quedan por encima del margen registrado de −5 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base google/gemma-4-E2B-it mediante la librería `peft`; no se documentan opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genesis-gemma-e021-adapter | LoRA rango 8 sobre Gemma-4-E2B-it | no disponible | 46/96 exact en panel in-contract | apache-2.0 | Hugging Face (0 descargas) |
| Adaptador de replicación (segunda semilla) | LoRA rango 8 sobre Gemma-4-E2B-it | no disponible | 29/96 exact en su panel | no disponible | No publicado como artefacto independiente en la información disponible |
| Modelo base google/gemma-4-E2B-it | no disponible | no disponible | 74/96 exact en el mismo panel | Apache 2.0 (según la model card) | Hugging Face |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma competición.

## Limitaciones y advertencias

- El propio autor recomienda usar un lector determinista para parseo de CSV de calidad producción; el modelo puede confundir líneas físicas con registros, manejar mal delimitadores y comillas embebidas, o confundir valores ausentes con valores vacíos.
- En seis estructuras CSV más amplias, tanto el adaptador como el base obtuvieron 0/96 exact; el adaptador solo mejoró las respuestas aceptadas por el parser (de 32 a 93), no la corrección exacta.
- Los paneles in-contract comparten estructura de filas con el entrenamiento, por lo que los resultados pueden no generalizar a datos fuera de contrato.
- El estudio no establece retención técnica amplia ni de formato libre; las evaluaciones de OpenBookQA y GSM8K usan etiquetas de elección forzada bajo interfaces idénticas base/adaptador.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma o contexto más allá de las advertencias anteriores.
- La licencia del adaptador es apache-2.0, pero el modelo base se distribuye bajo Apache 2.0 según la model card; cualquier exportación autorizada debe incluir la licencia y atribución del modelo upstream.
- El archivo de revisión privado contiene el adaptador y su configuración solo cuando se designa explícitamente como bundle de artefacto local restringido.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o es de tamaño despreciable.

## Enlaces

- Hugging Face: https://huggingface.co/Ranjeet/genesis-gemma-e021-adapter
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
