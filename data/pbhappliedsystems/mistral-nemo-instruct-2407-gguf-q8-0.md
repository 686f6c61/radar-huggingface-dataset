# pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q8-0

## Resumen

Esta ficha documenta una cuantización GGUF Q8_0 del modelo Mistral-Nemo-Instruct-2407, publicada por PBH Applied Systems, LLC como artefacto de evaluación. El modelo base es Mistral-Nemo-Instruct-2407, desarrollado por Mistral AI en colaboración con NVIDIA, un transformer decoder-only denso de 12.247.782.400 parámetros con una ventana de contexto de 128.000 tokens y licencia Apache-2.0. Esta versión concreta no aporta pesos nuevos ni fine-tuning: es una conversión a formato GGUF con cuantización de 8 bits por bloque (Q8_0), pensada para inferencia local mediante llama.cpp y ecosistemas compatibles.

El interés del repositorio no reside en el modelo en sí, sino en la metodología de evaluación que lo acompaña. El autor publica un estudio comparativo por familias de tareas entre el baseline en F16 y esta precisión Q8_0, con intervalos de confianza del 95%, corrección de Holm para comparaciones múltiples y adjudicación explícita de cada resultado (preservado dentro de margen, preservado con techo de dificultad, diagnóstico secundario). El artefacto evaluado tiene un SHA-256 concreto y el autor advierte explícitamente de que ese fichero no estaba disponible en el repositorio en el momento de la verificación, por lo que los resultados no deben atribuirse a otros ficheros descargables.

Es relevante ahora porque ofrece evidencia empírica sobre un aspecto habitualmente tratado de forma anecdótica: cuánto degrada una cuantización de 8 bits el comportamiento agéntico y de tool calling en un modelo de 12B. Los datos publicados indican que Q8_0 no introduce diferencias estadísticamente detectables respecto a F16 en las ocho familias canónicas evaluadas, si bien el propio autor califica parte de los resultados como limitados por techo de dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base; no verificado en esta ficha) |
| Tipos de cuantizacion | Q8_0 (este repositorio); el autor publica además F16, Q4_K_M y Q5_K_M en repositorios separados |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización Q8_0, 13.022.372.576 bytes de pesos evaluados) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantización, no a un entrenamiento. El modelo base, Mistral-Nemo-Instruct-2407, es un transformer decoder-only denso de 12.247.782.400 parámetros con atención por ventana deslizante y RoPE ajustable, entrenado por Mistral AI y NVIDIA. La información proporcionada en este repositorio no incluye detalles sobre el corpus de preentrenamiento, el número de tokens, la composición del dataset ni las etapas de alineación (SFT, RLHF o DPO) del modelo base; esos datos deben consultarse en la model card de `mistralai/Mistral-Nemo-Instruct-2407`.

La contribución técnica de este repositorio es la conversión a GGUF con cuantización Q8_0 y su evaluación conductual. El proceso de cuantización Q8_0 aplica bloques de 8 bits con una escala por bloque, lo que en la práctica reduce el peso a 13,02 GB frente a los 24,50 GB del artefacto F16. El autor documenta el SHA-256 exacto del artefacto evaluado y lo distingue del de las demás precisiones, de modo que la comparación entre F16 y Q8_0 se realiza sobre artefactos con identidad criptográfica registrada. No se describe ninguna innovación arquitectónica propia de esta conversión.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat instructiva heredada del modelo base.
- Razonamiento y respuesta a preguntas de opción múltiple (familia `mcq` evaluada, 92,0% en Q8_0 frente a 90,5% en F16).
- Tool calling y function calling: las familias `toolcall` (93,0% en ambas precisiones) y `toolcall_only` (99,0% en F16, 99,5% en Q8_0) muestran un comportamiento prácticamente idéntico tras la cuantización.
- Generación de JSON estructurado, tanto en un solo paso (`json`, 41,5% en ambas) como en variantes multi-paso (`json_multistep`, 60,0% en ambas).
- Razonamiento con estado y seguimiento de contexto entre turnos (`stateful_followup`, 62,5% en ambas precisiones).
- Respuestas breves combinadas con salida JSON (`mixed_brief_json`, 100% en ambas, con techo de dificultad aceptado).
- Robustez ante entradas ruidosas o adversariales: la familia `fuzz` se mantiene en 53,0% en Q8_0 frente a 52,0% en F16, con adjudicación de solo diagnóstico de regresión.
- Capacidades multilingües: no disponible en la informacion proporcionada para esta ficha; deben consultarse en el modelo base.

## Casos de uso

- Despliegue de asistentes conversacionales en infraestructura propia: con 13,02 GB de pesos Q8_0, el modelo cabe en una GPU de 24 GB o en un servidor con 32 GB de RAM, lo que permite servir un asistente instructivo de 12B sin dependencia de API externa y con licencia Apache-2.0.
- Pipelines de extracción de datos estructurados: la familia `json` y `json_multistep` evalúan precisamente la generación de JSON válido en uno y varios pasos, por lo que el modelo es adecuado para tareas de parsing, rellenado de formularios y transformación de documentos a esquemas fijos donde la salida debe ser mecánicamente consumible.
- Agentes con tool calling en producción: los resultados de `toolcall` (93,0%) y `toolcall_only` (99,5% en Q8_0) respaldan su uso como planificador de llamadas a funciones en orquestadores de agentes, con la advertencia de que el techo de dificultad de `toolcall_only` limita la extrapolación a herramientas y esquemas más complejos que los del fixture evaluado.
- Automatización de atención al cliente con contexto largo: el modelo base soporta 128.000 tokens de contexto, lo que permite mantener historiales de conversación extensos y documentación de producto en la misma ventana; la cuantización Q8_0 preserva el comportamiento de seguimiento entre turnos según `stateful_followup`.
- Evaluación de regresiones en pipelines de cuantización: este repositorio sirve como referencia metodológica para equipos que necesitan decidir entre F16 y Q8_0, ya que documenta contratos, hashes de fixtures y deltas pareados con intervalos de confianza en lugar de comparaciones agregadas.
- Inferencia local en estaciones de trabajo para investigación: al ser GGUF, el modelo se ejecuta con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, lo que facilita experimentación reproducible con un artefacto de identidad verificable.
- Validación de robustez ante entradas ruidosas: la familia `fuzz` y el replay exógeno permiten usar el modelo en entornos donde las entradas del usuario no están normalizadas, con la cautela de que el propio autor clasifica estos resultados como diagnóstico secundario.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación conductual propietaria `quant_eval v7.22.45` del autor, no a benchmarks académicos estándar. Se presenta la comparación pareada F16 frente a Q8_0 por familia, con 200 casos por familia canónica.

| Familia | F16 (baseline) | Q8_0 | Delta (puntos), IC 95% | p bruto | p Holm | Adjudicacion |
|---|---:|---:|---|---:|---:|---|
| json | 41,5% | 41,5% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| json_multistep | 60,0% | 60,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| stateful_followup | 62,5% | 62,5% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| mixed_brief_json | 100,0% | 100,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_at_tested_difficulty_ceiling_limited |
| mcq | 90,5% | 92,0% | +1,5 [-2,7, +5,6] | 0,375 | 1 | preserved_within_margin |
| toolcall | 93,0% | 93,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preserved_within_margin |
| toolcall_only | 99,0% | 99,5% | +0,5 [-2,4, +3,4] | 1 | 1 | preserved_at_tested_difficulty_ceiling_limited |
| fuzz | 52,0% | 53,0% | +1,0 [-2,2, +4,2] | 0,5 | 1 | preserved_within_margin |

Replay exógeno secundario (200 casos, fuera de la familia Holm primaria): F16 37,0%, Q8_0 38,0%, adjudicación `secondary_diagnostic_only`.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos Q8_0: 13,02 GB en disco; el repositorio completo ocupa 13,0 GB.
- VRAM estimada para inferencia: aproximadamente 14-16 GB con overhead de contexto y KV cache para ventanas moderadas; con la ventana completa de 128.000 tokens el KV cache crece de forma significativa y requiere planificación adicional de memoria.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia individual con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, con contexto reducido) y en GPUs de 16 GB ajustando la ventana de contexto. En equipos sin GPU puede ejecutarse en CPU con 16 GB de RAM o más, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa y requerirían los pesos originales en safetensors o una conversión previa.
- Latencia y throughput: no disponible en la informacion proporcionada. No se han publicado mediciones de tokens por segundo para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato evaluado | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407 Q8_0 (este repo) | 12,25B | 128.000 (modelo base) | Apache-2.0 | GGUF Q8_0, 13,02 GB | Hugging Face |
| Mistral-Nemo-Instruct-2407 F16 (mismo autor) | 12,25B | 128.000 (modelo base) | Apache-2.0 | GGUF F16, 24,50 GB | Hugging Face |
| Mistral-Nemo-Instruct-2407 Q4_K_M (mismo autor) | 12,25B | 128.000 (modelo base) | Apache-2.0 | GGUF Q4_K_M, 7,48 GB | Hugging Face |
| Mistral-Nemo-Instruct-2407 Q5_K_M (mismo autor) | 12,25B | 128.000 (modelo base) | Apache-2.0 | GGUF Q5_K_M, 8,73 GB | Hugging Face |

La comparación con arquitecturas alternativas de la misma categoría (por ejemplo, otros modelos densos de 12-14B con contexto largo) no está cubierta por la informacion proporcionada; no se dispone de datos de rendimiento comparables en las mismas condiciones de evaluación.

## Limitaciones y advertencias

- El artefacto con el SHA-256 evaluado (`7e3c4796bca08e7a343fc534fa0ad187a4e9b7ab9bd9cf4b9150b347d10f058b`) no estaba presente en el repositorio en el momento de la verificación de la release. Los ficheros descargables, si existen, tienen identidades distintas y los resultados no deben atribuírseles.
- No se subieron pesos del modelo como parte de esta release de resultados; el repositorio es fundamentalmente un informe de evaluación con artefactos derivados.
- Los resultados de `mixed_brief_json` y `toolcall_only` están limitados por techo de dificultad: acreditan dominio solo dentro del rango de fixtures probado y no permiten extrapolar capacidad más allá de ese rango.
- El replay exógeno y la familia `fuzz` son evidencia de diagnóstico secundario o de regresión, no forman parte de la familia Holm primaria y no deben agruparse con las métricas adaptativas de fuzz.
- El baseline F16 se generó una sola vez y se reutilizó en las tres precisiones; no constituye tres replicaciones independientes del baseline, lo que limita la interpretación de la variabilidad entre precisiones.
- La comparación directa con otros modelos requiere contrato, hash de fixture y split idénticos; los contratos de Qwen y de los modelos base difieren, por lo que no es válido agrupar resultados entre modelos.
- La evaluación es conductual y propietaria (`quant_eval v7.22.45`), no equivale a benchmarks académicos estándar y no permite comparación directa con puntuaciones publicadas de MMLU, HumanEval o GSM8K.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática específica de esta cuantización en la información proporcionada; deben evaluarse sobre el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto ni sobre la reproducibilidad de las mediciones fuera de su infraestructura.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q8-0
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio F16 del mismo autor: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-F16
- Repositorio Q4_K_M del mismo autor: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q4-K-M
- Repositorio Q5_K_M del mismo autor: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q5-K-M
- Resumen JSON de la evaluación: https://huggingface.co/pbhappliedsystems/mistral-nemo-instruct-2407-gguf-Q8-0/blob/main/evaluation_summary.json
- Resultados del modelo en el sitio del autor: https://pbhappliedsystems.com/models/mistral-nemo-instruct-2407
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
