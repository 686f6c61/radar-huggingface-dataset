# TonyZhan/ChartAdept

## Resumen

ChartAdept es un ajuste fino del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por TonyZhan, especializado en la comprensión de gráficos científicos y la respuesta a preguntas visuales (VQA) sobre ellos. El modelo se presenta como una "policy" entrenada con aprendizaje por refuerzo que combina razonamiento visual con la invocación opcional de dos herramientas externas: una función de zoom sobre la imagen y la ejecución de código Python para realizar cálculos sobre los datos extraídos del gráfico.

El checkpoint publicado es el paso 162 de un entrenamiento GSPO (Group Sequence Policy Optimization), tras dos etapas de SFT. El modelo base es un transformer multimodal de 4B parámetros con capacidad de procesamiento imagen-texto, y este ajuste lo orienta específicamente hacia tareas de interpretación de gráficos, donde el razonamiento puramente visual suele ser insuficiente y la capacidad de actuar (zoom, cálculo) marca la diferencia.

Es relevante porque aborda un nicho concreto —la comprensión de gráficos científicos— con un enfoque agéntico verificado mediante trayectorias, y porque publica pesos, código de entrenamiento e inferencia bajo licencia Apache 2.0. El corpus de entrenamiento y el pipeline de construcción de datos no se han liberado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language model |
| Parametros totales | 4.826.771.968 (~4,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el protocolo de evaluacion usa 16K y 32K) |
| Tipos de cuantizacion | No disponible (pesos exportados en float32; inferencia en BF16) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~19,3 GB en float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta. Sobre esta base, ChartAdept aplica dos etapas de SFT seguidas de un entrenamiento con GSPO (Group Sequence Policy Optimization) guiado por recompensa de resultado (outcome-reward). El paso final publicado corresponde al paso 162 de GSPO, equivalente a 648 actualizaciones de Adam. El proceso de entrenamiento utilizó 90.474 trayectorias aceptadas sobre 90.473 preguntas distintas y 71.104 grupos de gráficos.

La innovación principal es el enfoque agéntico: el modelo aprende a decidir cuándo invocar la herramienta de zoom sobre la imagen y cuándo ejecutar código Python para realizar cálculos sobre los valores leídos del gráfico. El runtime ejecuta las herramientas reales y devuelve las observaciones al modelo, manteniendo el gráfico original durante toda la conversación. El código Python generado por las herramientas se ejecuta en un proceso hijo, por lo que se recomienda un entorno de trabajo aislado. El tokenizer se preserva sin cambios respecto al modelo base.

## Capacidades

- Comprensión de gráficos científicos: interpretación de ejes, leyendas, series de datos y tendencias en figuras de artículos.
- Respuesta a preguntas visuales (VQA) sobre gráficos, incluyendo preguntas de razonamiento (RQ) y de datos (DQ).
- Invocación de herramienta de zoom para examinar regiones concretas de la imagen.
- Generación y ejecución de código Python para cálculos sobre los valores extraídos del gráfico.
- Razonamiento multi-paso y uso de herramientas en modo agente.
- Conversación multi-turno con retención del gráfico original a lo largo del diálogo.
- Soporte de tool calling / function calling (zoom y Python).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Análisis automatizado de figuras en artículos científicos: el modelo puede responder preguntas sobre gráficos de resultados experimentales, usando zoom para leer valores pequeños y Python para calcular diferencias o ratios entre series.
- Extracción de datos de gráficos para pipelines de investigación: integrado en un flujo que procesa figuras de PDFs y devuelve valores numéricos con verificación mediante cálculo.
- Asistencia a revisores y editores: comprobación de si las afirmaciones de un manuscrito se sostienen en los gráficos presentados, con trazabilidad de las trayectorias de razonamiento.
- Docencia y divulgación: generación de explicaciones guiadas sobre gráficos complejos, con capacidad de hacer zoom en regiones concretas para ilustrar un punto.
- Control de calidad de informes técnicos: detección de inconsistencias entre los datos tabulados y su representación gráfica mediante ejecución de Python sobre los valores leídos.
- Investigación en agentes visuales: banco de pruebas para estudiar el uso verificado de herramientas en tareas de percepción y razonamiento sobre imágenes, dado que se publican pesos, código de entrenamiento e inferencia.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito (32.500 preguntas en siete benchmarks y diez métricas; protocolo agéntico greedy de 16K, salvo ChartMuseum a 32K con temperatura 0,7):

| Metrica | Precision (%) |
|---|---:|
| CharXiv-RQ | 61,00 |
| CharXiv-DQ | 88,30 |
| ChartQA | 83,96 |
| ChartQAPro | 58,01 |
| ChartBench-NQA | 54,33 |
| ChartBench-Binary | 85,20 |
| ChartX | 65,36 |
| ReachQA-Reas | 50,20 |
| ReachQA-Recog | 69,50 |
| ChartMuseum | 45,60 |
| Media de diez metricas | 66,15 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; el repositorio de código incluye la comparativa reportada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 10-12 GB para los ~4,8B parámetros, más overhead de activaciones y procesamiento de imagen.
- Los pesos se distribuyen en float32 (~19,3 GB); para cargarlos en BF16 se necesita al menos 16 GB de VRAM o descargar y convertir.
- GPU recomendadas: A100, H100 para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo e inferencia en BF16.
- Cabe en GPU de consumo de 24 GB en BF16; en GPU de 16 GB requeriría cuantización (no documentada en la información disponible).
- Opciones de despliegue: servidor de inferencia propio del repositorio (`python -m chartadept.serve`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el servidor se lanza con `--max-sequences 1`, lo que sugiere despliegue de una sola secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChartAdept | ~4,8B | no disponible (protocolo 16K/32K) | VQA de gráficos con herramientas | Apache 2.0 | Pesos en HF, código en GitHub |
| Qwen3-VL-4B-Instruct (base) | ~4,8B | no disponible | VLM generalista | Apache 2.0 | HF |
| Otros modelos de comprensión de gráficos | no disponible | no disponible | VQA de gráficos | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está pensado para investigación en comprensión de gráficos y uso de herramientas con base visual; no se garantiza su robustez en producción sin validación adicional.
- Una ejecución correcta de Python no garantiza que los valores leídos del gráfico o la interpretación de la pregunta sean correctos.
- El rendimiento se estudió sobre un único backbone de 4B y dos herramientas; no hay evidencia de generalización a otros tamaños o herramientas.
- Idiomas: solo inglés según la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el propio autor advierte que la verificación del código no implica verificación de la lectura de datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los activos de benchmarks y componentes de terceros conservan sus propios términos.
- El corpus de entrenamiento y el pipeline de construcción y verificación de datos no se han liberado, lo que limita la reproducibilidad.
- El tokenizer puede emitir una advertencia de regex de Mistral en Transformers 4.57.x para tokenizers Qwen guardados localmente (issue upstream documentado).
- El código Python generado se ejecuta en un proceso hijo; se recomienda un entorno aislado por motivos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/TonyZhan/ChartAdept
- Repositorio de código: https://github.com/TonyZhan10/ChartAdept
- Ejemplos visuales: https://github.com/TonyZhan10/ChartAdept#examples
- Comparativa de benchmarks reportada: https://github.com/TonyZhan10/ChartAdept#results
- Figura de visión general del paper: https://github.com/TonyZhan10/ChartAdept/blob/main/docs/assets/paper-overview.pdf
- Issue de Transformers sobre tokenizers Qwen: https://github.com/huggingface/transformers/issues/44031
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
