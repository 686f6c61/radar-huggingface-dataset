# Spreadsheet-RL/Spreadsheet-RL-4B

## Resumen

Spreadsheet-RL-4B es un checkpoint de agente de hojas de calculo de 4.411 millones de parametros, desarrollado por el equipo Spreadsheet-RL y derivado de Qwen/Qwen3-4B-Thinking-2507. Se ha post-entrenado mediante aprendizaje por refuerzo (GRPO) orientado a tareas realistas de Microsoft Excel, dentro de un entorno multi-turno denominado Spreadsheet Gym que combina herramientas nativas de hoja de calculo, ejecucion de codigo en sandbox y reevaluacion de formulas en Excel 365.

El modelo resuelve un problema concreto: la brecha entre el rendimiento de los LLM en tareas de hojas de calculo cuando se evalúan en condiciones controladas frente a las tareas reales, con formato, formulas y estructura de libro. Frente a su modelo base, eleva SpreadsheetBench Pass@1 de 12,0 a 23,4 y Domain-Spreadsheet Pass@1 de 8,4 a 17,2, con incrementos consistentes en cuatro ejecuciones multi-semilla.

Es relevante ahora por su asociacion con un articulo aceptado como póster en ICLR 2027, y por acompanarse de dataset verificado (Spreadsheet-RL-Verified, con filtrado de PII y decontaminacion), codigo de evaluacion `three_check` y configuraciones multi-semilla. Licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-4B-Thinking-2507 (el autor no detalla capas ni dimensiones) |
| Parametros totales | 4.411.424.256 (4,41 B segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No publicada como ventana del modelo; en entrenamiento se usaron limites de prompt/respuesta de 4.096 / 27.648 tokens |
| Tipos de cuantizacion | no disponible (solo se declaran pesos safetensors; no se publican GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (siguiendo la del modelo base) |
| Formato de pesos | safetensors (repo de 8,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer denso de 4,41 B de parametros con modo de razonamiento basado en etiquetas think. Sobre esa base se aplica RL de post-entrenamiento con GRPO regularizado por KL frente a un modelo de referencia congelado, con ratio de clip de 0,2, coeficiente KL 0,001 (KL de baja varianza), AdamW con lr 1e-6 y weight decay 0,01 en 60 pasos de entrenamiento.

El entorno de entrenamiento, Spreadsheet Gym, es un bucle multi-turno con Excel 365: herramientas nativas de hoja de calculo, ejecucion de codigo mediante SandboxFusion y un servicio asincrono de recalculo y recompensa en Excel. La recompensa es outcome-based y se calcula con un evaluador de rango de respuesta de tres comprobaciones: valores, presencia de formula y colores de relleno/fuente (RGB). Los limites de entrenamiento fijan 20 turnos maximos de asistente, 20 de usuario y 8.192 tokens por respuesta de herramienta; el muestreo de rollouts usa temperatura 0,6, top-p 0,95 y top-k 20, con 64 tareas por paso, 16 rollouts por tarea (1.024 rollouts por paso) y actualizacion del actor en mini-lotes de 32 con tamano dinamico. El entrenamiento de la variante 4B se ejecuto en 1 nodo con 4 GPU NVIDIA H100 durante aproximadamente 40 horas. El modelo esta pensado para usarse dentro del arnes de agente y su conjunto de herramientas; cargado como modelo de chat plano no reproduce los resultados del articulo.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think heredadas del modelo base).
- Edicion de hojas de calculo mediante herramientas nativas: lectura y escritura de celdas, formulas, rangos, estructuras de libro.
- Uso de herramientas (tool calling) en bucle multi-turno, con hasta 20 turnos de asistente y respuestas de herramienta de hasta 8.192 tokens.
- Ejecucion de codigo en sandbox (SandboxFusion) como herramienta complementaria al editor de hojas.
- Razonamiento de varios pasos orientado a tareas: interpretar una peticion de Excel, planificar, aplicar cambios y verificar el resultado.
- Alineacion con comportamiento de agente: la recompensa se define por el estado final del libro (valores, formulas y estilos), no por la coincidencia textual de la respuesta.
- Idiomas: solo ingles declarado.
- Vision y audio: no disponible.

## Casos de uso

- Automatizacion de informes recurrentes en Excel: el modelo recibe el libro y una instruccion (por ejemplo, rellenar una hoja mensual a partir de tablas de origen) y ejecuta formulas y formato mediante las herramientas nativas; el reevaluador en Excel 365 permite comprobar los resultados antes de entregar el fichero.
- Limpieza y normalizacion de libros: deteccion de filas duplicadas, celdas vacias, inconsistencias de formato y reescritura en lote con formulas. El soporte de ejecucion de codigo en sandbox ayuda a transformar conjuntos de datos que no conviene procesar celda a celda.
- Construccion de simulaciones financieras: crear hojas con referencias cruzadas, supuestos parametrizados y tablas dinamicas, verificando que las formulas existen (la recompensa incluye presencia de formula, no solo el valor numerico).
- Integracion en agentes de escritorio o RPA: el checkpoint se conecta a un arnes que envuelva COM/Office o una API de Excel en la nube; su entrenamiento multi-turno con maximos de turnos lo hace adecuado para bucles largo de edicion y correccion.
- Evaluacion comparativa de agentes de hojas de calculo: los benchmarks SpreadsheetBench y Domain-Spreadsheet y el evaluador `three_check` permiten usarlo como linea base reproducible en estudios propios.
- Asistentes para analistas no tecnicos: el modelo puede traducir una peticion en lenguaje natural a formulas, nombres definidos y formato, devolviendo un libro modificado; el limite de 4.096 tokens de prompt en entrenamiento acota el tamano de instruccion y de libro a manejar en una sola pasada.
- Investigacion en RL para entornos de herramientas: el codigo publicado (`configs/`, `scripts/`, `reward/`, `verl/`) permite replicar el entrenamiento con otros modelos base o con el dataset verificado.

## Benchmarks y rendimiento

| Benchmarck | Base | + Native Harness | + Full Tools | Spreadsheet-RL-4B |
|---|---:|---:|---:|---:|
| SpreadsheetBench Pass@1 | 12,0 | 15,6 | 19,3 | 23,4 |
| Domain-Spreadsheet Pass@1 | — | — | 8,4 | 17,2 |

Los valores son puntos porcentuales de Pass@1. Segun el autor, en cuatro ejecuciones multi-semilla la mejora sobre el modelo base es de +3,7 a +5,4 puntos en SpreadsheetBench y de una media de +11,0 puntos (SD 2,3) en Domain-Spreadsheet, sobre 1.660 rollouts de evaluacion. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no hay datos publicados de requerimientos; el repo de pesos ocupa 8,8 GB en safetensors, por lo que en precision de entrenamiento (bf16/fp32 con carga completa) el limite practico esta en 16-24 GB de VRAM. Los datos exactos de cuantizacion no estan disponibles.
- GPU de entrenamiento usadas por el autor: 4 x NVIDIA H100 en un nodo, ~40 horas para la ejecucion 4B con 64 tareas/step y 1.024 rollouts/step.
- GPU consumer: no hay confirmacion oficial; con 4,41 B de parametros el modelo no cabe en GPUs de 8 GB en bf16 y en GPUs de 16-24 GB (por ejemplo RTX 4080/4090) es probable un ajuste en bf16 o cuantizado, siempre que exista una conversion a un formato cuantizado soportado, dato no disponible.
- Despliegue: la model card indica la libreria `transformers` y la tag `text-generation-inference`; no se documentan recetas para vLLM, llama.cpp u Ollama. La evaluacion real requiere ademas Spreadsheet Gym, Excel 365, SandboxFusion y el servicio de recalculo de Excel.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Spreadsheet-RL-4B | 4,41 B | no publicada (prompt de 4.096 tokens en RL) | Agente Excel con RL/GRPO | Apache-2.0 | SpreadsheetBench 23,4 Pass@1 |
| Qwen3-4B-Thinking-2507 | 4,41 B | no disponible | Base de chat con razonamiento | Apache-2.0 | SpreadsheetBench 12,0 Pass@1 (segun datos del autor) |
| Spreadsheet-RL-8B | no disponible | no disponible | Misma metodologia a mayor tamano | Apache-2.0 | no disponible en la informacion |
| Otros agentes de hojas de calculo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere el arnes de agente y el entorno Spreadsheet Gym; cargarlo como modelo de chat reduce drásticamente el rendimiento y no reproduce los resultados publicados.
- Solo declara ingles (`en`); entradas y hojas en otros idiomas no estan soportadas de forma declarada.
- El limite de prompt de 4.096 tokens y de respuesta de herramienta de 8.192 tokens durante el entrenamiento acota las tareas que se ven en entrenamiento; libros grandes o instrucciones largas pueden quedar fuera de distribucion.
- El modelo hereda los sesgos y la tasa de alucinacion de Qwen3-4B-Thinking-2507; la evaluacion por recompensa reduce errores verificables en hojas, pero no elimina respuestas plausibles pero incorrectas en texto libre.
- La recompensa solo cubre valores, presencia de formula y colores de relleno/fuente; otros aspectos del libro (nombres definidos, validaciones de datos, macros, tablas dinamicas) no se verifican y pueden quedar mal resueltos.
- Dependencia de Microsoft Excel 365 y de un servicio de recalculo en la arquitectura de entrenamiento: reproducir el bucle exige entorno Windows/Office o un servicio equivalente.
- Riesgo de sobreajuste al entorno de herramientas: tecnicas entrenadas en Spreadsheet Gym pueden no transferir a Google Sheets, LibreOffice Calc u otras APIs.
- El articulo esta asociado a ICLR 2027, con fecha de aceptacion en la model card; no hay evidencia independiente de replicacion en la informacion disponible.
- Licencia Apache-2.0 permitida para uso comercial, pero con obligaciones de atribucion y de inclusion del aviso de licencia; verificar terminos del modelo base.

## Enlaces

- Modelo: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Modelo 8B: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-8B
- Pagina del proyecto: https://spreadsheet-rl.github.io/
- Articulo (OpenReview): https://openreview.net/forum?id=XXce8BsDpV
- arXiv: https://arxiv.org/abs/2605.22642
- HF Paper: https://huggingface.co/papers/2605.22642
- Dataset verificado: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL-Verified
- Dataset original: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Codigo: https://github.com/Spreadsheet-RL/Spreadsheet-RL
