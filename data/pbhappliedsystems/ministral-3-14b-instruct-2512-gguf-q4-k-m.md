# pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje conversacional de 13.506.073.600 parámetros desarrollado por Mistral AI, distribuido bajo licencia Apache-2.0. Esta ficha concreta documenta la conversión a formato GGUF con cuantización Q4_K_M realizada por PBH Applied Systems, LLC, que además publica una evaluación conductual comparativa frente al artefacto base en BF16. El modelo está pensado para tareas de instrucción, generación de JSON estructurado, tool calling y razonamiento multi-turno, con un tamaño que lo sitúa en la franja de modelos desplegables en una sola GPU de gama alta o en hardware consumer con cuantización agresiva.

La relevancia de esta publicación no reside tanto en el modelo base como en la metodología de evaluación de cuantización: PBH Applied Systems aporta un contrato de evaluación reproducible (`canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation`), hashes SHA-256 de los artefactos evaluados y comparaciones pareadas por familia de tareas con intervalos de confianza al 95 % y corrección de Holm. Esto permite a un desarrollador saber qué se degrada exactamente al pasar de BF16 a Q4_K_M antes de desplegar en producción.

El artefacto Q4_K_M ocupa 8.239.072.256 bytes (aproximadamente 8,2 GB) y el repositorio completo 16,5 GB, lo que incluye otras precisiones y material de evaluación. La model card advierte explícitamente de que los resultados están vinculados al hash del artefacto evaluado y no son una propiedad inmutable de cualquier modelo con el mismo nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral AI; la model card de esta conversión no detalla la arquitectura interna) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicación); F16 y Q5_K_M referenciadas en la tabla de procedencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del artefacto evaluado | 8.239.072.256 bytes (Q4_K_M) |
| SHA-256 del artefacto evaluado | `7932abfeba55dc0bf8127484da3f2c6b8d0d73f7309cc4505029e81bd4067255` |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Framework de evaluacion | quant_eval v7.22.45 |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, número de capas o composición del dataset de entrenamiento). Lo que sí está documentado es el proceso de cuantización: la conversión a GGUF Q4_K_M fue realizada por PBH Applied Systems y verificada mediante hash SHA-256 del artefacto resultante, con un total de 8.239.072.256 bytes de pesos evaluados. La cuantización Q4_K_M es un esquema de cuantización de bloques con mezcla de precisiones (4 bits para la mayoría de tensores, con algunos componentes en 5-6 bits), habitual en el ecosistema llama.cpp.

El elemento técnico diferencial de esta publicación es el marco de evaluación `quant_eval v7.22.45`, que define un contrato canónico con fixtures congelados (hash `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). El baseline en BF16 se generó una sola vez (`Ministral_3_14B_Instruct_2512_20261109_233107`) y se reutilizó para las tres precisiones, por lo que no constituye tres réplicas independientes. La comparación es pareada por familia de tareas, con ocho familias canónicas de 200 casos cada una más un replay exógeno de fuzz de 200 casos como diagnóstico secundario.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno.
- Producción de JSON estructurado, incluido JSON multi-paso (familias `json` y `json_multistep` en la evaluación).
- Tool calling y function calling, con familias específicas `toolcall` y `toolcall_only` evaluadas.
- Seguimiento de estado conversacional entre turnos (familia `stateful_followup`, con diseño de dos turnos en la evaluación).
- Respuesta a preguntas de opción múltiple (familia `mcq`).
- Modo de respuesta breve combinada con JSON (familia `mixed_brief_json`), que resulta ser el punto débil de la cuantización Q4_K_M.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- **Asistentes conversacionales con estado**: el modelo obtiene un 100 % en la familia `stateful_followup` del conjunto de evaluación (frente a 99,5 % en BF16), lo que lo hace adecuado para diálogos de dos turnos donde el modelo debe recordar y aplicar información previa. Para producción conviene validar con diálogos más largos, ya que la evidencia solo cubre el diseño de dos turnos probado.

- **Generación de JSON para APIs**: las familias `json` (47,0 %) y `json_multistep` (59,0 %) se preservan dentro del margen respecto a BF16, por lo que el modelo puede emplearse para rellenar payloads estructurados en integraciones backend. No obstante, los porcentajes absolutos son moderados, así que conviene añadir validación de esquema y reintentos.

- **Agentes con tool calling**: la familia `toolcall` alcanza el 95 % y `toolcall_only` el 89 %, ambas preservadas respecto a BF16. Es un candidato razonable para orquestadores de agentes que necesitan invocar funciones con argumentos estructurados, siempre que se acepte que la evidencia está limitada por el techo de dificultad del fixture.

- **Clasificación y extracción mediante MCQ**: el 100 % en `mcq` (ceiling aceptado) permite usar el modelo para tareas de selección entre opciones, como enrutamiento de consultas o etiquetado controlado, dentro del rango de dificultad probado.

- **Despliegue en hardware con VRAM limitada**: con 8,2 GB de pesos en Q4_K_M, el modelo cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en GPUs de datacenter con holgura. Es apto para servir vía llama.cpp u Ollama en estaciones de trabajo.

- **Evaluación de regresiones de cuantización en CI**: el repositorio incluye `evaluation_summary.json` y un contrato reproducible, lo que permite a un equipo integrar comprobaciones automáticas de que una nueva cuantización no degrada las familias críticas antes de promoverla a producción.

- **Réplica de experimentos de cuantización**: investigadores pueden reproducir la comparación BF16 vs Q4_K_M usando los hashes y fixtures documentados, aunque la model card advierte de que los informes completos y la evidencia fuente no son adjuntos gratuitos del repositorio.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación conductual propia (quant_eval v7.22.45), no de benchmarks estándar tipo MMLU o HumanEval. Se presentan como comparación pareada BF16 vs Q4_K_M por familia:

| Familia | BF16 | Q4_K_M | Delta (pp) | IC 95 % | Holm p | Veredicto |
|---|---:|---:|---:|---|---:|---|
| json | 46,0 % | 47,0 % | +1,0 | [-4,8, +6,8] | 1 | preservado dentro del margen |
| json_multistep | 58,5 % | 59,0 % | +0,5 | [-2,4, +3,4] | 1 | preservado dentro del margen |
| stateful_followup | 99,5 % | 100,0 % | +0,5 | [-2,4, +3,4] | 1 | preservado, techo de dificultad |
| mixed_brief_json | 61,0 % | 51,0 % | -10,0 | [-16,3, -3,2] | 8,77e-05 | degradado, significativo |
| mcq | 100,0 % | 100,0 % | 0,0 | [-2,5, +2,5] | 1 | preservado, techo de dificultad |
| toolcall | 95,0 % | 95,0 % | 0,0 | [-2,5, +2,5] | 1 | preservado, techo de dificultad |
| toolcall_only | 90,0 % | 89,0 % | -1,0 | [-4,9, +2,9] | 1 | preservado dentro del margen |
| fuzz | 60,0 % | 60,0 % | 0,0 | [-7,2, +7,2] | 1 | no concluyente |

Replay exógeno secundario: BF16 45,0 % vs Q4_K_M 44,5 %, clasificado como diagnóstico secundario y no incluido en la familia Holm principal.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos Q4_K_M ocupan 8,2 GB; con overhead de contexto y caché KV, se recomienda un mínimo de 10-12 GB de VRAM para ventanas de contexto moderadas.
- **GPU de datacenter**: A100 (40/80 GB), H100, L40S o similares permiten servir el modelo con contexto largo y concurrencia.
- **GPU consumer**: cabe en RTX 3060 12 GB, RTX 4070 / 4070 Ti (12-16 GB), RTX 4080 / 4090 (16-24 GB) y en GPUs AMD equivalentes con soporte ROCm. En 8 GB no entra con holgura.
- **Opciones de despliegue**: llama.cpp, Ollama, y servidores compatibles con GGUF. La model card incluye la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- **Latencia y throughput**: no disponible en la información proporcionada.
- **CPU-only**: viable con llama.cpp pero con throughput bajo; no recomendado para producción interactiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---:|---|---|---|---|
| Ministral-3-14B-Instruct-2512 Q4_K_M (esta ficha) | 13,5 B | no disponible | Apache-2.0 | GGUF, 8,2 GB, Hugging Face | Evaluación de cuantización documentada con hashes |
| Ministral-3-14B-Instruct-2512 BF16 (base) | 13,5 B | no disponible | Apache-2.0 | safetensors/GGUF F16, 27,0 GB | Baseline de la comparación |
| Ministral-3-14B-Instruct-2512 Q5_K_M | 13,5 B | no disponible | Apache-2.0 | GGUF | Referenciado en la tabla de procedencia, sin cifras completas en la información disponible |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros autores (por ejemplo, Llama, Qwen o Gemma de tamaño similar) en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento entre familias.

## Limitaciones y advertencias

- **Degradación significativa en `mixed_brief_json`**: la cuantización Q4_K_M pierde 10 puntos porcentuales (61 % → 51 %) con significación estadística tras corrección de Holm. Si el caso de uso combina respuestas breves con JSON, conviene usar Q5_K_M o F16.
- **Evidencia limitada por techos de dificultad**: los resultados al 100 % en `mcq`, `toolcall` y `stateful_followup` solo demuestran dominio dentro del rango de fixtures probado, no capacidad general.
- **Fuzz no concluyente**: la familia `fuzz` no permite afirmar preservación ni degradación al umbral del 75 %.
- **Baseline no replicado**: el BF16 se generó una sola vez y se reutilizó para las tres precisiones; no hay tres réplicas independientes.
- **Resultados ligados al hash**: los números solo aplican si el GGUF servido coincide con el SHA-256 documentado; cualquier reconversión invalida la comparación.
- **Idiomas no documentados**: no se especifica cobertura multilingüe; asumir inglés como idioma principal hasta verificación.
- **Riesgo de alucinación**: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos generativos, especialmente en JSON multi-paso donde la tasa de acierto es del 59 %.
- **Licencia Apache-2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base de Mistral AI y de los pesos originales.
- **Sesgos**: no documentados en la información proporcionada.
- **Contexto**: la longitud de contexto no está indicada, lo que impide planificar despliegues con ventanas largas sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/ministral-3-14b-instruct-2512
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M/blob/main/evaluation_summary.json
- Cuantización F16: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16
- Cuantización Q5_K_M: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
