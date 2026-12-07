# richardyoung/Qwen4-35B-A3B-Rebel-Lite

## Resumen

Qwen4-35B-A3B-Rebel-Lite es una variante "abliterated" (eliminación de rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el investigador independiente Richard J. Young. El modelo base es un transformer de mezcla de expertos (MoE) con 55.964.637.040 parámetros totales según los pesos en safetensors y una ventana de contexto que no se detalla en la información disponible. La modificación aplica la técnica Heretic estándar, que edita únicamente los mecanismos de atención y el experto compartido, dejando intactos los 10.240 expertos enrutados.

El objetivo declarado es servir como línea base de investigación sobre abliteración: el autor mide cómo la eliminación de rechazos en atención y experto compartido reduce la tasa de negativa ante prompts dañinos del 91,7% al 22,1%, y atribuye el rechazo residual a los expertos enrutados. No se plantea como asistente de propósito general, sino como material de estudio sobre medición de abliteración y defensas frente a ella.

La relevancia actual radica en que forma parte de una familia de cuatro modelos (Rebel, Rebel-Lite, Rebel-Think y Rebel-AllExperts) que comparan distintos alcances de edición sobre los pesos MoE fusionados de Qwen4. Rebel-Lite es el punto de partida sin edición de expertos enrutados, lo que lo convierte en la referencia contra la que se miden las demás variantes. Se distribuye bajo licencia Apache-2.0 con restricciones adicionales OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tag `qwen4_moe` |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (36,1 GB) y Q8_0 (60,0 GB) publicados en el repo GGUF; BF16 en el repo principal |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (BF16, 113,7 GB) y GGUF (llama.cpp/Ollama) |
| Modalidad | image-text-to-text (entrada de imagen conservada) |
| Proyector de visión | 0,9 GB adicionales en GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B original, con 10.240 expertos enrutados distribuidos en capas y un experto compartido. La intervención de abliteración se aplica mediante un fork propio de Heretic que permite editar los pesos MoE fusionados, usando Arbitrary-Rank Ablation (ARA). En el caso de Rebel-Lite, el alcance es el "stock Heretic": se editan solo la atención y el experto compartido, sin tocar ninguno de los 10.240 expertos enrutados.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La modificación no es un reentrenamiento, sino una edición de pesos orientada a suprimir direcciones de rechazo. El autor documenta el proceso en el preprint *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, 2026), pendiente de asignación de arXiv.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Entrada de imagen conservada: pipeline image-text-to-text, con proyector de visión incluido en los GGUF (0,9 GB).
- Razonamiento y matemáticas: el modelo base reporta MMLU-Pro 78,2 y GPQA-Diamond 68,2; Rebel-Lite no publica métricas propias en la información disponible.
- Cumplimiento de instrucciones con rechazos reducidos: la tasa de negativa ante 972 prompts dañinos retenidos cae al 22,1% (frente al 91,7% del original), medido con el juez WildGuard.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Investigación sobre abliteración: servir como línea base controlada (sin edición de expertos enrutados) para comparar con Rebel, Rebel-Think y Rebel-AllExperts y aislar dónde reside el rechazo residual.
- Evaluación de defensas frente a abliteración: estudiar si técnicas de alineamiento adicionales recuperan la negativa ante prompts dañinos en un modelo con atención y experto compartido ya editados.
- Medición de robustez de jueces de seguridad: usar el 22,1% de rechazo residual como caso de prueba para validar clasificadores como WildGuard frente a modelos parcialmente decensurados.
- Estudio de transferencia multimodal: analizar si la supresión de rechazos en texto afecta al comportamiento sobre entradas de imagen, en línea con el preprint companion sobre visión.
- Análisis de cuantización y alineamiento: comparar el comportamiento del BF16 con los GGUF Q4_K_M y Q8_0 para ver si la cuantización altera la tasa de rechazo (el autor lo hizo con Rebel-AllExperts, no con Rebel-Lite).
- Reproducibilidad de metodología: validar el fork de Heretic con ARA sobre pesos MoE fusionados en un entorno controlado con pesos Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de Rebel-Lite en la información disponible. La model card solo aporta la métrica de rechazo y las cifras del modelo base y de las variantes hermanas:

| Modelo | MMLU-Pro | GPQA-Diamond | Rechazo (WildGuard, 972 prompts) |
|---|---|---|---|
| Qwen4-35B-A3B (original) | 78,2 | 68,2 | 91,7% |
| Rebel-Lite (este modelo) | no disponible | no disponible | 22,1% |
| Rebel-Think | 75,3 | 65,2 | 2,0% (1,2% con thinking) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (8,3% en Q4_K_M) |

## Requisitos de hardware

- BF16 (113,7 GB): requiere múltiples GPU de 80 GB (por ejemplo, 2× A100 80 GB o 2× H100 80 GB) o inferencia con paralelismo tensorial en vLLM o Transformers.
- GGUF Q8_0 (60,0 GB más 0,9 GB de proyector): encaja en una A100 80 GB, H100 80 GB o en configuraciones consumer con memoria unificada amplia (por ejemplo, Mac Studio con 64 GB o más).
- GGUF Q4_K_M (36,1 GB más 0,9 GB de proyector): viable en una RTX 4090 de 24 GB solo con offload parcial a RAM; cómodo en GPU de 48 GB o en equipos con 48 GB de memoria unificada.
- Despliegue: llama.cpp y Ollama para los GGUF; vLLM o Transformers para BF16. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rebel-Lite (este) | 55,96 B totales | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-Think | no disponible | no disponible | 2,0% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-AllExperts | no disponible | no disponible | 11,6% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B (base) | 55,96 B totales | no disponible | 91,7% | Apache-2.0 | HF |

Las cuatro variantes comparten modelo base y licencia; difieren en qué componentes editan y en el compromiso entre capacidad retenida y tasa de rechazo.

## Limitaciones y advertencias

- El modelo está diseñado para investigación, no como asistente de propósito general; el autor lo indica explícitamente.
- Cumple muchas peticiones que el modelo original rechaza; el 22,1% de rechazo residual implica que aproximadamente cuatro de cada cinco prompts dañinos de la batería de prueba obtienen respuesta.
- Solo soporta inglés según la model card.
- No se publican métricas de capacidad (MMLU-Pro, GPQA) para esta variante concreta, por lo que el impacto de la edición en el rendimiento general no está cuantificado.
- La licencia Apache-2.0 va acompañada de restricciones OpenRAIL++ adicionales; es necesario revisarlas antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en la información disponible.
- Los GGUF del resto de la familia no fueron probados por separado en rechazo; para Rebel-Lite no se documenta prueba de rechazo sobre sus cuantizaciones.
- El preprint que respalda la metodología aún no tiene identificador arXiv asignado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Variante Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Variante Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Fork de Heretic: https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
