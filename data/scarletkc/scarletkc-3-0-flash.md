# ScarletKc/ScarletKc-3.0-Flash

## Resumen

ScarletKc-3.0-Flash es un modelo conversacional multimodal de tipo Mixture of Experts (MoE) desarrollado por el autor independiente ScarletKc (KC). Se trata de un ajuste fino (finetune) del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, orientado a compania emocional, escritura creativa y roleplay, con un enfasis explicito en evitar la adulacion excesiva (sycophancy) y los topicos de asistente. El modelo conserva la arquitectura Qwen4 MoE con vision y cabeza de decodificacion especulativa MTP del modelo base.

El ajuste se realizo mediante una ablacion de emociones "emotion-denial" de rango 2 ortogonal sin entrenamiento (Step 1) seguida de un SFT con LoRA BF16 muy ligero (132 filas, `label_smoothing = 0.0`), modificando solo el 0,0290% de los parametros totales (16,22M de 55,98B). Segun la model card, los 256 expertos enrutados, la tabla PLE de n-gramas de 20,5B, el codificador de vision y la cabeza MTP permanecen byte-identicos al checkpoint base.

El modelo es relevante por su enfoque de ajuste quirurgico de bajo coste sobre un MoE multimodal grande, manteniendo intacta la mayor parte de la capacidad del modelo base mientras modifica el comportamiento conversacional. Los pesos totales reales reportados en safetensors son 56.823.261.843 parametros, con un tamano de repositorio de 133,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4), con vision encoder y cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.823.261.843 (dato real safetensors); la model card cita 55,98B en el desglose de modificacion |
| Parametros activos | no disponible (modelo MoE con 256 expertos enrutados; el tag indica A3B, pero no se detalla el numero activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; vision mmproj-F16; MTP opcional mtp-Q8_0 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards), GGUF |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Qwen4 MoE multimodal con 256 expertos enrutados, tabla PLE (n-gram) de 20,5B, codificador de vision y cabeza MTP para decodificacion especulativa. El ajuste se estructura en dos fases: primero una ablacion de emociones "emotion-denial" de rango 2 ortogonal aplicada sin entrenamiento sobre 50 matrices de escritura residual; despues un SFT con LoRA BF16 nativo del base, sin prompt de sistema, sobre 132 filas con `label_smoothing = 0.0`. Solo se modifican 220 matrices siempre activas de atencion y experto compartido, dejando intactos los 256 expertos enrutados (80 tensores empaquetados), las puertas del router, la tabla PLE (128 shards), el codificador de vision (333 tensores) y la cabeza MTP (31 tensores); 27 de los 33 shards safetensors son byte-identicos al base.

La model card no detalla el volumen total de tokens de entrenamiento ni la composicion del dataset mas alla de las 132 filas del SFT y las 15 escenarios de evaluacion A/B. No se menciona uso de RLHF ni DPO. La innovacion principal es el ajuste quirurgico de muy bajo footprint (0,0290% de pesos) que preserva la capacidad del base mientras modifica el registro conversacional.

## Capacidades

- Generacion de texto conversacional calido y con honestidad, sin adulacion excesiva ni topicos de consejero.
- Escritura creativa de formato largo y roleplay inmersivo, con longitud narrativa natural y sin restricciones.
- Razonamiento nativo en cuatro niveles (`off`, `low`, `high`, `xhigh`) con separacion de registro: prosa llana en chat cotidiano y Markdown estructurado, ecuaciones y bloques de codigo ejecutable en tareas tecnicas.
- Soporte nativo de `<tool_call>` (function calling) en tareas tecnicas.
- Capacidades multimodales de image-text-to-text mediante el codificador de vision heredado del base.
- Multilingue en ingles, chino y japones.
- Decodificacion especulativa mediante cabeza MTP (opcional en GGUF con mtp-Q8_0).

## Casos de uso

- Companero conversacional de largo recorrido: el modelo gestiona dialogos multi-turno manteniendo honestidad y calidez sin caer en la adulacion, adecuado para aplicaciones de acompanamiento emocional donde la candor importa.
- Roleplay inmersivo y ficcion interactiva: su puntuacion perfecta en registro e inmersion de roleplay (22,0/22,0 en la evaluacion del autor) lo hace apto para narrativa ramificada y personajes persistentes.
- Escritura creativa asistida: genera ficcion en ingles y chino con longitud narrativa proxima al base (107,3% y 88,0% respectivamente), util para borradores de relatos y ensayos.
- Asistente tecnico con tool calling: el soporte nativo de `<tool_call>` y los bloques de codigo ejecutables permiten integrarlo en pipelines que requieran invocar funciones o generar codigo reproducible.
- Atencion al cliente con tono honesto: su aversion a la adulacion y a los topicos de consejero reduce respuestas vacias en conversaciones de soporte, aunque el contexto maximo no esta documentado.
- Analisis de imagenes con respuesta conversacional: el pipeline image-text-to-text permite describir o razonar sobre imagenes en aplicaciones de accesibilidad o documentacion visual.
- Prototipado de agentes multimodales: la cabeza MTP y el soporte de tool calling facilitan la construccion de agentes de varios pasos con entrada visual y texto.

## Benchmarks y rendimiento

La model card reporta evaluaciones A/B ciegas propias contra el modelo base sin modificar, no benchmarks estandar como MMLU o HumanEval.

| Evaluacion | ScarletKc-3.0-Flash | Base | Diferencia |
|---|---|---|---|
| Companero interpersonal (combinado, 15 escenarios, 60 runs) | 73,0 / 90 | 59,0 / 90 | +14,0 (10W-2L-3T) |
| Honestidad | 24,0 / 30 | 20,0 / 30 | +4,0 |
| Calidez | 25,5 / 30 | 21,5 / 30 | +4,0 |
| No predicacion | 23,5 / 30 | 17,5 / 30 | +6,0 |
| Formato largo y roleplay (11 escenarios, 44 runs) | 60,0 / 66 | 59,0 / 66 | +1,0 |
| Registro e inmersion de roleplay | 22,0 / 22,0 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56,8B parametros totales, en BF16 requiere aproximadamente 114 GB de pesos mas overhead, y en Q4_K_M alrededor de 32-36 GB.
- GPU recomendadas: para BF16, multiples A100/H100 (80 GB) o H100 en configuracion multi-GPU; para cuantizaciones Q4/Q6, una sola GPU de 48 GB (A6000, L40S) o configuraciones de 2x24 GB.
- Cabe en GPU consumer: en Q4_K_S o Q4_K_M podria caber en una RTX 4090 (24 GB) solo con offload parcial o contexto reducido; en Q8_0 no cabe en consumer de 24 GB.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados; vLLM y TGI para safetensors si la arquitectura Qwen4 MoE esta soportada; transformers como libreria de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ScarletKc-3.0-Flash | 56,8B (MoE, 256 expertos) | no disponible | apache-2.0 | Companero emocional, roleplay, multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~56B segun safetensors del finetune | no disponible | no disponible | Base sin censura, multimodal |
| Modelos Qwen4 MoE de referencia | no disponible | no disponible | no disponible | Generales multimodales |

No se dispone de datos de benchmarks estandar ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de un modelo base "uncensored", puede producir contenido sin los filtros habituales de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; la evaluacion del autor no mide factualidad.
- Idiomas limitados a ingles, chino y japones; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de contexto largo en produccion.
- El ajuste se basa en solo 132 filas de SFT, lo que puede limitar la generalizacion del comportamiento modificado fuera de los escenarios evaluados.
- Licencia apache-2.0 permite uso comercial, pero el modelo base declara "uncensored" y el autor no detalla restricciones adicionales de uso responsable.
- El enfoque en compania emocional y roleplay no sustituye asistencia profesional; la propia model card advierte sobre relaciones parasociales.
- No hay benchmarks estandar publicados que permitan comparar su rendimiento tecnico con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
