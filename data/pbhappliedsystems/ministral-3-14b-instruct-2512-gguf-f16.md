# pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje conversacional de tipo transformer denso desarrollado por Mistral AI, con 13.506.073.600 parámetros y publicado bajo licencia Apache-2.0. Esta ficha concreta documenta la conversión a formato GGUF en precisión BF16 realizada por PBH Applied Systems, LLC, que además acompaña el artefacto con una evaluación conductual propia (quant_eval v7.22.45) centrada en tareas agénticas: generación de JSON, seguimiento multi-turno con estado, tool calling, MCQ y robustez frente a entradas fuzz.

El modelo base está pensado para instrucciones y despliegue conversacional, con soporte de tool calling y flujos agénticos de varios pasos. La relevancia de esta publicación reside en que ofrece pesos GGUF listos para inferencia local (llama.cpp, Ollama y runtimes compatibles) junto con una metodología de evaluación reproducible por hash SHA-256, algo poco habitual en el ecosistema de cuantizaciones.

La información disponible no incluye la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos de rendimiento que se presentan son exclusivamente los de la evaluación conductual de PBH Applied Systems sobre fixtures propios, no comparables directamente con benchmarks académicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), según el modelo base Mistral |
| Parámetros totales | 13.506.073.600 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (esta publicación); también disponibles Q4_K_M, Q5_K_M y Q8_0 en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero F16/BF16, 27.020.870.656 bytes de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Mistral AI con 13,5 mil millones de parámetros. La model card de esta publicación no detalla el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron fases de RLHF, DPO o similares; esa información correspondería a la model card original de `mistralai/Ministral-3-14B-Instruct-2512-BF16`, que no se incluye en la información proporcionada.

La aportación técnica de esta publicación es la conversión a GGUF en precisión BF16 y su verificación por hash. El artefacto evaluado tiene SHA-256 `2593b4d01e56a79db0b835172773f5a984aca2b1de16de124ebe4d6459d864b6`. La model card advierte explícitamente de una inconsistencia de nomenclatura: el repositorio conserva el nombre "F16" por continuidad, pero el `file_type` registrado en la evaluación corresponde a BF16, y el dtype de los tensores no se reinspeccionó de forma independiente en esta release. Para producción conviene verificar el hash tras la descarga antes de asumir equivalencia con el artefacto evaluado.

## Capacidades

- Generación de texto conversacional multi-turno, incluyendo seguimiento de estado entre turnos (familia `stateful_followup` con 99,5 % de acierto en la evaluación de PBH).
- Generación de JSON estructurado, tanto en un solo paso como en variantes multi-paso.
- Tool calling y function calling: 95,0 % de acierto en la familia `toolcall` y 90,0 % en `toolcall_only` sobre los fixtures evaluados.
- Respuesta a preguntas de opción múltiple (MCQ) con formato controlado.
- Razonamiento agéntico de varios pasos con contratos de salida estrictos.
- Robustez frente a entradas fuzz en el rango de fixtures probado (60,0 % de pass rate).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con memoria de sesión: el modelo mantiene el estado entre turnos con alta fiabilidad en los fixtures probados (99,5 % en `stateful_followup`), lo que lo hace adecuado para chatbots de atención al cliente donde el contexto acumulado importa.
- Pipelines de extracción de datos estructurados: la generación de JSON en un solo paso y multi-paso permite integrarlo en procesos ETL que necesiten salidas parseables, aunque el pass rate en `json` (46,0 %) aconseja validación posterior y reintentos.
- Orquestación de herramientas en agentes: con un 95,0 % de acierto en tool calling sobre los fixtures evaluados, es viable para agentes que deban invocar APIs, consultar bases de datos o encadenar funciones.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede servir con llama.cpp u Ollama en hardware de consumo con la cuantización Q4_K_M (8,2 GB) o Q5_K_M (9,6 GB).
- Evaluación comparativa de cuantizaciones: los repositorios hermanos Q4_K_M, Q5_K_M y Q8_0 permiten medir la degradación de precisión frente al BF16 con la misma metodología y fixtures.
- Clasificación y triaje con formato controlado: útil en sistemas de enrutamiento de tickets o moderación donde la salida deba ajustarse a un esquema predefinido y validable.
- Prototipado de agentes en entornos sin GPU de datacenter: la versión Q4_K_M cabe en GPUs de consumo de 12-16 GB de VRAM, lo que facilita pruebas de concepto antes de escalar.

## Benchmarks y rendimiento

Resultados de la evaluación conductual de PBH Applied Systems (quant_eval v7.22.45, contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation`, fixtures v7.22.25, split `evaluation`, 200 casos por familia) sobre el artefacto BF16:

| Familia | Pass rate | IC 95 % (Wilson) | n |
|---|---:|---|---:|
| json | 46,0 % | [39,2 %, 52,9 %] | 200 |
| json_multistep | 58,5 % | [51,6 %, 65,1 %] | 200 |
| stateful_followup | 99,5 % | [97,2 %, 99,9 %] | 200 |
| mixed_brief_json | 61,0 % | [54,1 %, 67,5 %] | 200 |
| mcq | 100,0 % | [98,1 %, 100,0 %] | 200 |
| toolcall | 95,0 % | [91,0 %, 97,3 %] | 200 |
| toolcall_only | 90,0 % | [85,1 %, 93,4 %] | 200 |
| fuzz | 60,0 % | [53,1 %, 66,5 %] | 200 |

Replay exógeno secundario (diagnóstico, no incluido en la familia Holm primaria): baseline 45,0 %, cuantizado 44,5 %, adjudicación `secondary_diagnostic_only`.

Advertencias metodológicas de la propia model card: los estados de techo (`accepted_tested_range_ceiling`) en `stateful_followup`, `mcq` y `toolcall` solo acreditan dominio dentro del rango de fixtures probado; el fuzz es evidencia únicamente de regresión; y los resultados de MCQ miden corrección semántica y cumplimiento del contrato de respuesta por separado. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del artefacto BF16: aproximadamente 27 GB solo de pesos, más overhead de contexto y KV cache; en la práctica requiere 32 GB o más.
- VRAM para cuantizaciones hermanas: Q8_0 ~14,4 GB, Q5_K_M ~9,6 GB, Q4_K_M ~8,2 GB (solo pesos).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16; RTX 4090 (24 GB) para Q8_0; RTX 4080/4070 Ti Super (16 GB) o RTX 3090 (24 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 12-16 GB; BF16 no cabe en GPUs de consumo de gama alta actuales.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (esta ficha, GGUF BF16) | 13,5 B | no disponible | Apache-2.0 | GGUF | Evaluación conductual propia de PBH con pass rates por familia |
| Ministral-3-14B-Instruct-2512 Q4_K_M (repo hermano) | 13,5 B | no disponible | Apache-2.0 | GGUF | 8,2 GB de pesos; misma metodología de evaluación |
| Ministral-3-14B-Instruct-2512 Q8_0 (repo hermano) | 13,5 B | no disponible | Apache-2.0 | GGUF | 14,4 GB de pesos; misma metodología de evaluación |
| Modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16` | 13,5 B | no disponible | Apache-2.0 | safetensors/BF16 | Pesos originales sin conversión GGUF |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes (Qwen, Llama, Gemma) dentro de la misma categoría; la model card indica explícitamente que los contratos de evaluación con Qwen y con el modelo base difieren y no son agrupables.

## Limitaciones y advertencias

- El pass rate en generación JSON pura es bajo (46,0 %), con IC 95 % que llega hasta 52,9 %; no es fiable como generador de JSON sin validación y reintentos.
- El rendimiento en entradas fuzz (60,0 %) indica fragilidad ante inputs adversarios o malformados; conviene sanear y validar entradas en producción.
- Los estados de techo en `stateful_followup`, `mcq` y `toolcall` solo acreditan dominio dentro del rango de fixtures probado; no garantizan comportamiento fuera de ese rango.
- La evidencia de tool calling con techo limitado no implica cero fallos; el 95,0 % deja un 5 % de casos fallidos en el conjunto evaluado.
- La evidencia stateful se limita a un diseño de dos turnos; no se ha validado en conversaciones más largas.
- Inconsistencia de nomenclatura: el repositorio se llama "F16" pero el `file_type` evaluado es BF16; el dtype de los tensores no se reinspeccionó. Verificar el SHA-256 tras la descarga.
- La evaluación se realizó sobre un artefacto concreto identificado por hash; no es una propiedad inmutable de todos los modelos con el mismo nombre.
- El baseline se generó una sola vez y se reutilizó para las tres precisiones; no son tres replicaciones independientes.
- Sesgos conocidos, riesgo de alucinación específico e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos del modelo base de Mistral AI por si hubiera condiciones adicionales no reflejadas aquí.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Resumen JSON de la evaluación: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16/blob/main/evaluation_summary.json
- Resultados del modelo en PBH: https://pbhappliedsystems.com/models/ministral-3-14b-instruct-2512
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Repositorio Q4_K_M: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M
- Repositorio Q8_0: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q8-0
- Web de PBH Applied Systems: https://pbhappliedsystems.com
