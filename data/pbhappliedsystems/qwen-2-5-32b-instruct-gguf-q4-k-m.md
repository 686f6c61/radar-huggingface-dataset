# pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q4-K-M

## Resumen

Este repositorio contiene una cuantización GGUF Q4_K_M del modelo Qwen2.5-32B-Instruct, publicada por PBH Applied Systems, LLC, una consultora de IA aplicada. No se trata de un modelo nuevo ni de un entrenamiento adicional, sino de una conversión del modelo oficial de Alibaba Qwen a formato GGUF con cuantización de 4 bits (Q4_K_M), acompañada de una evaluación conductual comparativa frente al baseline BF16. El modelo base es un transformer denso de 32.763.876.352 parámetros con licencia Apache-2.0, orientado a instrucciones y conversación.

La relevancia de esta ficha reside en dos aspectos. Primero, ofrece una vía práctica para ejecutar un modelo de 32B en hardware más modesto que el requerido por BF16 (el artefacto evaluado pesa 19.851.336.288 bytes, unos 19,85 GB, frente a los 65,5 GB del F16). Segundo, el autor documenta un protocolo de evaluación cuantizada (quant_eval v7.22.45) con comparación por familias de tareas, intervalos de confianza y corrección de Holm, algo poco habitual en repositorios de cuantizaciones.

El modelo base Qwen2.5-32B-Instruct es conocido por su buen rendimiento en generación de código, matemáticas, JSON estructurado y tool calling, con soporte declarado de inglés y chino. Esta ficha describe tanto las capacidades heredadas del modelo base como las particularidades del artefacto cuantizado y de su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Qwen2.5-32B-Instruct |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (artefacto evaluado); el autor publica tambien F16 en repositorio separado |
| Idiomas soportados | en, zh (segun tags del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |
| Tamano del artefacto evaluado | 19.851.336.288 bytes (~19,85 GB) |
| SHA-256 evaluado | ee53db92edf3445fe585d2f86397d504e2577e5208703de07098eeffa3348cd2 |
| Fecha de creacion | 2026-04-12 |
| Ultima actualizacion | 2026-12-04 |
| Descargas | 941 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-32B-Instruct: un transformer decoder-only denso de 32,76 mil millones de parámetros. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original, ya que la model card del repositorio de cuantización no las reproduce. Para esos datos debe consultarse la model card oficial de Qwen.

La contribución técnica de este repositorio es la cuantización a Q4_K_M y su evaluación conductual. El autor documenta un contrato de evaluación (`canonical_agentic_contract_v7.22.44_...`) con fixtures congelados (SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`), ocho familias canónicas de 200 casos cada una y un replay exógeno de fuzz de 200 casos como diagnóstico secundario. La comparación es pareada frente a un baseline BF16 generado una sola vez (`Qwen2.5_32B_Instruct_20261110_214035`) y reutilizado en las tres precisiones, lo que el propio autor advierte que no constituye tres réplicas independientes del baseline.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-32B-Instruct.
- Salida estructurada en JSON, incluida la variante multi-paso (`json`, `json_multistep` en la evaluación).
- Tool calling y function calling: las familias `toolcall` y `toolcall_only` de la evaluación alcanzan el techo del fixture (94,5–98,5 % en baseline, 95,0–98,5 % en cuantizado).
- Razonamiento multi-paso con estado (`stateful_followup`), evaluado al 100 % en ambos formatos dentro del rango del fixture.
- Respuestas de opción múltiple (`mcq`), evaluadas al 100 % en ambos formatos dentro del rango del fixture.
- Capacidades multilingües limitadas a inglés y chino según los tags del repositorio.
- No se documentan en la información disponible capacidades de visión, audio, thinking mode explícito ni decodificación especulativa para este artefacto.

## Casos de uso

- Despliegue de agentes con tool calling en producción: el artefacto Q4_K_M conserva el rendimiento de tool calling del baseline BF16 dentro del margen evaluado (delta +0,5 puntos en `toolcall`, +0,0 en `toolcall_only`), por lo que es adecuado para orquestación de funciones con un coste de VRAM aproximadamente tres veces menor que F16.
- Generación de JSON para APIs y pipelines de datos: las familias `json` y `json_multistep` muestran deltas de +1,0 y −1,0 puntos respectivamente, con `json_multistep` marcado como `inconclusive`, de modo que conviene validar el esquema en producción antes de confiar en cadenas JSON largas.
- Asistentes conversacionales con seguimiento de estado: `stateful_followup` se mantiene al 100 % en el rango probado, lo que respalda su uso en diálogos con memoria de sesión a dificultad moderada.
- Servicio de preguntas y respuestas con formato de opción múltiple: `mcq` al 100 % en el rango del fixture, útil para clasificación y triaje automatizado.
- Inferencia en hardware de gama alta para consumo (una o dos GPU con 24 GB) gracias al tamaño de 19,85 GB del GGUF Q4_K_M, con llama.cpp u Ollama como backends.
- Evaluación comparativa de precisiones: el repositorio publica también F16 con SHA-256 propio, lo que permite reproducir la comparación BF16 vs Q4_K_M con los mismos fixtures.
- Filtrado y clasificación de textos en inglés y chino, limitado a esos dos idiomas según los tags.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación conductual propia del autor (quant_eval v7.22.45), no benchmarks estándar como MMLU, HumanEval o GSM8K. Se reproducen a continuación.

| Familia | Baseline BF16 | Q4_K_M | Delta (puntos), IC 95% | Holm p | Veredicto |
|---|---:|---:|---|---:|---|
| json | 62,5 % | 63,5 % | +1,0 [−4,8, +6,8] | 1 | preserved_within_margin |
| json_multistep | 63,5 % | 62,5 % | −1,0 [−7,5, +5,6] | 1 | inconclusive |
| stateful_followup | 100,0 % | 100,0 % | +0,0 [−2,5, +2,5] | 1 | ceiling_limited |
| mixed_brief_json | 100,0 % | 100,0 % | +0,0 [−2,5, +2,5] | 1 | ceiling_limited |
| mcq | 100,0 % | 100,0 % | +0,0 [−2,5, +2,5] | 1 | ceiling_limited |
| toolcall | 94,5 % | 95,0 % | +0,5 [−2,4, +3,4] | 1 | preserved_within_margin |
| toolcall_only | 98,5 % | 98,5 % | +0,0 [−3,3, +3,3] | 1 | ceiling_limited |
| fuzz | 64,0 % | 65,0 % | +1,0 [−4,8, +6,8] | 1 | preserved_within_margin |

Replay exógeno secundario: baseline 43,0 %, cuantizado 44,0 %, marcado como `secondary_diagnostic_only` y no incluido en la familia Holm principal. El autor advierte que los resultados con techo alcanzado solo acreditan dominio dentro del rango del fixture probado, y que `inconclusive` no equivale a preservado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20–22 GB con Q4_K_M (artefacto de 19,85 GB más overhead de contexto y KV cache). El F16 requiere unos 66 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o dos GPU de 24 GB en configuración multi-GPU para Q4_K_M; una sola RTX 4090 de 24 GB puede alojar los pesos, pero el margen para contexto largo es reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 24 GB similares, con contexto limitado; en GPUs de 16 GB no cabe completa sin offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama y otros backends compatibles con GGUF. El repositorio incluye el tag `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia, aunque no se detalla el backend concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| Este artefacto (Qwen2.5-32B-Instruct Q4_K_M) | 32,76 B | no disponible | GGUF Q4_K_M | Apache-2.0 | quant_eval v7.22.45 frente a BF16 |
| Qwen2.5-32B-Instruct (oficial) | 32,76 B | no disponible aquí | safetensors | Apache-2.0 | benchmarks oficiales de Qwen (no reproducidos aquí) |
| Qwen2.5-32B-Instruct F16 (mismo autor) | 32,76 B | no disponible | GGUF F16 | Apache-2.0 | mismo protocolo, baseline de la comparación |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos densos de ~30B de Meta o Mistral) no está disponible en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El artefacto evaluado tiene un SHA-256 concreto (`ee53db92...`); el autor advierte que la tarjeta documenta ese artefacto y no una propiedad inmutable de cualquier modelo con el mismo nombre. Verificar el hash tras la descarga.
- La comparación BF16 vs Q4_K_M usa un único baseline generado una vez y reutilizado en las tres precisiones, no tres réplicas independientes; la potencia estadística es limitada.
- `json_multistep` está marcado como `inconclusive`: no puede afirmarse que la cuantización preserve el rendimiento en cadenas JSON de varios pasos.
- Varias familias alcanzan el techo del fixture (100 %); el autor subraya que esto solo acredita dominio dentro del rango probado y no capacidad más allá de él.
- El replay de fuzz es solo diagnóstico secundario y no forma parte de la familia Holm principal.
- Idiomas soportados limitados a inglés y chino según los tags; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para este artefacto; se heredan los del modelo base, no descritos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen2.5-32B-Instruct mantiene esa misma licencia en su publicación oficial.
- El repositorio tiene 0 likes y 941 descargas; la adopción es baja y el mantenimiento depende de un único publicador.
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q4-K-M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio F16 del mismo autor: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-F16
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q4-K-M/blob/main/evaluation_summary.json
- Resultados del modelo en el sitio del autor: https://pbhappliedsystems.com/models/qwen2.5-32b-instruct
- Demo de agente: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
