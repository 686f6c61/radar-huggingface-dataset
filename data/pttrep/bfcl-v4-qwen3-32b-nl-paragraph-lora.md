# PTTREP/bfcl-v4-qwen3-32b-nl-paragraph-lora

## Resumen

El modelo `PTTREP/bfcl-v4-qwen3-32b-nl-paragraph-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen3-32B, desarrollado por el autor PTTREP. No se trata de un modelo completo, sino de un ajuste fino ligero (0,5 GB de pesos) que modifica el comportamiento del Qwen3-32B original para una tarea muy concreta: generar una llamada a herramienta (tool call) en formato JSON canónico a partir de una petición de un solo turno del benchmark BFCL V4 y la documentación de las herramientas candidatas.

El adaptador se entrena sobre una variante de documentación denominada "Paragraph NL", una de las cuatro formas de reescritura de la API que el autor documenta en su pipeline de GitHub. El objetivo del experimento es medir si la reescritura de la documentación de herramientas en lenguaje natural en párrafos afecta a la capacidad del modelo para seleccionar la herramienta correcta y rellenar sus argumentos. La salida esperada es una única llamada JSON envuelta en etiquetas `tool_call`, con el modo de razonamiento (thinking) desactivado.

Es relevante porque cuantifica el efecto de una decisión de ingeniería de prompts (la forma de presentar la documentación de herramientas) sobre el rendimiento en tool calling, y porque publica los pesos del adaptador junto con el código de evaluación reproducible. El conjunto de entrenamiento es pequeño (400 ejemplos personalizados) y no procede del split oficial del leaderboard BFCL, por lo que los resultados deben interpretarse como un experimento controlado y no como una mejora general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-32B |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen3-32B tiene 32B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | base cargado en 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere los pesos del base Qwen/Qwen3-32B |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-32B en una revisión concreta del base (`9216db5781bf21249d130ec9da846c4624c16137`). La configuración LoRA es rango 16, alpha 32, dropout 0,05, aplicada a todas las proyecciones lineales, con tasa de aprendizaje 1e-4, 3 épocas y semilla 42. El base se carga en 4-bit NF4 durante el entrenamiento, aunque la evaluación se realiza con el protocolo del experimento original.

El conjunto de entrenamiento son 400 ejemplos personalizados de un solo turno de BFCL, repartidos entre las categorías `simple_python`, `multiple`, `live_simple` y `live_multiple`, con 549 definiciones de herramientas únicas. No es el split oficial del leaderboard. El protocolo de salida exige una única llamada JSON canónica dentro de etiquetas `tool_call` y desactiva el modo thinking. El adaptador se distribuye con un checksum SHA-256 verificable y un `training_metadata.json` que registra los ajustes de la ejecución.

## Capacidades

- Generación de llamadas a herramienta en formato JSON canónico (nombre de herramienta y argumentos) a partir de documentación en lenguaje natural.
- Selección de herramienta entre múltiples candidatas documentadas (categorías `multiple` y `live_multiple`).
- Tool calling de un solo turno; no se documenta soporte multi-turno en este adaptador.
- Salida estructurada dentro de etiquetas `tool_call`, con thinking desactivado.
- Capacidades generales del base Qwen3-32B (texto, razonamiento, código) presumiblemente conservadas, aunque el adaptador está especializado y no se documenta su efecto sobre ellas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de formatos de documentación de herramientas: el adaptador permite comparar, con el mismo base y el mismo conjunto de test, cómo afecta presentar la documentación como párrafo en lenguaje natural frente a las otras tres formas del pipeline del autor.
- Investigación en tool calling: sirve como punto de partida reproducible (semilla y checksum publicados) para estudiar la sensibilidad de Qwen3-32B a la forma de los documentos de API.
- Prototipado de agentes con salida JSON estricta: el formato `tool_call` con JSON canónico facilita el parseo en pipelines que necesitan invocar funciones de forma determinista.
- Generación de datos sintéticos de entrenamiento: el adaptador puede usarse para producir llamadas JSON etiquetadas sobre nuevos documentos de herramientas, que luego se revisan y se incorporan a conjuntos mayores.
- Benchmarking interno de selección de herramientas: con 800 preguntas held-out y un checker de llamada completa, se puede usar como test de regresión al cambiar el base o el formato de prompt.
- Estudio de degradación por especialización: comparar el adaptador con el base sin adaptar (que obtuvo 714/800 en el checker) para medir el coste de especializar un modelo grande en una tarea estrecha.

## Benchmarks y rendimiento

Test held-out STRUCT con 800 preguntas personalizadas de un solo turno, evaluadas con documentos JSON originales de BFCL:

| Metrica | Adaptador LoRA | Base sin adaptar |
|---|---|---|
| Selección correcta del nombre de herramienta | 791/800 | no disponible |
| Checker de llamada completa BFCL | 688/800 | 714/800 |

Los resultados provienen de un único split y una única semilla de entrenamiento; el propio autor advierte que no establecen una mejora general ni la fidelidad semántica de las reescrituras. El adaptador empeora el checker de llamada completa respecto al base (688 frente a 714), aunque acierta el nombre de la herramienta en 791 de 800 casos.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el base Qwen3-32B completo para inferencia.
- VRAM estimada para el base en BF16: en torno a 64 GB; en 4-bit NF4, en torno a 18-20 GB más overhead.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) solo en cuantización 4-bit, con margen ajustado.
- No cabe en GPUs de consumo de 8-16 GB ni siquiera en 4-bit sin offloading.
- Despliegue: transformers + peft (protocolo documentado por el autor); vLLM y TGI admiten adaptadores LoRA, aunque no se documenta compatibilidad específica con este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-nl-paragraph-lora | LoRA sobre 32B | no disponible | Tool calling BFCL, documentación en párrafo | apache-2.0 | Hugging Face |
| Qwen/Qwen3-32B (base) | 32B | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Otras variantes de forma del mismo pipeline PTTREP | LoRA sobre 32B | no disponible | Mismas tareas, distinta forma de documentación | apache-2.0 | Repositorio del autor |

La comparación directa con alternativas de la misma categoría (adaptadores LoRA para tool calling sobre Qwen3-32B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere los pesos del base Qwen3-32B en la revisión exacta indicada; usar otra revisión puede alterar los resultados.
- El conjunto de entrenamiento (400 ejemplos) es pequeño y personalizado, no el split oficial de BFCL; los números no son comparables con el leaderboard.
- El adaptador empeora el checker de llamada completa frente al base sin adaptar (688 frente a 714 de 800), por lo que no debe presentarse como una mejora de rendimiento.
- Resultados de un solo split y una sola semilla; sin intervalos de confianza ni validación cruzada.
- El autor no garantiza la fidelidad semántica de las reescrituras de documentación en lenguaje natural.
- Solo se documenta tool calling de un solo turno; no hay evidencia sobre multi-turno, agentes o razonamiento multi-paso.
- Idiomas soportados no documentados; el comportamiento multilingüe del adaptador es desconocido.
- Riesgo de alucinación en nombres de herramientas o argumentos no presentes en la documentación candidata; el checker de llamada completa lo refleja parcialmente.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar también la licencia y condiciones del base Qwen3-32B.
- No hay datos publicados sobre sesgos, latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-nl-paragraph-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pipeline de reescritura BFCL V4: https://github.com/zhenwu0831/PTTREP/tree/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite
- Código de evaluación: https://github.com/zhenwu0831/PTTREP/blob/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite/scripts/eval_tool_selection_struct.py
