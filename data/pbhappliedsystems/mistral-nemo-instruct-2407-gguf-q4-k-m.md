# pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M

## Resumen

Este repositorio contiene una cuantización Q4_K_M en formato GGUF del modelo Mistral-Nemo-Instruct-2407, publicada por PBH Applied Systems, LLC como parte de su programa de evaluación de cuantizaciones (quant_eval v7.22.45). El modelo base es Mistral-Nemo-Instruct-2407, desarrollado por Mistral AI y NVIDIA, un transformer denso de 12.247.782.400 parámetros con licencia Apache-2.0. El artefacto evaluado pesa 7.477.207.776 bytes y tiene SHA-256 `ceab9dbf3a68927e4f7eeee0b573b1062d74f9d1aba437602b794d8e741a357f`.

La relevancia de este repositorio no reside en el modelo en sí, sino en la metodología de evaluación: PBH Applied Systems documenta una comparación pareada entre la línea base F16 y esta cuantización Q4_K_M sobre ocho familias de pruebas canónicas de 200 casos cada una, con intervalos de confianza al 95 % y corrección de Holm para comparaciones múltiples. Los resultados identifican una degradación estadísticamente significativa en la familia `stateful_followup` (-11,0 puntos) y una degradación con magnitud incierta en `toolcall` (-4,5 puntos), mientras que `json`, `json_multistep` y `toolcall_only` se preservan dentro del margen registrado.

Es importante señalar que, según la propia model card, el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de publicación, y no se subieron pesos del modelo como parte de esta entrega de resultados. Por tanto, los archivos descargables, si existen, tienen identidades distintas a las del artefacto evaluado y los resultados no deben atribuírseles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); existe tambien una variante F16 en repositorio separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizacion Q4_K_M); 7.477.207.776 bytes evaluados |
| SHA-256 del artefacto evaluado | `ceab9dbf3a68927e4f7eeee0b573b1062d74f9d1aba437602b794d8e741a357f` |
| Tamano del repositorio | 15.0 GB |
| Descargas | 281 |
| Fecha de creacion | 2026-04-11 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Mistral-Nemo-Instruct-2407. Lo que sí se documenta es el proceso de cuantización: la conversión a Q4_K_M en formato GGUF, con un peso evaluado de 7.477.207.776 bytes frente a los 24.504.279.776 bytes de la variante F16, lo que supone una reducción aproximada del 69,5 % en el tamano del artefacto.

La evaluación se realizó con el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation:evaluation` y los fixtures v7.22.25 (SHA-256 `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). La línea base F16 se generó una sola vez (origen `Mistral_Nemo_Instruct_2407_20261112_005147`, snapshot SHA-256 `d19da896faf5c7cc1271a883dfc4f02ae1ab8c40d4045e6a63305edc2e38ea03`) y se reutilizó en las tres precisiones evaluadas, por lo que no constituye tres réplicas independientes de la línea base. La comparación directa entre modelos exige identidad de contrato, hash de fixtures y split; la etiqueta de versión por sí sola no es suficiente, y los contratos de Qwen y de los modelos base difieren.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y deriva de un modelo instruct.
- Salida estructurada en JSON: evaluada en las familias `json` y `json_multistep`, con preservación dentro del margen frente a F16.
- Razonamiento multi-paso sobre JSON: familia `json_multistep` con preservación registrada.
- Seguimiento de estado en conversaciones multi-turno: familia `stateful_followup`, donde se observa degradación significativa tras la cuantización.
- Tool calling / function calling: familias `toolcall` y `toolcall_only`; la primera muestra degradación con magnitud incierta, la segunda se preserva en el rango de dificultad probado.
- Respuestas de opción múltiple: familia `mcq`, con resultado inconcluso.
- Robustez ante entradas fuzz: familia `fuzz` (diagnóstico secundario) y replay exógeno de 200 casos.
- Capacidades multilingües, de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de asistentes conversacionales en hardware modesto: la cuantización Q4_K_M reduce el artefacto a ~7,5 GB, lo que permite servir el modelo en GPUs de consumo y en entornos con VRAM limitada, manteniendo el comportamiento conversacional del modelo base.
- Generación de JSON estructurado en pipelines de datos: los resultados de la familia `json` (+0,5 puntos, IC 95 % [-3,7, +4,7]) y `json_multistep` (0,0 puntos) indican que la cuantización preserva la capacidad de producir salidas JSON válidas dentro del rango de fixtures probado, lo que la hace adecuada para extracción de campos y transformación de documentos.
- Integración con herramientas y APIs mediante function calling: aunque la familia `toolcall` muestra una degradación de -4,5 puntos con magnitud incierta, `toolcall_only` se preserva (98,0 % frente a 99,0 % de la línea base), por lo que el modelo es utilizable en escenarios de llamada a herramienta única y bien especificada.
- Prototipado y evaluación comparativa de cuantizaciones: el repositorio incluye un resumen JSON de evaluación y una arena de comparación de modelos, lo que permite a equipos de investigación reproducir la metodología y contrastar precisiones antes de fijar una elección de despliegue.
- Aplicaciones de agentes con contexto multi-turno que toleren cierta pérdida de fidelidad: dado que `stateful_followup` degrada de forma significativa (-11,0 puntos), el modelo es más adecuado para flujos donde el estado se gestiona externamente (por ejemplo, mediante un orquestador que reinyecta el contexto) que para agentes que dependen de mantener estado interno preciso.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base facilita su uso comercial y su redistribución en productos derivados, sin las restricciones adicionales de otras licencias de modelos abiertos.
- Evaluación de regresiones en pipelines de CI: el formato GGUF y el hash SHA-256 documentado permiten fijar el artefacto exacto y detectar cambios de comportamiento entre versiones del cuantizador.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación conductual de PBH Applied Systems (quant_eval v7.22.45) sobre ocho familias de 200 casos cada una, comparando la línea base F16 con la cuantización Q4_K_M. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Familia | F16 (linea base) | Q4_K_M | Delta (puntos), IC 95 % | Holm p | Veredicto |
|---|---:|---:|---|---:|---|
| json | 41,5 % | 42,0 % | +0,5 [-3,7, +4,7] | 1 | preservado dentro del margen |
| json_multistep | 60,0 % | 60,0 % | 0,0 [-2,5, +2,5] | 1 | preservado dentro del margen |
| stateful_followup | 62,5 % | 51,5 % | -11,0 [-17,5, -4,0] | 2,38e-05 | degradacion estadisticamente significativa |
| mixed_brief_json | 100,0 % | 97,5 % | -2,5 [-6,4, +1,5] | 0,375 | inconcluso |
| mcq | 90,5 % | 87,0 % | -3,5 [-9,2, +2,4] | 0,461 | inconcluso |
| toolcall | 93,0 % | 88,5 % | -4,5 [-9,0, +0,3] | 0,0273 | degradacion significativa, magnitud incierta |
| toolcall_only | 99,0 % | 98,0 % | -1,0 [-4,2, +2,2] | 1 | preservado (techo del rango probado) |
| fuzz | 52,0 % | 50,5 % | -1,5 [-6,6, +3,7] | 1 | inconcluso |

Replay exógeno secundario: línea base 37,0 %, cuantizado 36,5 %, veredicto `secondary_diagnostic_only`; no forma parte de la familia primaria de Holm ni se agrupa con el fuzz adaptativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M pesa 7.477.207.776 bytes (~6,96 GiB), por lo que se necesita al menos esa cantidad de VRAM más el espacio para el contexto KV; una estimación práctica sitúa el mínimo en torno a 9-10 GB para contextos moderados.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamano, el modelo encaja en GPUs de consumo de gama alta y en GPUs de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para el artefacto Q4_K_M, sujeto al tamano de contexto configurado.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y otros runners GGUF; el repositorio está etiquetado como `endpoints_compatible`. vLLM y TGI no se mencionan en la información disponible para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407 Q4_K_M (este repo) | 12,25 B | no disponible | Q4_K_M GGUF | Apache-2.0 | Repositorio Hugging Face (281 descargas) |
| Mistral-Nemo-Instruct-2407 F16 (mismo autor) | 12,25 B | no disponible | F16 GGUF (24,5 GB) | Apache-2.0 | Repositorio Hugging Face separado |
| Mistral-Nemo-Instruct-2407 original (Mistral AI) | 12,25 B | no disponible | safetensors | Apache-2.0 | Hugging Face oficial |

No se dispone de datos de benchmarks estándar para comparar el rendimiento frente a modelos de otras familias con parámetros similares; la comparación disponible se limita a las precisiones del mismo modelo base.

## Limitaciones y advertencias

- El SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de publicación; los archivos descargables, si existen, tienen identidades distintas y los resultados no deben atribuírseles.
- No se subieron pesos del modelo como parte de esta entrega de resultados; el repositorio documenta una evaluación, no necesariamente un artefacto listo para inferencia.
- Degradación estadísticamente significativa en `stateful_followup` (-11,0 puntos): la cuantización Q4_K_M pierde fidelidad en el seguimiento de estado multi-turno.
- Degradación significativa en `toolcall` (-4,5 puntos) con magnitud incierta; conviene validar el comportamiento de function calling en el dominio concreto antes de producción.
- Resultados inconclusos en `mixed_brief_json`, `mcq` y `fuzz`: la ausencia de significación no implica preservación.
- Los resultados con techo aceptado (`mixed_brief_json`, `toolcall_only`) solo establecen dominio dentro del rango de fixtures probado, no más allá.
- La línea base F16 se generó una sola vez y se reutilizó en las tres precisiones; no constituye tres réplicas independientes.
- Los contratos de evaluación de Qwen y de los modelos base difieren, por lo que no es posible agrupar resultados entre modelos sin identidad de contrato, hash de fixtures y split.
- El fuzz es evidencia solo de regresión y el replay exógeno es un diagnóstico secundario, no parte de la familia primaria de Holm.
- Sesgos conocidos y riesgo de alucinación del modelo base: no documentados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no se identifican restricciones adicionales en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Variante F16 del mismo autor: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M/blob/main/evaluation_summary.json
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/mistral-nemo-instruct-2407
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
