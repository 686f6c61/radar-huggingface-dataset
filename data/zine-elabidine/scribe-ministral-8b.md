# Zine-Elabidine/scribe-ministral-8b

## Resumen

Scribe es un ajuste fino de Ministral 3 8B Instruct (Mistral AI) desarrollado por Zine-Elabidine para la competición White Circle Halo, en la categoría de post-entrenamiento `ft-mistral`. El modelo está especializado en un patrón de uso muy concreto: dado un objetivo y una API desconocida, escribe un único script de Python que invoca las herramientas necesarias y reporta el resultado, en lugar de encadenar llamadas nativas turno a turno. Este enfoque reduce drásticamente el consumo de tokens y los fallos en tareas de tool calling de varios pasos.

Con 8.918.026.240 parámetros y una ventana de contexto de 16k tokens (heredada del modelo base), Scribe transforma el paradigma de agente: el script puede leer varias páginas de resultados sin solicitar una nueva llamada al modelo. Sobre 900 tareas retenidas, resuelve 878 frente a las 531 del base, con solo 3 falsas afirmaciones de éxito (frente a 74) y 3 caídas de script (frente a 144).

Es relevante porque demuestra que un ajuste fino pequeño con LoRA y RFT sobre un modelo de 8B puede superar ampliamente a su base en fiabilidad de agentes de código, manteniendo licencia Apache 2.0 y despliegue estándar con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (heredada del base, según la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizaciones estándar de vLLM/llama.cpp no verificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Scribe parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only denso de Mistral AI. El ajuste se realizó con la herramienta Halo (`sft.py`) en dos etapas, ambas con semilla 0. La primera etapa consistió en supervised fine-tuning con adaptadores LoRA de bajo rango sobre el config `sft` del dataset de entrenamiento; para las tareas más difíciles, Mistral Large 3 generó 831 de los scripts vía API de Mistral. La segunda etapa fue una ronda de rejection-sampling fine-tuning (RFT) con el config `rft`, entrenando únicamente sobre los scripts del modelo de primera etapa que pasaron el checker de Scribe. Los adaptadores se fusionaron en el modelo base en bf16.

La innovación no está en la arquitectura sino en el formato de salida aprendido: el modelo genera un único script de Python que orquesta las llamadas a herramientas, lee los resultados de varias páginas y reporta el desenlace, en lugar de emitir una llamada nativa por turno. Este patrón reduce el número de tokens por tarea de 11.810 a 3.072 de media y elimina la mayoría de los fallos por contexto agotado.

## Capacidades

- Generación de código Python para orquestación de APIs y herramientas.
- Tool calling en formato Mistral, compatible con `--tool-call-parser mistral --enable-auto-tool-choice` de vLLM.
- Ejecución de tareas multi-paso dentro de un único script, con lectura de resultados paginados sin nuevas llamadas al modelo.
- Reporte fiable del resultado de la tarea (reduce falsas afirmaciones de éxito de 74 a 3 sobre 900 tareas).
- Agente de código para APIs desconocidas: descubre endpoints, construye llamadas y valida respuestas.
- Razonamiento y generación de texto general heredados del base Ministral 3 8B Instruct.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de integraciones con APIs desconocidas: el modelo recibe la documentación de un endpoint y escribe un script que realiza la secuencia completa de llamadas, reduciendo la latencia y el coste en tokens frente a agentes turno a turno.
- Agentes de CI/CD: generar scripts de un solo paso que consulten APIs de despliegue, lean logs paginados y reporten el estado, integrándose en pipelines sin bucles de tool calling.
- Extracción de datos de servicios paginados: el script generado itera sobre varias páginas de resultados dentro de una sola ejecución, aprovechando que no necesita devolver cada página al modelo.
- Monitorización y alertas: construir scripts que consulten métricas de varias fuentes y emitan un informe consolidado con verificación del resultado real.
- Pruebas de integración automatizadas: generar scripts que ejerciten una API y comprueben el efecto de las mutaciones, con reporte fiable de éxito o fallo.
- Asistentes de operaciones: tareas de administración que requieren varias llamadas encadenadas (crear recurso, verificar estado, ajustar configuración) resueltas en un único script verificable.

## Benchmarks y rendimiento

Evaluación sobre 900 tareas retenidas (test300, semillas 21, 22 y 23):

| Metrica | Base Ministral | Scribe |
|---|---:|---:|
| Tareas resueltas | 531/900 | 878/900 |
| Falsas afirmaciones de éxito | 74 | 3 |
| Caídas de script | 144 | 3 |
| Tokens medios por tarea (600 tareas, semillas 21-22) | 11.810 | 3.072 |

En el Berkeley Function Calling Leaderboard (BFCL), categorías simple, multiple e irrelevance:

| Modelo | Puntuación global |
|---|---:|
| Base Ministral | 88,3 % |
| Scribe | 89,3 % |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda 24 GB o más para contexto completo de 16k.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) viable en bf16 con contexto reducido.
- En consumer GPU: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits, en GPUs de 12-16 GB (no verificado por el autor).
- Despliegue: vLLM con `--tool-call-parser mistral --enable-auto-tool-choice` (recomendado por el autor); otras opciones como TGI o llama.cpp no están documentadas para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas resueltas (900) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Scribe (este) | 8,9B | 16k | 878/900 | Apache 2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8,9B | 16k | 531/900 | Apache 2.0 | Hugging Face |
| Mistral Large 3 (usado para generar datos) | no disponible | no disponible | no disponible | no disponible | API Mistral |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en el patrón "un script por tarea"; puede degradar el comportamiento en conversaciones generales o tool calling nativo turno a turno.
- Solo se ha validado con Ministral 3 8B; el método no garantiza los mismos resultados en otros modelos.
- Ventana de contexto de 16k: tareas que requieran más contexto deben gestionarse dentro del script generado.
- Riesgo de alucinación inherente a los modelos generativos; aunque las falsas afirmaciones de éxito se reducen drásticamente, no desaparecen (3 sobre 900).
- Idiomas soportados no documentados; el entrenamiento se centró en tareas de código y APIs, no en cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base conserva sus propios términos; verificar la licencia de Ministral 3 8B Instruct.
- Sin descargas ni likes en el momento de la ficha; modelo muy reciente y sin validación comunitaria independiente.
- El enlace al writeup completo del benchmark BFCL está pendiente según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zine-Elabidine/scribe-ministral-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/Zine-Elabidine/scribe-training-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Competición White Circle Halo: no disponible enlace directo en la información proporcionada
- Writeup BFCL: pendiente según la model card
