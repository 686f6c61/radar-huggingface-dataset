# pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-F16

## Resumen

Este repositorio contiene una conversión a GGUF en precisión BF16 del modelo Qwen2.5-14B-Instruct-1M, publicada por PBH Applied Systems, LLC como artefacto de evaluación de cuantización. No se trata de un modelo nuevo: el trabajo original es de Alibaba Qwen, y esta ficha documenta tanto el modelo base como el artefacto derivado y su informe de evaluación conductual (quant_eval v7.22.45).

El modelo base, Qwen2.5-14B-Instruct-1M, es un transformer denso de 14.770.033.664 parámetros con una ventana de contexto extendida a 1 millón de tokens, afinado para instrucciones y conversación. Resuelve el problema de procesar documentos o historiales de conversación muy largos en una sola pasada sin recurrir a recuperación externa, manteniendo un tamaño que cabe en una sola GPU de 80 GB en BF16.

La relevancia de este repositorio concreto es metodológica: incluye tasas de acierto por familia de tareas con intervalos de confianza Wilson al 95% sobre 200 casos por familia, además de hashes SHA-256 del artefacto evaluado. Conviene advertir que la propia model card indica que el fichero con el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de publicación, por lo que los resultados no deben atribuirse sin más a los ficheros descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | F16/BF16 (este repo); el autor publica ademas Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero evaluado: 29.547.716.384 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de aproximadamente 14,8 mil millones de parámetros, con atención completa y extensión de contexto hasta 1 millón de tokens mediante las técnicas de escalado de longitud de Qwen2.5. El post-entrenamiento del modelo Instruct incluye ajuste supervisado y optimización por preferencias (DPO), según la práctica habitual de la familia Qwen2.5. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición del dataset.

El artefacto de este repositorio es una conversión de pesos a GGUF, no un reentrenamiento. La model card registra `file_type` como BF16 aunque el repositorio conserva el nombre F16, y aclara que los dtypes de tensor y los bytes de pesos no se reinspeccionaron de forma independiente. La evaluación se realizó con el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation_qwen25_complete_publisher_decoding`, con fixtures v7.22.25 (SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`), ocho familias canónicas de 200 casos cada una y un replay exógeno de fuzz de 200 casos como diagnóstico secundario. La línea base se generó una sola vez y se reutilizó entre las tres precisiones, por lo que no constituye tres réplicas independientes.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1 millón de tokens.
- Razonamiento y respuesta a preguntas de opción múltiple (familia `mcq` del informe).
- Generación de JSON y JSON multi-paso bajo instrucciones estrictas de formato.
- Tool calling y function calling, incluyendo el modo de solo llamada a herramienta.
- Seguimiento de estado conversacional en diálogos con turnos encadenados (`stateful_followup`).
- Cumplimiento de restricciones de brevedad combinadas con salida JSON (`mixed_brief_json`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: contratos, expedientes o bases de código de cientos de miles de tokens en una sola pasada, aprovechando la ventana de 1M tokens sin pipeline de recuperación.
- Asistentes con memoria de conversación prolongada: la familia `stateful_followup` obtuvo un 81,5% de acierto en la línea base, lo que respalda diálogos de muchos turnos con estado persistente, con la cautela de que la recomendación de despliegue stateful sin cualificar quedó suprimida en el informe.
- Extracción de datos estructurados: generación de JSON validable en pipelines de ingestión; la familia `json` rinde un 58,0%, por lo que conviene acompañar la salida de validación de esquema y reintentos.
- Orquestación de agentes con herramientas: con un 95,0% en `toolcall` y un 88,0% en `toolcall_only`, es adecuado como planificador que emite llamadas a APIs en flujos automatizados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye artefactos Q4_K_M, Q5_K_M y Q8_0 con hashes propios, útiles para medir la degradación de precisión antes de elegir una variante para producción.
- Despliegue en infraestructura propia con llama.cpp u Ollama: el formato GGUF permite servir el modelo en una sola GPU de 80 GB en BF16 o en hardware menor con las variantes cuantizadas.
- Clasificación y cuestionarios automatizados: el 95,5% en `mcq` lo hace apto para evaluación de conocimiento y triaje por categorías dentro del rango de fixtures probado.

## Benchmarks y rendimiento

Resultados del informe quant_eval v7.22.45 sobre la línea base de pesos completos (200 casos por familia):

| Familia | Tasa de acierto | IC 95% (Wilson) | n |
|---|---:|---|---:|
| json | 58,0% | [51,1%, 64,6%] | 200 |
| json_multistep | 63,5% | [56,6%, 69,9%] | 200 |
| stateful_followup | 81,5% | [75,5%, 86,3%] | 200 |
| mixed_brief_json | 76,5% | [70,2%, 81,8%] | 200 |
| mcq | 95,5% | [91,7%, 97,6%] | 200 |
| toolcall | 95,0% | [91,0%, 97,3%] | 200 |
| toolcall_only | 88,0% | [82,8%, 91,8%] | 200 |
| fuzz | 64,5% | [57,7%, 70,8%] | 200 |

Replay exógeno secundario: línea base 45,0%, cuantizado 46,5%, con adjudicación `secondary_diagnostic_only` y sin agrupación con el fuzz adaptativo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 29,5 GB solo para pesos, más overhead de contexto KV; con 1M tokens de contexto la caché KV crece de forma considerable y exige planificación explícita de memoria.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; una RTX 4090 (24 GB) no admite BF16 completo.
- Consumer GPU: viable con Q4_K_M (8,99 GB) o Q5_K_M (10,51 GB) en tarjetas de 12-16 GB; Q8_0 (15,70 GB) requiere 24 GB.
- Despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, sin detalle adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---:|---|---|---|
| Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | Apache-2.0 | safetensors |
| Este repo (GGUF BF16) | 14,77B | 1M | Apache-2.0 | GGUF |
| Variantes del mismo autor Q4_K_M / Q5_K_M / Q8_0 | 14,77B | 1M | Apache-2.0 | GGUF |
| Alternativas de otro tamano o tarea | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos competidores que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El SHA-256 evaluado no estaba presente en el repositorio al verificar la publicación; los ficheros descargables tienen identidades distintas y los resultados no deben atribuírseles.
- El repositorio conserva el nombre F16 pero el `file_type` registrado es BF16, sin reinspección independiente de dtypes ni bytes de pesos.
- El JSON estructurado es el punto débil medido: 58,0% en `json` y 63,5% en `json_multistep`, insuficiente para producción sin validación y reintentos.
- La recomendación de despliegue stateful sin cualificar quedó suprimida; el 81,5% de `stateful_followup` aplica solo dentro de la banda de construcción probada.
- Los techos aceptados en `mcq` y `toolcall` establecen dominio únicamente dentro del rango de fixtures evaluado, no capacidad general.
- La línea base se generó una vez y se reutilizó entre precisiones, por lo que no hay réplicas independientes.
- El replay de fuzz es evidencia de regresión, no de capacidad, y el replay exógeno es solo diagnóstico secundario.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base Qwen2.5.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de los términos del modelo base.
- Idiomas soportados no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-F16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-F16/blob/main/evaluation_summary.json
- Resultados del modelo: https://pbhappliedsystems.com/models/qwen2.5-14b-instruct-1m
- Demo de agente: https://pbhappliedsystems.com/assistant
- Arena de comparación: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Variante Q4_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q4-K-M
- Variante Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q5-K-M
- Variante Q8_0: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q8-0
- Sitio del autor: https://pbhappliedsystems.com
