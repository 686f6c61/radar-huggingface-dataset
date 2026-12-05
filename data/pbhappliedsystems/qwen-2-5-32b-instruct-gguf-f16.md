# pbhappliedsystems/qwen-2.5-32B-instruct-gguf-F16

## Resumen

Este repositorio contiene una conversión a GGUF en precisión BF16 (a pesar del nombre "F16" del repositorio) del modelo Qwen2.5-32B-Instruct, publicada por PBH Applied Systems, LLC, una consultora de IA aplicada. No se trata de un modelo nuevo, sino de un artefacto derivado del modelo oficial de Alibaba Qwen, empaquetado en formato GGUF para su uso con motores de inferencia compatibles con llama.cpp y similares. El modelo base es un transformer denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones).

La relevancia de esta ficha radica en que el autor acompaña la conversión con una evaluación conductual propia (denominada quant_eval v7.22.45) centrada en tareas agénticas, JSON estructurado, tool calling y seguimiento multi-turno, con tasas de acierto por familia y verificación de hash SHA-256 del artefacto. Es decir, aporta evidencia de comportamiento sobre un artefacto concreto, no sobre el modelo en abstracto.

El modelo base Qwen2.5-32B-Instruct es conocido por su soporte de contexto largo, capacidades multilingües y buen rendimiento en generación de código y matemáticas, con licencia Apache-2.0. Esta conversión conserva dicha licencia y está pensada para despliegues de inferencia en formato GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-32B-Instruct); empaquetado GGUF |
| Parámetros totales | 32.763.876.352 (32,8 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5 soporta contexto largo, pero el valor exacto no se detalla aquí) |
| Tipos de cuantización | Este repositorio: BF16 (etiquetado como F16). El autor publica además Q4_K_M, Q5_K_M y Q8_0 en repositorios separados |
| Idiomas soportados | en, zh (según etiquetas del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamaño del artefacto evaluado | 65.535.969.888 bytes (≈65,5 GB) |
| SHA-256 evaluado | 9e00ca6891a5f76fea49ca8a68f5592ef3c22ded67f135dd8428481d4537b16c |
| Tamaño total del repositorio | 131,1 GB |
| Descargas | 1236 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-32B-Instruct original: un transformer denso decoder-only de aproximadamente 32,8 mil millones de parámetros. Esta publicación no entrena ni ajusta el modelo; únicamente realiza la conversión de pesos al formato GGUF en precisión BF16 y documenta una evaluación conductual del artefacto resultante. No se aportan en esta información detalles sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base, por lo que esos datos deben consultarse en la model card oficial de Qwen.

La innovación destacable de esta publicación no es arquitectónica, sino metodológica: el autor define un contrato de evaluación reproducible (`canonical_agentic_contract_v7.22.44_...`), con fixtures versionados (hash `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`), ocho familias canónicas de 200 casos cada una y una réplica secundaria de fuzz exógeno de 200 casos. Se exige que el hash del GGUF servido coincida con el artefacto evaluado para que las puntuaciones sean aplicables. La línea base se generó una sola vez (`Qwen2.5_32B_Instruct_20261110_214035`) y se reutilizó entre las tres precisiones, lo que el propio autor advierte que no equivale a tres réplicas independientes.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de seguimiento de estado entre turnos (familia `stateful_followup` evaluada al 100 % en el rango de fixtures probado).
- Producción de salida JSON estructurada y JSON multi-paso (familias `json` y `json_multistep`).
- Tool calling / function calling, incluido el modo de solo llamada a herramienta (familias `toolcall` y `toolcall_only`).
- Respuestas de opción múltiple (familia `mcq`).
- Razonamiento agéntico de varios pasos dentro de un contrato de evaluación definido.
- Capacidades multilingües limitadas, según las etiquetas del repositorio, a inglés y chino.
- No se documentan en esta información capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) para este artefacto.

## Casos de uso

- Automatización de atención al cliente multi-turno: el modelo mantiene estado de conversación entre turnos (evaluado con un 100 % de acierto en `stateful_followup` dentro del rango de fixtures), lo que lo hace adecuado para flujos de soporte donde el contexto previo condiciona la respuesta.
- Generación de JSON para integración con APIs: las familias `json` y `json_multistep` miden la capacidad de emitir estructuras válidas y encadenar transformaciones, útil para pipelines que consumen respuestas estructuradas.
- Orquestación de agentes con tool calling: la tasa del 94,5 % en `toolcall` y del 98,5 % en `toolcall_only` respalda su uso como planificador que decide qué herramienta invocar en cada paso.
- Despliegue local o en infraestructura propia con llama.cpp u otros motores compatibles con GGUF: el formato permite servir el modelo sin depender de frameworks propietarios.
- Evaluación comparativa de precisiones: al publicar Q4_K_M, Q5_K_M, Q8_0 y BF16 con hashes verificables, permite medir el impacto de la cuantización sobre el comportamiento agéntico antes de elegir una precisión para producción.
- Sistemas de preguntas y respuestas con opción múltiple: la familia `mcq` alcanza el 100 % en el rango probado, adecuado para clasificación guiada o exámenes automatizados.
- Prototipado de asistentes en inglés y chino: los idiomas declarados cubren casos de soporte bilingüe en esos dos mercados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación conductual propia del autor (quant_eval v7.22.45) sobre la línea base de pesos completos, no a benchmarks académicos estándar como MMLU o HumanEval.

| Familia | Tasa de acierto | IC 95 % (Wilson) | n |
|---|---:|---|---:|
| json | 62,5 % | [55,6 %, 68,9 %] | 200 |
| json_multistep | 63,5 % | [56,6 %, 69,9 %] | 200 |
| stateful_followup | 100,0 % | [98,1 %, 100,0 %] | 200 |
| mixed_brief_json | 100,0 % | [98,1 %, 100,0 %] | 200 |
| mcq | 100,0 % | [98,1 %, 100,0 %] | 200 |
| toolcall | 94,5 % | [90,4 %, 96,9 %] | 200 |
| toolcall_only | 98,5 % | [95,7 %, 99,5 %] | 200 |
| fuzz | 64,0 % | [57,1 %, 70,3 %] | 200 |

Réplica secundaria de fuzz exógeno: línea base 43,0 %, cuantizado 44,0 %, calificada como `secondary_diagnostic_only` y no agrupable con el fuzz adaptativo. El autor indica que los resultados de techo solo establecen dominio dentro del rango de fixtures probado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el artefacto pesa 65.535.969.888 bytes (≈65,5 GB), por lo que se necesita al menos esa cantidad de memoria más overhead de contexto y caché KV; en la práctica, 80 GB o más por GPU o reparto entre varias.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con reparto de capas.
- GPU de consumo: BF16 no cabe en una RTX 4090 (24 GB). Para consumo conviene usar las variantes Q4_K_M (≈19,85 GB) o Q5_K_M (≈23,26 GB), que sí pueden caber en 24 GB con contexto limitado; Q8_0 (≈34,82 GB) requiere más de 24 GB.
- Opciones de despliegue: motores compatibles con GGUF como llama.cpp, Ollama y servidores basados en llama.cpp; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen2.5-32B-Instruct GGUF BF16) | 32,8 B | no disponible | Apache-2.0 | GGUF | Evaluación conductual propia con hashes verificables |
| Qwen/Qwen2.5-32B-Instruct (original) | 32,8 B | no disponible en esta información | Apache-2.0 | safetensors | Pesos de referencia sin empaquetar; requiere framework de inferencia |
| Variantes Q4_K_M / Q5_K_M / Q8_0 del mismo autor | 32,8 B | no disponible | Apache-2.0 | GGUF | Mismo contrato de evaluación; menor huella de memoria |
| Otros modelos de ~30 B de la familia Qwen2.5 | no disponible | no disponible | Apache-2.0 | varios | No se dispone de datos comparativos en esta información |

No se dispone en la información proporcionada de resultados de benchmarks estándar que permitan una comparación numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio se llama "F16" pero la evaluación registra `file_type` BF16; el autor advierte que el dtype de los tensores y los bytes de pesos no se reinspeccionaron de forma independiente en esta release. Verificar el SHA-256 tras la descarga.
- Las tasas de acierto corresponden a un artefacto concreto identificado por hash; no son una propiedad inmutable de todo modelo con el mismo nombre.
- Los resultados de techo (`stateful_followup`, `mixed_brief_json`, `mcq`, `toolcall_only`) solo establecen dominio dentro del rango de fixtures probado, no capacidad general.
- La línea base se generó una vez y se reutilizó entre precisiones; no constituye tres réplicas independientes.
- Las familias `json`, `json_multistep` y `fuzz` muestran tasas de acierto del 62-64 %, lo que indica fragilidad en salidas estructuradas complejas y en entradas ruidosas; conviene validar la salida en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta información.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución correspondiente y verificar las condiciones del modelo base.
- El autor indica que los informes de pago y la evidencia fuente no se adjuntan gratuitamente al repositorio, lo que limita la reproducibilidad completa de la evaluación.
- Existe un campo histórico contradictorio en el manifiesto sellado (`not_generated_publication_blocked`) que el autor conserva sin reescribir; la decisión actual es elegible y la verificación independiente pasó.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-F16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Variante Q4_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q4-K-M
- Variante Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q5-K-M
- Variante Q8_0: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-Q8-0
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-32B-instruct-gguf-F16/blob/main/evaluation_summary.json
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/qwen2.5-32b-instruct
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
