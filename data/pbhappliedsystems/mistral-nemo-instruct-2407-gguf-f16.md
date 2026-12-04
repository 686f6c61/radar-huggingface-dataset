# pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16

## Resumen

Esta ficha documenta la cuantización GGUF en precisión F16 del modelo Mistral-Nemo-Instruct-2407, publicada por PBH Applied Systems, LLC como parte de su infraestructura de evaluación de modelos cuantizados. No se trata de un modelo nuevo, sino de una conversión a formato GGUF del modelo instructivo de referencia de Mistral AI, distribuida junto con un informe de evaluación conductual (quant_eval v7.22.45) centrado en el cumplimiento de contratos agénticos: generación de JSON, tool calling, seguimiento multi-turno con estado y robustez frente a entradas ruidosas.

El modelo subyacente, Mistral-Nemo-Instruct-2407, es un transformer denso de 12.247 millones de parámetros (aproximadamente 12,2 mil millones), desarrollado conjuntamente por Mistral AI y NVIDIA, con una ventana de contexto de 128.000 tokens. Está afinado para instrucciones y conversación, y se distribuye bajo licencia Apache-2.0, lo que lo hace atractivo para despliegues comerciales sin restricciones adicionales.

La relevancia de esta ficha concreta radica en que el repositorio no contiene pesos del modelo (el autor indica explícitamente que no se subieron pesos como parte de esta publicación de resultados), sino que documenta la evaluación de un artefacto GGUF F16 con un SHA-256 concreto y un conjunto de pruebas reproducible. Es útil para quien necesite referencias de rendimiento conductual por familia de tareas sobre este modelo base, pero no debe confundirse con un repositorio de descarga de pesos listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Mistral-Nemo-Instruct-2407 |
| Parametros totales | 12.247.782.400 (12,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para esta conversion (el modelo base Mistral-Nemo-Instruct-2407 soporta 128.000 tokens) |
| Tipos de cuantizacion | F16 (esta ficha); el autor publica tambien Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16); tamano evaluado 24.504.279.776 bytes (24,5 GB); tamano del repo 49,0 GB |
| SHA-256 evaluado | 980546ae1c41916894b394c6d66fa7052ae8588bcefb8a89045b0062e492f1c0 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 12,2 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card original de Mistral AI y no se reproducen en esta ficha. La conversión a GGUF F16 preserva la precisión de los pesos originales en coma flotante de 16 bits, sin pérdida de cuantización adicional más allá del redondeo a F16.

La innovación destacable de este repositorio no está en la arquitectura, sino en la metodología de evaluación: un contrato canónico de agente (`canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation:evaluation`) con fixtures versionados (v7.22.25, SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). Ocho familias canónicas de 200 casos cada una más un replay exógeno de fuzz de 200 casos como diagnóstico secundario. El baseline de pesos completos se generó una sola vez y se reutilizó para las tres precisiones, lo que el autor advierte explícitamente: no son tres réplicas independientes.

## Capacidades

- Generación de texto conversacional multi-turno con seguimiento de estado entre turnos (familia `stateful_followup`, 62,5% de acierto en la evaluación).
- Producción de JSON estructurado, tanto en un solo paso (`json`, 41,5%) como en varios pasos (`json_multistep`, 60,0%).
- Tool calling y function calling: `toolcall` con 93,0% y `toolcall_only` con 99,0% de acierto en el rango de fixtures probado.
- Respuestas de opción múltiple (`mcq`, 90,5%).
- Cumplimiento de restricciones de brevedad combinadas con salida JSON (`mixed_brief_json`, 100,0%, con techo aceptado solo dentro del rango de fixtures probado).
- Robustez frente a entradas ruidosas o adversariales (`fuzz`, 52,0%; replay exógeno secundario 37,0%).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada para este artefacto.

## Casos de uso

- Evaluación de regresión de cuantizaciones: usar el SHA-256 y el contrato de fixtures para verificar que una conversión GGUF concreta mantiene el comportamiento esperado en tool calling y JSON antes de desplegarla en producción.
- Integración en pipelines agénticos con llamadas a herramientas: el 99,0% en `toolcall_only` dentro del rango probado sugiere que el modelo es adecuado para orquestadores que emiten llamadas a funciones de forma estructurada.
- Generación de respuestas JSON para APIs internas: útil en endpoints que requieren salida parseable, aunque el 41,5% en `json` puro aconseja validación posterior y reintentos.
- Asistentes conversacionales con memoria de sesión: la familia `stateful_followup` (62,5%) indica que el modelo mantiene contexto entre turnos, adecuado para chatbots de soporte con estado.
- Clasificación y cuestionarios automatizados: el 90,5% en `mcq` lo hace viable para tareas de etiquetado controlado o generación de exámenes con opciones.
- Pruebas de robustez y fuzzing de agentes: el replay exógeno (37,0%) sirve como diagnóstico secundario para medir degradación ante entradas adversarias antes de exponer un agente a usuarios reales.
- Referencia de línea base para comparar precisiones: al publicarse F16, Q4_K_M, Q5_K_M y Q8_0 con el mismo contrato, permite decidir qué cuantización usar según el compromiso entre tamaño (24,5 GB en F16 frente a 7,5 GB en Q4_K_M) y preservación conductual.

## Benchmarks y rendimiento

Resultados de la evaluación quant_eval v7.22.45 sobre el baseline de pesos completos (F16), por familia, con n=200 por familia:

| Familia | Tasa de acierto | IC 95% Wilson | n |
|---|---:|---|---:|
| json | 41,5% | [34,9%, 48,4%] | 200 |
| json_multistep | 60,0% | [53,1%, 66,5%] | 200 |
| stateful_followup | 62,5% | [55,6%, 68,9%] | 200 |
| mixed_brief_json | 100,0% | [98,1%, 100,0%] | 200 |
| mcq | 90,5% | [85,6%, 93,8%] | 200 |
| toolcall | 93,0% | [88,6%, 95,8%] | 200 |
| toolcall_only | 99,0% | [96,4%, 99,7%] | 200 |
| fuzz | 52,0% | [45,1%, 58,8%] | 200 |

Replay exógeno secundario: baseline 37,0%; cuantizado 36,5%; adjudicación `secondary_diagnostic_only`. No forma parte de la familia Holm primaria y no se agrupa con el fuzz adaptativo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son específicas del contrato y los fixtures del evaluador y no son directamente comparables con benchmarks públicos de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 24,5 GB solo para pesos, más overhead de contexto KV; en la práctica, 28-32 GB para ventanas moderadas.
- GPU recomendadas para F16: A100 40/80 GB, H100, L40S 48 GB, RTX A6000 48 GB. En consumer, RTX 4090 24 GB queda al límite y probablemente exige offload parcial o cuantización.
- Consumer GPU: F16 no cabe cómodamente en 24 GB; para RTX 4090, 4080 o 3090 se recomienda Q4_K_M (7,5 GB) o Q5_K_M (8,7 GB), que sí caben con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), TGI y servidores compatibles con endpoints (el repo incluye la etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Mistral-Nemo-Instruct-2407 (F16, esta ficha) | 12,2 B | 128.000 (modelo base) | Apache-2.0 | GGUF F16 | Evaluación conductual por familias; sin pesos en el repo |
| Mistral-Nemo-Instruct-2407 Q4_K_M (mismo autor) | 12,2 B | 128.000 (modelo base) | Apache-2.0 | GGUF Q4_K_M | 7,5 GB; misma metodología de evaluación |
| Mistral-Nemo-Instruct-2407 Q8_0 (mismo autor) | 12,2 B | 128.000 (modelo base) | Apache-2.0 | GGUF Q8_0 | 13,0 GB; compromiso entre F16 y Q4_K_M |
| Mistral 7B Instruct | 7,2 B | 32.000 | Apache-2.0 | safetensors, GGUF | Menor tamaño y contexto; sin evaluación conductual comparable en esta información |

No se dispone de datos de benchmarks estándar para comparar rendimiento bruto con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: el autor indica que no se subieron pesos como parte de esta publicación de resultados. El SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de release.
- Los resultados deben atribuirse únicamente al artefacto con SHA-256 `980546ae1c41916894b394c6d66fa7052ae8588bcefb8a89045b0062e492f1c0`; cualquier otro fichero con el mismo nombre tiene identidad distinta.
- El baseline se generó una sola vez y se reutilizó para las tres precisiones; no son réplicas independientes.
- Los techos aceptados (`mixed_brief_json`, `toolcall_only`) solo establecen dominio dentro del rango de fixtures probado, no capacidad general.
- El fuzz es evidencia de regresión únicamente; el replay exógeno es diagnóstico secundario y no se agrupa con el fuzz adaptativo.
- Riesgo de alucinación y sesgos: no evaluados en esta información; el modelo base puede presentar sesgos propios de su entrenamiento.
- Idiomas soportados: no disponibles; no se debe asumir cobertura multilingüe sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base original de Mistral AI.
- La evaluación no sustituye a benchmarks públicos; el 41,5% en `json` puro sugiere que la salida estructurada requiere validación y reintentos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16/blob/main/evaluation_summary.json
- Resultados del modelo: https://pbhappliedsystems.com/models/mistral-nemo-instruct-2407
- Demo de agente: https://pbhappliedsystems.com/assistant
- Arena de comparación: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Cuantización Q4_K_M: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M
- Cuantización Q5_K_M: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q5-K-M
- Cuantización Q8_0: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q8-0
- Sitio del autor: https://pbhappliedsystems.com
