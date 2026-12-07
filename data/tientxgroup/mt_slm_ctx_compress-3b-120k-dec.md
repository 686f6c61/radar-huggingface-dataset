# TienTxGroup/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino del modelo IBM Granite 4.0 H Micro, desarrollado por el grupo TienTxGroup para el arena `ctx_compress-3b-120k` de la plataforma Microtensor. El modelo está especializado en una tarea muy concreta: leer la sesión completa de un agente de programación y generar un resumen estructurado en nueve encabezados. No es un modelo de propósito general, sino una herramienta de compresión de contexto orientada a pipelines de agentes de código.

El modelo parte de la arquitectura híbrida de Granite 4.0 H Micro (etiquetada como `granitemoehybrid` en los metadatos), con 3.191.396.096 parámetros totales y pesos en formato safetensors. El ajuste se realizó mediante LoRA con rango 32 fusionado en bf16, según el archivo `training/recipe.json` incluido en el repositorio.

Su relevancia es doble: por un lado, demuestra el patrón de especialización de modelos pequeños en tareas de infraestructura para agentes (compresión de historial de sesión); por otro, su licencia `microtensor-submission` restringe el uso al marco de la plataforma Microtensor, lo que limita su aplicabilidad fuera de ese ecosistema. El repositorio tiene 6,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (tag `granitemoehybrid`), basada en IBM Granite 4.0 H Micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120k (según el identificador del arena `ctx_compress-3b-120k`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (other), enlace a términos de Microtensor |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (revisión d5f01a3ea75f, Apache 2.0) |
| Método de ajuste | LoRA r=32 fusionado en bf16 |
| Tamaño del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Granite 4.0 H Micro de IBM, etiquetada en los metadatos como `granitemoehybrid`, lo que sugiere una combinación de capas tipo transformer con componentes de mezcla de expertos o mecanismos híbridos. No se dispone de detalles adicionales sobre la composición exacta de capas, el número de expertos ni la distribución de parámetros activos en la información proporcionada.

El entrenamiento consistió en un ajuste fino supervisado mediante LoRA con rango 32, posteriormente fusionado en precisión bf16. Los datos de entrenamiento provienen del split de entrenamiento del conjunto `microtensor-io/ctx-compress-3b-120k`, y los resúmenes objetivo se construyeron por código a partir de las etiquetas, sin intervención de un modelo de lenguaje. No se documenta el uso de RLHF, DPO ni de decodificación especulativa. La receta completa está en `training/recipe.json` y la medición de desarrollo propia en `training/runs/m14/final_eval.json`, ambos dentro del repositorio.

## Capacidades

- Compresión de contexto de sesiones de agentes de programación: lee el historial completo de una sesión y produce un resumen con nueve encabezados predefinidos.
- Generación de texto estructurado: la salida sigue un esquema fijo de encabezados, lo que facilita su consumo programático.
- Procesamiento de contextos largos: el identificador del arena indica una ventana de 120k tokens, adecuada para sesiones de agente extensas.
- Carga estándar: compatible con `AutoModelForCausalLM` de la librería Transformers.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible; el modelo es un componente de resumen, no un agente autónomo.
- Capacidades multilingües: no disponibles; no se documentan idiomas soportados.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible.

## Casos de uso

- Compresión de historial en agentes de código: integrar el modelo al final de cada sesión de un agente de programación para generar un resumen de nueve encabezados que sustituya al historial completo en el siguiente turno, reduciendo el consumo de contexto del modelo principal.
- Memoria persistente entre sesiones: almacenar los resúmenes generados como memoria de largo plazo de un asistente de desarrollo, de modo que sesiones futuras recuperen el estado del trabajo sin arrastrar miles de tokens de trazas.
- Traspaso de tareas entre agentes: usar el resumen como mensaje de handoff cuando un agente cede el control a otro (por ejemplo, de un agente de planificación a uno de ejecución), gracias al esquema fijo de encabezados que facilita el parseo.
- Auditoría y trazabilidad de sesiones: generar resúmenes normalizados de sesiones de agente para registros de cumplimiento o revisión humana, aprovechando que los resúmenes de entrenamiento se construyeron de forma determinista a partir de etiquetas.
- Reducción de costes de inferencia en pipelines multi-turno: al condensar el historial en una salida corta y estructurada, se disminuye el número de tokens enviados al modelo principal en cada turno, con el consiguiente ahorro en coste por token.
- Evaluación comparativa dentro del arena Microtensor: el modelo sirve como participante de referencia en el arena `ctx_compress-3b-120k`, permitiendo comparar estrategias de compresión de contexto entre modelos del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la información disponible. La model card indica que las puntuaciones no son oficiales y remite a la medición de desarrollo propia en `training/runs/m14/final_eval.json`, sin incluir cifras en el texto. No se presentan datos de MMLU, HumanEval, GSM8K ni de la tarea específica de compresión de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 120k tokens la caché KV puede dominar el consumo y exigir decenas de GB adicionales según la arquitectura.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB para pesos; en 4 bits, alrededor de 1,6 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 120k; RTX 4090 (24 GB) para contextos moderados en bf16.
- GPU de consumo: el modelo cabe en GPUs de consumo de 8-24 GB para contextos cortos, especialmente si se cuantiza; para ventanas cercanas a 120k se requiere hardware de centro de datos.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` (soporte confirmado); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, y la disponibilidad de GGUF no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19B | 120k (según identificador) | Resumen de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas de compresión de contexto de ~3B | no disponible | no disponible | Resumen de contexto | no disponible | no disponible |

La comparación con otros modelos especializados en compresión de contexto no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base, del que se conoce la licencia Apache 2.0 pero no sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor y no equivale a la Apache 2.0 del modelo base; el uso comercial fuera de ese marco debe verificarse con el titular.
- Especialización estrecha: el modelo está entrenado para una única tarea (resumen en nueve encabezados); su rendimiento en tareas generales de generación, código o razonamiento no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: al ser un ajuste fino supervisado sobre resúmenes construidos por código, puede generar encabezados plausibles pero con contenido inventado si la sesión de entrada se desvía de la distribución de entrenamiento.
- Idiomas no documentados: se desconoce si el modelo conserva las capacidades multilingües del base o si el ajuste las ha degradado hacia el inglés.
- Contexto largo no verificado: el identificador del arena sugiere 120k tokens, pero no se documenta la calidad del modelo en ventanas cercanas a ese límite.
- Sin benchmarks oficiales: las únicas métricas son de desarrollo propio y no se publican cifras, lo que impide una evaluación independiente.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación externa y el soporte disponible.
- Sesgos: no se documentan análisis de sesgos del ajuste; hereda los del modelo base, no caracterizados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TienTxGroup/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Conjunto de datos de entrenamiento: `microtensor-io/ctx-compress-3b-120k` (referenciado en la model card; no se proporciona URL directa)
- Receta de entrenamiento: `training/recipe.json` (dentro del repositorio)
- Evaluación de desarrollo: `training/runs/m14/final_eval.json` (dentro del repositorio)
