# pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16

## Resumen

Este repositorio contiene una conversión a formato GGUF del modelo Qwen2.5-7B-Instruct, publicada por PBH Applied Systems, LLC como parte de su infraestructura de evaluación de cuantizaciones. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), entrenado para instrucciones y conversación multilingüe. La relevancia de esta publicación concreta no reside en el modelo en sí, sino en que documenta una evaluación conductual del artefacto BF16 mediante el framework propietario quant_eval v7.22.45 del editor.

El repositorio conserva el nombre "F16" por continuidad histórica, aunque la evaluación registrada identifica el `file_type` GGUF como BF16 (16 bits). El peso evaluado ocupa 15.237.853.600 bytes y su SHA-256 está documentado en la model card. Es importante señalar que el autor advierte explícitamente de que el archivo con ese hash no estaba presente en el repositorio en el momento de la verificación de publicación, por lo que los resultados no deben atribuirse a los archivos descargables actuales.

El modelo base Qwen2.5-7B-Instruct es un modelo de propósito general con soporte de conversación, tool calling, generación de JSON estructurado y contexto largo (hasta 131.072 tokens en la familia Qwen2.5, aunque este dato no se confirma en la información proporcionada para este artefacto). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16/BF16 (este repo); el autor publica ademas Q4_K_M, Q5_K_M y Q8_0 en repos separados |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 registrado; nombre de repo F16) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card original de Qwen, que no se incluye en el material disponible. La model card de este repositorio se centra exclusivamente en la evaluación conductual del artefacto cuantizado, no en el proceso de entrenamiento.

La contribución técnica destacable de este repositorio es el framework de evaluación quant_eval v7.22.45, que aplica un contrato canónico de evaluación agéntica con fixtures versionados (hash `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). El diseño incluye ocho familias canónicas de 200 casos cada una (json, json_multistep, stateful_followup, mixed_brief_json, mcq, toolcall, toolcall_only, fuzz), intervalos de confianza de Wilson al 95%, tests exactos de McNemar y corrección de Holm para comparaciones múltiples. Se trata de una metodología de evaluación, no de una innovación arquitectónica del modelo.

## Capacidades

- Generación de texto conversacional multi-turno (modelo instruct).
- Generación de JSON estructurado, incluida la variante multistep (evaluada en las familias json y json_multistep).
- Tool calling / function calling, con familias de evaluación específicas (toolcall, toolcall_only).
- Razonamiento de estado entre turnos (stateful_followup), evaluado con seguimiento de contexto conversacional.
- Respuestas de opción múltiple (familia mcq), indicativo de conocimiento factual y razonamiento.
- Capacidades multilingües: el modelo base Qwen2.5 las soporta, pero no se confirman en la información de este artefacto.
- Capacidad de agente multi-paso: el contrato de evaluación es agéntico y con estado, lo que implica soporte para cadenas de acciones.

## Casos de uso

- Generación de JSON para APIs: el modelo alcanza un 99,5% de acierto en la familia `mixed_brief_json` dentro del rango de fixtures probado, lo que lo hace adecuado para producir payloads estructurados en integraciones backend donde el esquema es estable y acotado.
- Agentes con tool calling: con un 70,0% de pass rate en `toolcall` y un 80,5% en `toolcall_only`, es viable para asistentes que invocan funciones externas en flujos controlados, siempre con validación posterior de argumentos.
- Conversaciones con estado: el 75,5% en `stateful_followup` respalda su uso en chatbots que deben recordar y aplicar información de turnos anteriores, como soporte al cliente o asistentes de tramitación.
- Clasificación y question answering: el 83,0% en `mcq` permite usarlo en tareas de selección entre opciones, moderación asistida o triaje de tickets.
- Extracción de datos estructurados en pipelines ETL: la combinación de contexto conversacional y salida JSON lo hace utilizable para transformar texto libre en registros normalizados, con tests de regresión sobre el esquema.
- Prototipado y evaluación de cuantizaciones: al publicarse en cuatro precisiones (F16/BF16, Q4_K_M, Q5_K_M, Q8_0) con hashes documentados, sirve para comparar el impacto de la cuantización en tareas agénticas antes de fijar una precisión en producción.
- Despliegue en local con llama.cpp u Ollama: el formato GGUF y el tamaño de 7,6B permiten ejecución en hardware de consumo, útil para desarrollo offline y pruebas de integración.

## Benchmarks y rendimiento

Resultados de la evaluación quant_eval v7.22.45 sobre el artefacto BF16 (baseline de pesos completos, 200 casos por familia):

| Familia | Pass rate | IC 95% (Wilson) | n |
|---|---:|---|---:|
| json | 42,5% | [35,9%, 49,4%] | 200 |
| json_multistep | 48,0% | [41,2%, 54,9%] | 200 |
| stateful_followup | 75,5% | [69,1%, 80,9%] | 200 |
| mixed_brief_json | 99,5% | [97,2%, 99,9%] | 200 |
| mcq | 83,0% | [77,2%, 87,6%] | 200 |
| toolcall | 70,0% | [63,3%, 75,9%] | 200 |
| toolcall_only | 80,5% | [74,5%, 85,4%] | 200 |
| fuzz | 52,0% | [45,1%, 58,8%] | 200 |

Replay exógeno secundario: 38,0% en baseline y 38,0% en cuantizado, marcado como diagnóstico secundario y no incluido en la familia primaria de Holm. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más overhead de contexto y KV cache; en la práctica, 18-20 GB para ventanas moderadas.
- GPU recomendadas para BF16: A100 40GB, H100, L40S, RTX A6000 (48GB). En consumer, RTX 4090 (24GB) puede alojar los pesos pero con margen limitado para contexto largo.
- Cuantizaciones alternativas del mismo autor: Q8_0 (8,1 GB), Q5_K_M (5,4 GB) y Q4_K_M (4,7 GB), estas últimas aptas para GPUs de 8-12 GB (RTX 3060/4060 Ti, RTX 3080).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (este artefacto) | 7,6B | No disponible | Apache-2.0 | GGUF BF16 | Evaluación agéntica documentada con hashes |
| Qwen2.5-7B-Instruct (original, Alibaba) | 7,6B | 131.072 tokens (familia Qwen2.5) | Apache-2.0 | safetensors | Pesos de referencia sin cuantizar |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Licencia con restricciones de uso |
| Mistral 7B Instruct v0.3 | 7,2B | 32.000 tokens | Apache-2.0 | safetensors, GGUF | Contexto menor, sin tool calling nativo tan extendido |

La comparación de rendimiento entre estos modelos no puede establecerse con los datos disponibles: los pass rates de quant_eval no son directamente comparables con MMLU o HumanEval de terceros, y el autor advierte que contratos entre modelos Qwen y base difieren, impidiendo el pooling directo.

## Limitaciones y advertencias

- El hash SHA-256 evaluado no estaba presente en el repositorio en la verificación de publicación; los archivos descargables actuales tienen identidades distintas y los resultados no deben atribuírseles.
- El repositorio se llama F16 pero la evaluación registra BF16; el autor no reinseccionó los bytes de los pesos para confirmarlo.
- El pass rate en `json` (42,5%) y `json_multistep` (48,0%) es bajo: no es fiable para generación de JSON complejo o multietapa sin validación y reintentos.
- El 99,5% en `mixed_brief_json` es un techo aceptado solo dentro del rango de fixtures probado; no implica capacidad general más allá de ese rango.
- El replay exógeno (38%) es solo diagnóstico secundario y no debe interpretarse como evidencia primaria.
- El baseline se generó una vez y se reutilizó en las tres precisiones; no son tres réplicas independientes.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; el modelo base Qwen2.5 hereda los sesgos de su dataset, no documentados aquí.
- Idiomas soportados no confirmados para este artefacto.
- La licencia Apache-2.0 permite uso comercial, pero el framework quant_eval y los informes de pago del editor tienen condiciones propias ajenas a la licencia del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/qwen2.5-7b-instruct
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16/blob/main/evaluation_summary.json
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del editor: https://pbhappliedsystems.com
- Repositorios de otras precisiones: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M, https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M, https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0
