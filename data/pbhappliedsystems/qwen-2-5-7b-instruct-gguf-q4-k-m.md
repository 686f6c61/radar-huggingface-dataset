# pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M

## Resumen

Este repositorio no contiene un modelo nuevo, sino una evaluación conductual de la cuantización Q4_K_M del modelo Qwen2.5-7B-Instruct, publicada por PBH Applied Systems, LLC en el marco de su suite quant_eval v7.22.45. El modelo subyacente, Qwen2.5-7B-Instruct, es un transformer decoder-only de 7.615.616.512 parámetros desarrollado por Alibaba Qwen, ajustado por instrucciones y distribuido bajo licencia Apache-2.0. La aportación del repositorio es un informe comparativo entre la línea base en BF16 y la versión cuantizada a Q4_K_M, con intervalos de confianza y corrección de Holm sobre ocho familias de tareas agenticas.

La relevancia práctica reside en que cuantificar a 4 bits suele degradar capacidades de seguimiento de instrucciones estructuradas y de uso de herramientas, y este trabajo mide ese efecto familia por familia en lugar de agregarlo en una única puntuación. El artefacto evaluado ocupa 4.683.073.952 bytes y su SHA-256 está registrado, aunque el autor advierte explícitamente de que ese fichero no estaba presente en el repositorio en el momento de la verificación de la release, por lo que los resultados no deben atribuirse a los ficheros descargables actuales.

El repositorio pesa 4,7 GB y acumula 577 descargas y 1 like. No se han subido pesos como parte de esta publicación de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado por instrucciones |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, extensibles a 131.072; dato no verificado en este repositorio) |
| Tipos de cuantizacion | Q4_K_M (artefacto evaluado); el autor publica tambien F16, Q5_K_M y Q8_0 en repositorios hermanos |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion del modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5, con 7.615.616.512 parámetros en precisión completa, ajustado mediante instrucciones sobre la base preentrenada de Qwen. La model card de este repositorio no documenta la composición del dataset de preentrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde a la model card original de Qwen/Qwen2.5-7B-Instruct, no incluida aquí.

La innovación técnica documentada en este repositorio no está en el modelo sino en la metodología de evaluación. Se emplea un contrato canónico (`canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation_qwen25_complete_publisher_decoding`) con fixtures versionados (SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`), ocho familias canónicas de 200 casos cada una y un replay exógeno de fuzz de 200 casos como diagnóstico secundario. La comparación es pareada contra una línea base BF16 generada una sola vez (`Qwen2.5_7B_Instruct_20261109_034734`) y reutilizada en las tres precisiones, con intervalos de confianza al 95 % y ajuste de Holm para comparaciones múltiples. El autor subraya que el pooling directo exige contrato, hash de fixtures y split idénticos, y que la etiqueta de versión por sí sola no basta.

## Capacidades

- Generación de texto conversacional multi-turno, en el formato de chat de Qwen2.5-Instruct.
- Producción de JSON estructurado, incluida la variante multietapa (`json_multistep`) evaluada en el informe.
- Seguimiento de estado entre turnos (`stateful_followup`): mantiene información de turnos previos en conversaciones encadenadas.
- Uso de herramientas y function calling (`toolcall`, `toolcall_only`), con invocación de herramientas en un solo paso y en cadenas con estado.
- Respuestas de opción múltiple (`mcq`) y formato breve combinado con JSON (`mixed_brief_json`).
- Robustez ante entradas degradadas o adversariales (`fuzz`), medida como diagnóstico de regresión.
- Capacidades multilingües: no disponibles en la información proporcionada para este artefacto.
- Modo de razonamiento extendido, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de asistentes conversacionales en CPU o GPU de gama media: el GGUF Q4_K_M de 4,68 GB permite servir el modelo con llama.cpp u Ollama en hardware modesto, manteniendo el 99,5 % de acierto en `mixed_brief_json` respecto a BF16 según el informe.
- Extracción de datos estructurados en pipelines ETL: la familia `json_multistep` muestra una mejora de +14,5 puntos frente a BF16 (IC 95 % [+6,8, +21,4], Holm p = 2,38e-07), lo que respalda su uso en generación de JSON encadenado con esquemas intermedios.
- Agentes con llamada a herramientas: la mejora de +6,5 puntos en `toolcall` (IC 95 % [+1,1, +11,6], Holm p = 0,0017) sugiere que la cuantización no degrada el function calling y puede incluso favorecerlo en los fixtures evaluados; adecuado para orquestadores de APIs y asistentes de operaciones.
- Clasificación y respuesta a preguntas de opción múltiple: el resultado `preserved_within_margin` en `mcq` (83,5 % frente a 83,0 %) permite usar la versión cuantizada en tareas de triaje y enrutamiento sin pérdida medible.
- Chatbots de soporte con memoria de conversación: la familia `stateful_followup` se mantiene en el rango de preservación dentro del margen (78,0 % frente a 75,5 %, resultado no concluyente), lo que hace viable el despliegue en atención al cliente con contexto de sesión, asumiendo la incertidumbre estadística declarada.
- Evaluación comparativa de cuantizaciones en CI: el repositorio publica hashes SHA-256 por precisión (F16, Q4_K_M, Q5_K_M, Q8_0), lo que permite verificar que el artefacto servido coincide con el evaluado antes de promover una versión a producción.
- Prototipado e investigación en entornos sin GPU dedicada: el tamaño de 4,68 GB cabe en memoria unificada de equipos de consumo, lo que facilita experimentación con agentes y pipelines de decoding sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados del informe quant_eval v7.22.45, comparación pareada BF16 frente a Q4_K_M sobre ocho familias de 200 casos:

| Familia | BF16 | Q4_K_M | Delta (puntos), IC 95 % | p bruto | p Holm | Veredicto |
|---|---:|---:|---|---:|---:|---|
| json | 42,5 % | 38,5 % | -4,0 [-10,9, +3,1] | 0,115318 | 0,69191 | no concluyente |
| json_multistep | 48,0 % | 62,5 % | +14,5 [+6,8, +21,4] | 2,98e-08 | 2,38e-07 | mejora mas alla del margen |
| stateful_followup | 75,5 % | 78,0 % | +2,5 [-7,2, +12,1] | 0,532709 | 1 | no concluyente |
| mixed_brief_json | 99,5 % | 99,5 % | +0,0 [-3,3, +3,3] | 1 | 1 | preservado, techo de dificultad |
| mcq | 83,0 % | 83,5 % | +0,5 [-3,7, +4,7] | 1 | 1 | preservado dentro del margen |
| toolcall | 70,0 % | 76,5 % | +6,5 [+1,1, +11,6] | 0,000244141 | 0,00170898 | mejora estadisticamente significativa |
| toolcall_only | 80,5 % | 81,0 % | +0,5 [-4,2, +5,2] | 1 | 1 | preservado dentro del margen |
| fuzz | 52,0 % | 53,0 % | +1,0 [-5,6, +7,5] | 0,803619 | 1 | no concluyente |

Replay exógeno secundario: BF16 38,0 %, Q4_K_M 38,0 %, veredicto `secondary_diagnostic_only`; no forma parte de la familia Holm primaria ni se agrupa con el fuzz adaptativo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluación conductual propia del publicador, no comparables con puntuaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (pesos de 4,68 GB más overhead de contexto KV); alrededor de 8 GB con Q5_K_M (5,44 GB); unos 10-11 GB con Q8_0 (8,10 GB); y 16-20 GB para F16 (15,24 GB de pesos).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para F16 y para servir varias réplicas en paralelo.
- Cabe en GPU de consumo: sí, Q4_K_M y Q5_K_M en tarjetas de 8-12 GB; Q8_0 requiere 12-16 GB; F16 no cabe en GPU de consumo de una sola unidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con backend GGUF), TGI (soporte GGUF), así como los endpoints compatibles indicados en los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M | 7,62 B | no disponible | Apache-2.0 | GGUF Q4_K_M | Evaluacion conductual propia con hashes por precision |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 nativos (131.072 extendido) | Apache-2.0 | safetensors | Modelo base original, sin cuantizar |
| pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16 | 7,62 B | no disponible | Apache-2.0 | GGUF F16 | Misma evaluacion, linea base sin cuantizar (15,24 GB) |
| pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M | 7,62 B | no disponible | Apache-2.0 | GGUF Q5_K_M | Misma evaluacion, mayor precision (5,44 GB) |
| pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0 | 7,62 B | no disponible | Apache-2.0 | GGUF Q8_0 | Misma evaluacion, casi sin perdida (8,10 GB) |

No se dispone de datos de benchmarks comparables con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- El artefacto con SHA-256 evaluado (`dcbe3199...e5137eae`) no estaba presente en el repositorio en el momento de la verificación de la release; los ficheros descargables actuales, si existen, tienen identidades distintas y los resultados no deben atribuírseles. El autor no subió pesos como parte de esta publicación.
- El repositorio documenta una evaluación, no un modelo listo para producción: antes de servir el GGUF es necesario verificar que el hash coincide con el evaluado.
- La línea base BF16 se generó una sola vez y se reutilizó en las tres precisiones; no son tres replicaciones independientes.
- Los resultados marcados como `inconclusive` (json, stateful_followup, fuzz) no equivalen a preservación de capacidad; el criterio de preservación exige el margen pareado registrado, no la mera ausencia de diferencia significativa.
- El resultado `mixed_brief_json` está limitado por el techo de dificultad de los fixtures (99,5 % en ambas precisiones); no demuestra capacidad más allá del rango evaluado.
- El replay exógeno de fuzz es solo diagnóstico secundario y no se agrupa con el fuzz adaptativo.
- Los informes de pago y la evidencia fuente no son adjuntos gratuitos del repositorio; el JSON de resumen es un derivado con campos seleccionados, no un bundle sellado completo.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación específicas de este artefacto en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; el autor no impone restricciones adicionales en la model card, pero conviene revisar los términos del modelo base Qwen2.5-7B-Instruct.
- El repositorio no incluye métricas de latencia ni throughput, por lo que el dimensionamiento de producción debe medirse in situ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/qwen2.5-7b-instruct
- Resumen JSON de la evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M/blob/main/evaluation_summary.json
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Repositorio F16: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M
- Repositorio Q8_0: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0
- Sitio del publicador: https://pbhappliedsystems.com
