# stdlogits/drowse-web-olmicro-810m-base

## Resumen

drowse-web-olmicro-810m-base es una conversión cuantizada del modelo base `allenai/olmicro-810m-base` (810 millones de parámetros) publicada por el usuario stdlogits para su uso en drowse.ai, una aplicación que ejecuta el modelo en el dispositivo del usuario a través de WebGPU y que lee y dirige la generación en tiempo real. El modelo se distribuye como artefacto para navegador, no como un modelo de uso general: el propio autor indica que debe instalarse a través de drowse.ai, cuyo catálogo fija cada descarga a una revisión inmutable del repositorio y verifica el digest SHA-256 de cada archivo.

El repositorio contiene los pesos, el tokenizador y el "core geometry pack" (estadísticas neutras y las variedades de concepto por defecto para cada contexto). Los pesos están cuantizados a 4 bits (`q4f32_1`: pesos de 4 bits con cómputo en float32), se usan con contexto de 2048 y 4096 tokens y se ejecutan con el motor WebGPU `melatonin`, también de stdlogits. Laplace licencia es una mezcla de licencias por componente (`mixed-artifact-licenses`), detallada en el archivo LICENSES.md del repositorio.

Su relevancia es de nicho: sirve a proyectos de interpretabilidad y ejecución de LLM en navegador con WebGPU, no como modelo generalista de texto. El repositorio ocupa 0,8 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según referencia del autor a `a_proj` y `b_proj`); 15 capas citadas en los packs de atención; detalles completos no disponibles |
| Parametros totales | 810 M (según el nombre del modelo y el modelo base `allenai/olmicro-810m-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | 4 bits con cómputo float32 (`q4f32_1`); GPTQ en grupos de 32 con escala float16; `a_proj` y `b_proj` de DeltaNet en float16 |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencia mixta por componente, ver LICENSES.md) |
| Formato de pesos | No disponible explícitamente; el repo contiene un único artefacto cuantizado de 4 bits (`q4f32_1`) más tokenizador y packs de geometría |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `allenai/olmicro-810m-base` (revisión `20b0f7e2f60945e1c301a59587f093e934395854`). La model card menciona explícitamente capas DeltaNet (los proyectores `a_proj` y `b_proj` se mantienen en float16 durante la cuantización) y describe 15 capas en el contexto de los "attention neurons", de las cuales en 3 capas se ajustaron direcciones por análisis de componentes independientes sobre las claves y consultas de cada cabeza. El detalle completo de la arquitectura del modelo base no está incluido en la información disponible.

La cuantización se realiza con GPTQ en grupos de 32 con una escala float16 por grupo, mediante el script `browser-runtime/convert_q4_artifacts.py` del repositorio `stdlogits/drowse.ai`. El ajuste de los "lenses" (R lens y S lens) y de las variedades de concepto del core geometry pack se hizo con el motor melatonin sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`); los packs contienen matrices y estadísticas ajustadas, no texto del corpus. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto por finalización directa ("raw-completion"): el modelo no se presenta como instruct o chat, sino como base de completado.
- Ejecución en navegador mediante WebGPU con el motor melatonin.
- Lectura y dirección de la generación mediante los "lenses" R (qué disposición tiene un vector a decir) y S (qué tokens de entrada parece haber leído).
- Inspección de neuronas de atención: en 3 capas hay direcciones ajustadas por ICA sobre claves y consultas; en las otras 12 capas se registran los tokens que activan cada canal.
- Contexto de 2048 y 4096 tokens según configuración.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: es un artefacto orientado a interpretabilidad (packs de geometría y neuronas), no a tareas de visión, audio o modo "thinking".

## Casos de uso

- Experimentos de interpretabilidad en el navegador: los packs R y S permiten evaluar qué dispone un vector al modelo a decir y qué tokens parece haber leído, sin servidor ni GPU dedicada, sobre un modelo de 810 M ejecutado vía WebGPU.
- Visualización de neuronas de atención en educación y divulgación: las direcciones ajustadas por ICA en 3 capas y los tokens disparadores en las otras 12 permiten construir interfaces que muestren qué mira cada cabeza durante la generación.
- Prototipado de aplicaciones de "steering" en cliente: el modelo es leíble y dirigible mientras genera, lo que permite probar variaciones de estilo o tema en interactiva sin reentrenar.
- Análisis reproducible de corpus y artefactos: los manifests con corpus, revisión y hash, y la verificación SHA-256 por archivo, permiten reproducir resultados y auditar qué datos se usaron para ajustar los packs.
- Demos educativas de LLM en el navegador: un modelo de 810 M con contexto de hasta 4096 tokens cabe en una descarga de 0,8 GB, apto para entornos sin GPU servidor.
- Validación de pipelines de cuantización GPTQ: el repositorio documenta el script de conversión, la granularidad (grupos de 32, escala float16) y los módulos que se mantienen en float16, útil para replicar o comparar el procedimiento.
- Investigación sobre arquitecturas DeltaNet en tamaño pequeño: permite inspeccionar capas y proyectores concretos en un modelo de 810 M ejecutable en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB, por lo que el espacio en disco y el tamaño de la descarga son inferiores a 1 GB.
- GPU recomendadas: no disponibles. El requisito de ejecución es un navegador con soporte WebGPU; no se especifican modelos de GPU concretos.
- Ejecución en GPU de consumo: no confirmada ni descartada; dado el tamaño (810 M, 4 bits), es plausible en GPUs de consumo que soporten WebGPU, pero la información disponible no lo confirma.
- Opciones de despliegue: motor WebGPU melatonin (propio de drowse), integrado en drowse.ai; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-810m-base | 810 M | 2048 y 4096 | mixed-artifact-licenses | Hugging Face, instalación recomendada vía drowse.ai |
| allenai/olmicro-810m-base | 810 M | No disponible | No disponible | Hugging Face (modelo base del anterior) |
| Otras alternativas del mismo tamaño (no identificadas en la información) | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el modelo base del que deriva; no se dispone de datos de rendimiento del derivado para comparar con otros modelos de 810 M.

## Limitaciones y advertencias

- Licencia mixta por componente (`mixed-artifact-licenses`): las condiciones de uso comercial dependen de cada componente listado en LICENSES.md; hay que revisarlo antes de uso en producción.
- Es un modelo base de completado, no ajustado para instrucciones ni chat: no se debe esperar comportamiento de asistente.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 810 M y de completado, es esperable que no sea fiable en tareas factuales, pero no hay datos publicados.
- Idiomas soportados no disponibles: no se puede asumir soporte de castellano ni de otros idiomas.
- Los artefactos están diseñados para ejecutarse en navegador con WebGPU; el autor recomienda instalar a través de drowse.ai, que fija revisiones inmutables y verifica SHA-256, en lugar de descargar los archivos por separado.
- Requiere soporte de WebGPU en el cliente; no hay información sobre fallback en CPU.
- Los packs de geometría son opcionales y se descargan después de los pesos; su ajuste se basó en FineWeb-Edu (inglés), lo que puede introducir sesgos del corpus.
- No hay información sobre sesgos conocidos, rendimiento en producción, benchmarks ni latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base/tree/20b0f7e2f60945e1c301a59587f093e934395854
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base/blob/main/LICENSES.md
- Aplicación: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Proyecto drowse.ai: https://github.com/stdlogits/drowse.ai
- Corpus de ajuste de los packs (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
