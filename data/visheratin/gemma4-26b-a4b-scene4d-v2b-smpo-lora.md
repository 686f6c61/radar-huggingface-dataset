# visheratin/gemma4-26b-a4b-scene4d-v2b-smpo-lora

## Resumen

El modelo `gemma4-26b-a4b-scene4d-v2b-smpo-lora` es un adaptador LoRA de segunda etapa (Stage 2) entrenado por el desarrollador independiente `@visheratin` sobre el checkpoint fusionado `visheratin/gemma4-26b-a4b-scene4d-v2b`, que a su vez parte de `google/gemma-4-26B-A4B-it`. Forma parte de la competición White Circle Halo (`ft-gemma` track) y se ha construido con la herramienta White Circle Halo 1.3.0. El objetivo es mejorar la calidad de las respuestas del modelo en tareas de comprensión de escenas 4D (scene4d), un dominio multimodal de imagen-texto a texto.

Técnicamente es un adaptador PEFT (LoRA) con rango 32 y alpha 64 aplicado sobre las proyecciones de atención y MLP del transformer, manteniendo congelado el vision tower. La segunda etapa emplea SMPO (Smooth Margin Preference Optimization) con `loss_type=smooth_lower_bound`, partiendo de 816 pares de alto margen seleccionados de 6.400 rollouts de la etapa 1. El resultado es una mejora medible pero modesta sobre la evaluación `eval_v2`: de 0,6045 a 0,6092 en overall, con un incremento más notable en `coverage_4d` (+0,0376).

Es relevante para quienes trabajan en alineación multimodal con preferencias y quieran un ejemplo reproducible de pipeline SFT + SMPO sobre un modelo Gemma 4 MoE, con receta de entrenamiento documentada y artefactos públicos. El adaptador no está pensado para servirse directamente: debe fusionarse con `halo run merge-peft-adapters` antes de usar vLLM o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención mixta y MoE nativo de expertos agrupados (según model card de Halo) |
| Parametros totales | no disponible (el modelo base es `gemma-4-26B-A4B-it`; el adaptador LoRA ocupa 2,0 GB en repo) |
| Parametros activos | no disponible (el nombre "A4B" sugiere ~4B activos, pero no se confirma en la información) |
| Longitud de contexto | 14.336 tokens (`max_length` de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con enlace adicional a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo multimodal de tipo image-text-to-text con arquitectura de atención mixta y MoE de expertos agrupados (grouped-expert MoE), según se desprende de la model card que menciona el formato nativo de LoRA para ese tipo de capas. El LoRA tiene rango `r=32`, `alpha=64`, `dropout=0.0`, y se aplica a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; el vision tower permanece congelado durante el entrenamiento.

El entrenamiento es de dos etapas. La etapa 1 (SFT) produce el checkpoint `gemma4-26b-a4b-scene4d-v2b`. La etapa 2, documentada aquí, usa SMPO con `loss_type=smooth_lower_bound`, `beta=1.0`, `target_margin=0.4`, `initial_margin=0.2`, `chosen_sft_ratio=0.75` y `lower_clip_percentile=0.02`, sobre un dataset de 816 pares de alto margen extraídos de 6.400 rollouts de la etapa 1, más shards de imagen del dataset `halo-scene4d-sft`. Se entrenan 2 épocas con schedule coseno, `lr=2e-5`, batch efectivo 16, `max_length=14336` y `seed=42`, en aproximadamente 39 minutos sobre 1× H200.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`).
- Comprensión de escenas 4D (scene4d), dominio específico del ajuste.
- Razonamiento multimodal: la evaluación general reporta AI2D 0,960.
- Razonamiento matemático: GSM8K 0,975 en la evaluación general.
- Conocimiento general: MMLU 0,855 en la evaluación general.
- Conversacional multi-turno (tag `conversational`).
- Tool calling / function calling: no confirmado en la información disponible.
- Modo thinking: no confirmado en la información disponible.
- Capacidades de audio: no confirmado en la información disponible.
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- Análisis de escenas 4D para investigación en visión por computador: el adaptador mejora `coverage_4d` de 0,4316 a 0,4692, por lo que es útil para pipelines que necesitan describir o razonar sobre escenas con información temporal.
- Fine-tuning reproducible de alineación multimodal: sirve como receta de referencia (SFT + SMPO con Halo 1.3.0) para equipos que quieran replicar el pipeline sobre Gemma 4 u otros modelos.
- Evaluación comparativa de métodos de preferencias: el par SFT vs SMPO con métricas de 3 semillas permite estudiar el efecto de SMPO frente a DPO/RLHF en dominios visuales.
- Prototipado de asistentes visuales en inglés: dado que el modelo base es image-text-to-text y el adaptador mantiene esa pipeline, se puede usar para responder preguntas sobre imágenes en escenarios de demo.
- Generación de descripciones estructuradas de escenas para datasets: el modelo puede producir anotaciones de alto nivel que luego se revisen manualmente en pipelines de curación de datos.
- Estudio de eficiencia de entrenamiento: la receta entrena 2 épocas en ~39 min en 1× H200, lo que permite iterar rápido en experimentos de alineación con presupuesto limitado.
- Integración en estudios de caso de la competición White Circle Halo: útil para reproducir o comparar resultados dentro del track `ft-gemma`.

## Benchmarks y rendimiento

| Benchmark | Base | SFT v2b | SMPO v2b (3 semillas) |
|---|---|---|---|
| eval_v2 overall (328 items, 16k max tokens) | 0,2477 ± 0,0013 | 0,6045 | 0,6092 ± 0,0086 |
| coverage_4d | no disponible | 0,4316 | 0,4692 ± 0,0301 |
| General (500 items) | no disponible | 0,926 | 0,924 |
| GSM8K | no disponible | no disponible | 0,975 |
| AI2D | no disponible | no disponible | 0,960 |
| MMLU | no disponible | no disponible | 0,855 |

## Requisitos de hardware

- El adaptador LoRA ocupa 2,0 GB en el repositorio, pero no se sirve solo: debe fusionarse con el checkpoint base antes de inferencia.
- El modelo fusionado es de 26B parámetros (con ~4B activos según el nombre), por lo que la VRAM de inferencia depende de la cuantización elegida; no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas para el entrenamiento documentado: 1× H200 (39 min para 2 épocas). Para inferencia se recomienda A100/H100 por el tamaño del modelo.
- Cabida en GPU de consumo: no confirmado; un modelo de 26B requiere cuantización agresiva (p. ej. 4-bit) para intentar encajar en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: vLLM o Transformers tras fusionar con `halo run merge-peft-adapters`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros adaptadores en la información disponible. Como referencia de categoría, el modelo base `google/gemma-4-26B-A4B-it` es el punto de partida; el checkpoint SFT `visheratin/gemma4-26b-a4b-scene4d-v2b` es el predecesor inmediato y el modelo fusionado `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo` es el artefacto listo para producción. No hay datos de benchmarks frente a otros adaptadores de la competición.

## Limitaciones y advertencias

- El adaptador está especializado en el dominio scene4d; su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- Solo soporta inglés (`language: en`); no se garantiza calidad en otros idiomas.
- No debe servirse directamente: requiere fusión con el checkpoint base mediante `halo run merge-peft-adapters` para vLLM o Transformers.
- La mejora sobre SFT es modesta (0,6045 → 0,6092) y con varianza entre semillas (±0,0086), por lo que no debe esperarse un salto cualitativo grande.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan mitigaciones específicas.
- Sesgos: no documentados en la información disponible.
- Licencia apache-2.0, pero con enlace adicional a la licencia de Gemma 4; conviene revisar los términos de uso comercial del modelo base antes de desplegar.
- El vision tower está congelado, por lo que las capacidades visuales no se han adaptado al dominio scene4d más allá de lo que aporta el ajuste de las capas de lenguaje.
- El repositorio tiene pocas descargas (23) y 0 likes, lo que sugiere poca validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo-lora
- Modelo fusionado final: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Checkpoint SFT etapa 1: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Dataset SMPO: https://huggingface.co/datasets/visheratin/halo-scene4d-smpo-v2b
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Writeup técnico: https://huggingface.co/spaces/visheratin/scene4d-writeup
- Studio interactivo: https://scene-take-story-studio.lovable.app/
- Mirror estático en HF Spaces: https://huggingface.co/spaces/visheratin/scene4d-studio
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
