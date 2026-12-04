# pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0

## Resumen

Este repositorio no contiene un modelo nuevo, sino una evaluación de cuantización del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por PBH Applied Systems, LLC, una consultora de IA aplicada. El artefacto evaluado es una conversión a GGUF en precisión Q8_0 del checkpoint instruct original, con un tamaño de pesos de 8.098.525.600 bytes (aproximadamente 8,1 GB) y un SHA-256 registrado. La licencia declarada es Apache-2.0, heredada del modelo base.

El interés de esta ficha es doble. Por un lado, documenta el comportamiento de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros con 128.000 tokens de contexto y licencia permisiva, muy utilizado en despliegues locales. Por otro, presenta una metodología de evaluación conductual (quant_eval v7.22.45) que compara el artefacto Q8_0 contra una línea base BF16 mediante pruebas pareadas de McNemar y corrección de Holm sobre ocho familias de tareas.

La advertencia principal del autor es explícita: el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de publicación, y no se subieron pesos como parte de esta entrega de resultados. Por tanto, los resultados no deben atribuirse a ficheros descargables con identidad distinta, y la disponibilidad del artefacto evaluado debe comprobarse por hash antes de usar estas cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun el modelo base |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | Q8_0 en este repositorio; el autor publica tambien F16, Q4_K_M y Q5_K_M en repositorios separados |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (quantizacion Q8_0) |
| Tamano del artefacto evaluado | 8.098.525.600 bytes |
| SHA-256 evaluado | df22aa8ffab47050955cc32f4ad36ff6a831059edb6c6c25cef7053f256deb0c |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7.600 millones de parametros, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento, ajuste supervisado y optimizacion por preferencias. La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas; esos datos pertenecen a la documentacion del modelo original.

La contribucion tecnica de este repositorio es la conversion a GGUF Q8_0 y su evaluacion conductual. El proceso de cuantizacion Q8_0 aplica cuantizacion de bloque de 8 bits con escala por bloque, lo que reduce el peso de 15,2 GB (F16) a 8,1 GB con perdida teorica muy baja. La evaluacion se realizo bajo el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation_qwen25_complete_publisher_decoding`, con fixtures fijados por hash (`b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`) y ocho familias canonicas de 200 casos cada una, mas una replay exogena de fuzz de 200 casos como diagnostico secundario. La linea base BF16 se genero una sola vez (`Qwen2.5_7B_Instruct_20261109_034734`) y se reutilizo en las tres precisiones, lo que el autor senala explicitamente como limitacion metodologica: no son tres replicas independientes.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, con soporte declarado en la documentacion del modelo base.
- Tool calling y function calling: la evaluacion incluye familias especificas (`toolcall`, `toolcall_only`) con tasas del 70,0 % y 80,5 % en la linea base.
- Razonamiento multi-paso con estado: familia `stateful_followup` evaluada con 75,5 % en baseline y 77,5 % en Q8_0.
- Salida estructurada en JSON, incluida la variante multistep (`json`, `json_multistep`, `mixed_brief_json`).
- Respuesta a preguntas de opcion multiple (`mcq`), con 83,0 % en baseline.
- Capacidades multilingues: no disponibles en la informacion proporcionada para este artefacto.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional: el artefacto Q8_0 ocupa 8,1 GB y cabe en GPUs de consumo con 12 GB o mas de VRAM, lo que permite ejecutar Qwen2.5-7B-Instruct en estaciones de trabajo sin depender de la nube.
- Automatizacion de tool calling en pipelines internos: la familia `toolcall_only` alcanza 82,5 % en Q8_0, por lo que el modelo es adecuado para orquestar llamadas a APIs con esquemas bien definidos y validacion posterior.
- Extraccion de datos estructurados: las familias `json` y `json_multistep` miden la capacidad de producir JSON valido en una y varias etapas; util para convertir texto libre en registros de base de datos con un validador de esquema como red de seguridad.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia metodologica para medir si Q8_0 degrada el comportamiento frente a BF16 antes de adoptar una precision concreta en produccion.
- Generacion de codigo asistida en IDE: el modelo base soporta generacion y explicacion de codigo; con Q8_0 se obtiene una calidad cercana a F16 a un coste de memoria aproximadamente la mitad.
- Clasificacion y triage con contexto largo: los 128.000 tokens de contexto del modelo base permiten procesar documentos extensos en una sola pasada para tareas de resumen o clasificacion.
- Chatbot de atencion al cliente con estado: la familia `stateful_followup` valida el mantenimiento de contexto entre turnos, adecuado para conversaciones multi-turno con seguimiento de incidencias.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion conductual del autor, que compara Q8_0 contra una linea base BF16 sobre ocho familias de 200 casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Familia | Baseline BF16 | Q8_0 | Delta (puntos), IC 95 % | p bruto | p Holm | Veredicto |
|---|---:|---:|---|---:|---:|---|
| json | 42,5 % | 41,5 % | -1,0 [-4,2, +2,2] | 0,5 | 1 | preserved_within_margin |
| json_multistep | 48,0 % | 50,5 % | +2,5 [-2,6, +7,5] | 0,179687 | 1 | preserved_within_margin |
| stateful_followup | 75,5 % | 77,5 % | +2,0 [-2,9, +6,8] | 0,289062 | 1 | preserved_within_margin |
| mixed_brief_json | 99,5 % | 99,5 % | +0,0 [-3,3, +3,3] | 1 | 1 | preserved_at_tested_difficulty_ceiling_limited |
| mcq | 83,0 % | 82,5 % | -0,5 [-3,4, +2,4] | 1 | 1 | preserved_within_margin |
| toolcall | 70,0 % | 70,0 % | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| toolcall_only | 80,5 % | 82,5 % | +2,0 [-1,8, +5,7] | 0,125 | 1 | preserved_within_margin |
| fuzz | 52,0 % | 52,0 % | +0,0 [-4,5, +4,5] | 1 | 1 | preserved_within_margin |

Replay exogena secundaria: baseline 38,0 %, Q8_0 38,5 %, veredicto `secondary_diagnostic_only`. No forma parte de la familia primaria de Holm ni se agrupa con el fuzz adaptativo. El autor advierte que la preservacion se declara por el margen pareado registrado, no por ausencia de significacion estadistica, y que el resultado de `mixed_brief_json` esta limitado por el techo de dificultad de los fixtures.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 8,1 GB solo de pesos; con overhead de contexto y cache KV, entre 9 y 11 GB para ventanas moderadas.
- VRAM para otras precisiones del mismo autor: Q4_K_M 4,7 GB, Q5_K_M 5,4 GB, F16 15,2 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio concurrente; RTX 4090 (24 GB) para una sola instancia con contexto amplio.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 12 GB o mas para Q8_0; para 8 GB conviene Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa y requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato en este repo | Evaluacion publicada |
|---|---:|---:|---|---|---|
| Qwen2.5-7B-Instruct Q8_0 (este) | 7,6 B | 128.000 | Apache-2.0 | GGUF Q8_0 | Si, quant_eval v7.22.45 |
| Qwen2.5-7B-Instruct Q4_K_M (mismo autor) | 7,6 B | 128.000 | Apache-2.0 | GGUF Q4_K_M | Si, mismo contrato |
| Qwen2.5-7B-Instruct F16 (mismo autor) | 7,6 B | 128.000 | Apache-2.0 | GGUF F16 | Si, mismo contrato |
| Meta Llama 3.1 8B Instruct | 8,0 B | 128.000 | Llama 3.1 Community | safetensors, GGUF | No en esta informacion |

La comparacion con Llama 3.1 8B se ofrece como referencia de categoria (mismo orden de magnitud y contexto), pero no se dispone de resultados de benchmarks de este repositorio para establecer una comparacion cuantitativa directa. Los tres artefactos del mismo autor comparten contrato y fixtures, por lo que son los unicos estrictamente comparables entre si segun la metodologia descrita.

## Limitaciones y advertencias

- El SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificacion de publicacion; los ficheros descargables, si existen, tienen identidad distinta y no deben asociarse a estos resultados.
- No se subieron pesos como parte de esta entrega de resultados: el repositorio documenta una evaluacion, no necesariamente un artefacto listo para inferencia.
- La linea base BF16 se genero una sola vez y se reutilizo en las tres precisiones; no son replicas independientes, lo que limita la inferencia estadistica entre precisiones.
- El resultado de `mixed_brief_json` esta en el techo de dificultad de los fixtures (99,5 %) y no demuestra capacidad mas alla de ese rango.
- El fuzz es evidencia solo de regresion y la replay exogena es un diagnostico secundario, no parte de la familia primaria de Holm.
- Los informes de pago y la evidencia fuente no son adjuntos gratuitos del repositorio; la reproducibilidad completa no esta garantizada solo con los ficheros publicos.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada; deben consultarse en la model card de Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: inherente a los modelos de 7 B; las tasas de acierto en `json` (41,5 %) y `fuzz` (52,0 %) sugieren que la salida debe validarse en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el artefacto evaluado ni sobre su disponibilidad.
- Idiomas soportados: no disponibles en la informacion proporcionada para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/qwen2.5-7b-instruct
- Resumen JSON de la evaluacion: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0/blob/main/evaluation_summary.json
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparacion de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Repositorio F16: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16
- Repositorio Q4_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M
- Sitio del autor: https://pbhappliedsystems.com
