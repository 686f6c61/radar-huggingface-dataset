# pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q5-K-M

## Resumen

Este repositorio contiene una cuantización GGUF Q5_K_M del modelo Mistral-Nemo-Instruct-2407, publicada por PBH Applied Systems, LLC como parte de su programa de evaluación de cuantizaciones (quant_eval v7.22.45). El modelo base es Mistral-Nemo-Instruct-2407, desarrollado por Mistral AI y NVIDIA, un transformer decoder-only de 12.247.782.400 parámetros (aproximadamente 12,2 mil millones). La relevancia de este artefacto concreto no reside en el modelo en sí, sino en que documenta una comparación pareada entre la versión F16 y la Q5_K_M sobre ocho familias de tareas agénticas, con intervalos de confianza y corrección de Holm.

El propósito declarado del autor es medir si la cuantización Q5_K_M preserva el comportamiento del modelo original en tareas de JSON estructurado, seguimiento multi-turno con estado, tool calling y MCQ, entre otras. Los resultados reportados indican preservación dentro del margen en todas las familias evaluadas, sin diferencias estadísticamente significativas tras la corrección de múltiples comparaciones.

Es importante señalar que el repositorio no contiene los pesos del modelo: es una publicación de resultados de evaluación. El SHA-256 del artefacto evaluado no estaba presente en el repositorio en el momento de la verificación de release, por lo que los resultados no deben atribuirse a los ficheros descargables existentes. El tamaño del repositorio es de 8,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (este repositorio); el autor publica tambien F16, Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizacion Q5_K_M); tamano del artefacto evaluado: 8.727.634.656 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-Nemo-Instruct-2407, un transformer decoder-only de aproximadamente 12,2 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas del modelo base más allá de su naturaleza transformer.

Lo que sí documenta esta ficha es el proceso de cuantización y su evaluación. La cuantización Q5_K_M produce un artefacto de 8.727.634.656 bytes frente a los 24.504.279.776 bytes de la versión F16, es decir, una reducción de aproximadamente el 64% en tamaño. La evaluación se realizó bajo el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation`, con fixtures v7.22.25 (SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). Ocho familias canónicas de 200 casos cada una, más un replay exógeno de fuzz de 200 casos como diagnóstico secundario. La línea base F16 se generó una sola vez (`Mistral_Nemo_Instruct_2407_20261112_005147`) y se reutilizó en las tres precisiones, por lo que no constituye tres replicaciones independientes.

## Capacidades

- Generación de texto conversacional, según los tags del repositorio (`conversational`).
- Producción de JSON estructurado, incluido JSON multi-paso (familias `json` y `json_multistep`).
- Seguimiento de conversación con estado entre turnos (familia `stateful_followup`).
- Tool calling y function calling (familias `toolcall` y `toolcall_only`), con rendimiento cercano al techo en `toolcall_only` (99,5% en Q5_K_M).
- Respuesta a preguntas de opción múltiple (familia `mcq`, 91,0% en Q5_K_M).
- Generación breve con formato JSON mixto (familia `mixed_brief_json`, 100% en ambas precisiones).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Integración en pipelines de agentes con tool calling: la familia `toolcall_only` alcanza el 99,5% en Q5_K_M y el 99,0% en F16, lo que respalda su uso en orquestación de herramientas donde la precisión del esquema de llamada es crítica y el tamaño reducido del GGUF permite despliegue en hardware modesto.
- Generación de JSON para APIs y sistemas de integración: la familia `json` se mantiene idéntica entre F16 y Q5_K_M (41,5% en ambas), y `json_multistep` también (60,0%), lo que hace viable usar la versión cuantizada en tareas de extracción y serialización estructurada sin degradación medible en el rango evaluado.
- Asistentes conversacionales multi-turno: la familia `stateful_followup` muestra una ligera mejora no significativa en Q5_K_M (64,5% frente a 62,5%), lo que permite desplegar el modelo en chat con memoria de sesión usando la cuantización de 8,7 GB en lugar de los 24,5 GB del F16.
- Evaluación comparativa de cuantizaciones en producción: el repositorio sirve como referencia metodológica para equipos que necesitan decidir entre precisiones; el autor publica F16, Q4_K_M, Q5_K_M y Q8_0 con SHA-256 y métricas por familia, lo que facilita reproducir el análisis con los mismos fixtures.
- Despliegue en entornos con restricciones de VRAM: con 8,7 GB de pesos, el modelo cabe en GPUs de consumo de 12-16 GB (por ejemplo, RTX 4070 Ti Super o RTX 4080) usando llama.cpp u Ollama, frente a la imposibilidad práctica de cargar el F16 en esas mismas tarjetas.
- Clasificación y respuesta a preguntas de opción múltiple: la familia `mcq` se mantiene en 91,0% en Q5_K_M frente a 90,5% en F16, adecuado para tareas de evaluación automática o filtrado de candidatos donde se requiere un modelo de 12B con licencia permisiva.
- Pruebas de robustez ante entradas adversas: el replay exógeno de fuzz reporta 38,5% en Q5_K_M frente a 37,0% en F16, útil como diagnóstico secundario de regresión, aunque el autor lo califica explícitamente como evidencia no primaria.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación conductual propia del autor (quant_eval v7.22.45), no benchmarks académicos estándar como MMLU o HumanEval. Se presentan como comparación pareada F16 frente a Q5_K_M sobre 200 casos por familia.

| Familia | F16 (baseline) | Q5_K_M | Delta (puntos), IC 95% | p bruto | p Holm | Veredicto |
|---|---:|---:|---|---:|---:|---|
| json | 41,5% | 41,5% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| json_multistep | 60,0% | 60,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| stateful_followup | 62,5% | 64,5% | +2,0 [-2,4, +6,3] | 0,21875 | 1 | preserved_within_margin |
| mixed_brief_json | 100,0% | 100,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_at_tested_difficulty_ceiling_limited |
| mcq | 90,5% | 91,0% | +0,5 [-3,1, +4,1] | 1 | 1 | preserved_within_margin |
| toolcall | 93,0% | 92,0% | -1,0 [-4,2, +2,2] | 0,5 | 1 | preserved_within_margin |
| toolcall_only | 99,0% | 99,5% | +0,5 [-2,4, +3,4] | 1 | 1 | preserved_at_tested_difficulty_ceiling_limited |
| fuzz | 52,0% | 53,0% | +1,0 [-3,5, +5,4] | 0,6875 | 1 | preserved_within_margin |

Replay exógeno secundario: F16 37,0% frente a Q5_K_M 38,5%, con adjudicación `secondary_diagnostic_only`; no forma parte de la familia primaria de Holm y no se agrupa con el fuzz adaptativo.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB solo para pesos en Q5_K_M; con overhead de contexto y caché KV, se recomienda reservar entre 10 y 12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue de alta concurrencia; RTX 4090 (24 GB) para servir con contexto amplio y batch pequeño.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 4070 Ti Super, RTX 4080, RTX 4090). En 8 GB no cabe con contexto razonable.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.
- Referencia comparativa de tamaño: F16 24,5 GB, Q8_0 13,0 GB, Q5_K_M 8,7 GB, Q4_K_M 7,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407 Q5_K_M (este) | 12,2B | no disponible | Apache-2.0 | GGUF 8,7 GB | Evaluado con quant_eval v7.22.45 |
| Mistral-Nemo-Instruct-2407 F16 (mismo autor) | 12,2B | no disponible | Apache-2.0 | F16 24,5 GB | Baseline de la comparación pareada |
| Mistral-Nemo-Instruct-2407 Q4_K_M (mismo autor) | 12,2B | no disponible | Apache-2.0 | GGUF 7,5 GB | Menor tamaño, misma metodología |
| Mistral-Nemo-Instruct-2407 Q8_0 (mismo autor) | 12,2B | no disponible | Apache-2.0 | GGUF 13,0 GB | Mayor fidelidad, mayor tamaño |

La información proporcionada no incluye comparaciones con modelos de otros autores (por ejemplo, Llama 3.1 8B, Qwen2.5 14B o Gemma 2 9B), por lo que no se dispone de datos para una comparativa cruzada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: es una publicación de resultados de evaluación. El SHA-256 evaluado no estaba presente en el repositorio en la verificación de release.
- Los resultados no deben atribuirse a los ficheros descargables existentes, que tienen identidades distintas.
- La línea base F16 se generó una sola vez y se reutilizó en las tres precisiones; no son tres replicaciones independientes.
- Los resultados con estado `ceiling` (`mixed_brief_json`, `toolcall_only`) solo acreditan dominio dentro del rango de fixtures probado, no más allá.
- El replay de fuzz es evidencia de regresión únicamente y no forma parte de la familia primaria de Holm.
- La comparación directa entre modelos exige contrato, hash de fixtures y split idénticos; la etiqueta de versión por sí sola no basta. Los contratos de Qwen y del modelo base difieren.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral-Nemo-Instruct-2407 por si hubiera términos adicionales.
- Los informes de pago y la evidencia fuente no se adjuntan gratuitamente al repositorio; el JSON de resumen es un derivado con campos seleccionados, no un bundle sellado completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q5-K-M
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/mistral-nemo-instruct-2407
- Resumen JSON: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q5-K-M/blob/main/evaluation_summary.json
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Repositorio F16: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16
- Repositorio Q4_K_M: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M
- Repositorio Q8_0: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q8-0
- Sitio del autor: https://pbhappliedsystems.com
