# pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q4-K-M

## Resumen

Este repositorio contiene una cuantización GGUF Q4_K_M del modelo Qwen2.5-14B-Instruct-1M, publicada por PBH Applied Systems, LLC, una consultora especializada en despliegue y optimización de LLM. El modelo base es Qwen/Qwen2.5-14B-Instruct-1M, un transformer denso de 14.770.033.664 parámetros desarrollado por Alibaba Qwen, con una ventana de contexto extendida a 1 millón de tokens. La contribución de este repositorio no es el modelo en sí, sino el artefacto cuantizado y una evaluación conductual comparativa frente al baseline BF16.

El interés de esta ficha reside en dos planos. Por un lado, el modelo subyacente: un denso de ~14,8B parámetros con contexto de 1M tokens, licencia Apache-2.0 y capacidad conversacional e instrucciones, que lo sitúa en un rango de hardware muy accesible frente a alternativas de mayor tamaño. Por otro, el artefacto concreto: un GGUF Q4_K_M de 8.988.110.624 bytes (aproximadamente 9 GB) que permite ejecutar el modelo en GPUs de consumo.

La evaluación publicada por PBH Applied Systems (quant_eval v7.22.45) mide la degradación por cuantización en ocho familias de tareas agénticas (JSON, JSON multi-paso, seguimiento con estado, tool calling, MCQ, fuzz). Los resultados son mayoritariamente "inconclusos" en términos estadísticos, con preservación dentro de margen en tool calling y seguimiento con estado. Es importante señalar que el propio autor advierte que el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de release, por lo que los resultados no deben atribuirse a los ficheros descargables actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Qwen2.5-14B-Instruct-1M |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (según nombre del modelo base; no verificado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (este repo); el autor publica también F16, Q5_K_M y Q8_0 en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, 8.988.110.624 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de 14,77 mil millones de parámetros. La variante "1M" del nombre hace referencia a la extensión del contexto hasta 1 millón de tokens, lograda mediante técnicas de escalado de longitud de contexto sobre la versión Instruct estándar de Qwen2.5-14B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en esta variante concreta.

Este repositorio no aporta información sobre el entrenamiento del modelo base: es una conversión a GGUF y una evaluación de cuantización. El artefacto evaluado tiene 8.988.110.624 bytes de pesos, frente a los 29.547.716.384 bytes de la versión F16, lo que supone una compresión de aproximadamente 3,3x. La metodología de evaluación (quant_eval v7.22.45) emplea un contrato canónico con ocho familias de 200 casos cada una, comparación pareada contra un baseline BF16 generado una sola vez y reutilizado entre precisiones, y corrección de Holm para comparaciones múltiples.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base Qwen2.5-14B-Instruct-1M.
- Razonamiento multi-paso y seguimiento de estado conversacional (familia `stateful_followup` evaluada).
- Generación de JSON estructurado, tanto simple (`json`) como multi-paso (`json_multistep`).
- Tool calling / function calling, evaluado en las familias `toolcall` y `toolcall_only`.
- Respuesta a preguntas de opción múltiple (`mcq`).
- Manejo de contexto largo de hasta 1M tokens (según especificación del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de hasta 1M tokens, el modelo puede ingerir contratos, expedientes o bases de código completas en una sola pasada sin troceado, algo inviable en modelos de contexto estándar.
- Agentes con tool calling en producción: la evaluación muestra preservación dentro de margen en tool calling tras cuantizar a Q4_K_M, lo que respalda su uso en pipelines de agentes que invocan APIs y funciones estructuradas.
- Generación de JSON para integración de sistemas: el modelo produce salidas estructuradas aptas para alimentar backends, colas de mensajes o bases de datos, con rendimiento evaluado en las familias `json` y `json_multistep`.
- Asistente conversacional multi-turno: el seguimiento de estado evaluado (`stateful_followup`, 81,0% en cuantizado frente a 81,5% en BF16) lo hace adecuado para chatbots con memoria de conversación prolongada.
- Despliegue en hardware de consumo: al ocupar aproximadamente 9 GB en Q4_K_M, cabe en GPUs consumer de 12-16 GB de VRAM, lo que permite prototipado y despliegue local sin infraestructura de datacenter.
- Extracción y clasificación sobre corpus largos: la combinación de contexto de 1M y cuantización Q4 permite ejecutar tareas de extracción de información sobre grandes volúmenes en una sola GPU.
- Evaluación comparativa de cuantizaciones: el repositorio incluye artefactos F16, Q5_K_M y Q8_0, útiles para medir el impacto de la precisión en tareas agénticas antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Los datos disponibles son de la evaluación conductual propia del autor (quant_eval v7.22.45), comparación pareada BF16 frente a Q4_K_M sobre ocho familias de 200 casos:

| Familia | Baseline BF16 | Q4_K_M | Delta (puntos), IC 95% | Holm p | Veredicto |
|---|---:|---:|---|---:|---|
| json | 58,0% | 58,0% | +0,0 [-8,7, +8,7] | 1 | inconcluso |
| json_multistep | 63,5% | 61,5% | -2,0 [-7,3, +3,4] | 1 | inconcluso |
| stateful_followup | 81,5% | 81,0% | -0,5 [-3,4, +2,4] | 1 | preservado dentro de margen |
| mixed_brief_json | 76,5% | 73,5% | -3,0 [-7,1, +1,2] | 0,1875 | inconcluso |
| mcq | 95,5% | 88,5% | -7,0 [-14,2, +0,6] | 0,052886 | inconcluso |
| toolcall | 95,0% | 99,0% | +4,0 [-0,6, +8,4] | 0,0546875 | preservado con techo de dificultad probado |
| toolcall_only | 88,0% | 90,0% | +2,0 [-1,8, +5,7] | 0,625 | preservado dentro de margen |
| fuzz | 64,5% | 67,5% | +3,0 [-5,5, +11,4] | 1 | inconcluso |

Replay exógeno secundario: baseline 45,0%, cuantizado 46,5%, diagnóstico secundario únicamente, no incluido en la familia Holm principal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB de pesos en Q4_K_M más overhead de contexto KV; con contexto corto, cabe en torno a 10-11 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 3090 (24 GB); en datacenter, A100, H100 o L40S con holgura para contextos largos.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más (RTX 3060 12 GB, RTX 4070 12 GB) con contexto moderado; para aprovechar el contexto de 1M se requiere mucha más VRAM por el coste del KV cache.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI con soporte GGUF o convirtiendo a otros formatos. El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-1M Q4_K_M (este repo) | 14,77B | 1M | Apache-2.0 | GGUF Q4_K_M | Evaluación de cuantización publicada; ~9 GB |
| Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | Apache-2.0 | safetensors | Modelo original de Alibaba Qwen |
| Qwen2.5-14B-Instruct (sin 1M) | ~14,7B | 32K (típico) | Apache-2.0 | safetensors, GGUF | Versión estándar sin extensión de contexto |
| Otras cuantizaciones del mismo autor | 14,77B | 1M | Apache-2.0 | GGUF F16/Q5_K_M/Q8_0 | Repositorios separados con sus propios SHA-256 |

No se dispone de comparativas de rendimiento con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El SHA-256 evaluado (`8ac4b84d...`) no estaba presente en el repositorio en el momento de la verificación de release según el propio autor; los ficheros descargables actuales tienen identidades distintas y los resultados no deben atribuírseles.
- La mayoría de familias evaluadas resultan "inconclusas" estadísticamente; "inconcluso" no equivale a "preservado". Solo `stateful_followup` y `toolcall_only` se marcan como preservados dentro de margen, y `toolcall` con techo de dificultad probado.
- El baseline BF16 se generó una sola vez y se reutilizó entre las tres precisiones, por lo que no constituye tres réplicas independientes.
- La familia `fuzz` es evidencia de regresión únicamente; el replay exógeno es diagnóstico secundario y no se agrupa con fuzz adaptativo.
- La cuantización Q4_K_M puede degradar tareas de razonamiento o MCQ; el descenso observado en `mcq` (-7,0 puntos) aunque inconcluso, merece cautela en despliegues sensibles a precisión.
- Riesgo de alucinación inherente a modelos de 14B; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no disponibles en la información proporcionada; verificar contra la model card del modelo base antes de desplegar en producción multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse en el modelo base y respetarse la atribución correspondiente.
- El contexto de 1M implica un coste de KV cache muy elevado; en la práctica, con GPUs de consumo el contexto efectivo será mucho menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q4-K-M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Resultados de evaluación: https://pbhappliedsystems.com/models/qwen2.5-14b-instruct-1m
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q4-K-M/blob/main/evaluation_summary.json
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Repositorio F16: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-F16
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q5-K-M
- Repositorio Q8_0: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q8-0
- Web del autor: https://pbhappliedsystems.com
