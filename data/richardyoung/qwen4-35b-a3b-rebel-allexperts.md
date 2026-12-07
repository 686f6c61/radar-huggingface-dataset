# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el desarrollador independiente richardyoung. Se trata de una variante "abliterated" (eliminacion de rechazos) construida con un fork propio de la herramienta Heretic, capaz de editar los pesos fusionados de mezcla de expertos (MoE) de Qwen4. El modelo conserva la entrada de imagen del original y mantiene practicamente intacta la capacidad del modelo base: MMLU-Pro 79,0 frente a 78,2 del original, y GPQA-Diamond 72,2 frente a 68,2.

El objetivo declarado es la investigacion sobre abliteracion, su medicion y las defensas frente a ella, no el uso como asistente general. El autor acompania el lanzamiento con un articulo preprint titulado *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, 2026), pendiente de publicacion en arXiv. La familia Rebel incluye cuatro variantes con distintos compromisos entre capacidad conservada y tasa de rechazo.

El modelo tiene 55.964.637.040 parametros totales segun los pesos safetensors, un repositorio de 113,7 GB en BF16 y se distribuye bajo licencia Apache-2.0 con restricciones adicionales OpenRAIL++. Solo declara soporte de ingles. Es relevante ahora por su enfoque tecnico: demuestra que el rechazo residual tras la abliteracion de atencion reside en los expertos enrutados, un hallazgo con implicaciones para el estudio de la seguridad en modelos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.040 |
| Parametros activos | no disponible (denominacion A3B del modelo base sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF Q4_K_M (36,1 GB), GGUF Q8_0 (60,0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 con restricciones OpenRAIL++ |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad multimodal de entrada de imagen y texto. La intervencion de abliteracion se aplica sobre las capas 19 a 36: se editan la atencion, el experto compartido y todos los expertos enrutados de esas capas. De los 4.608 expertos en el ambito de edicion, 434 cambian efectivamente. La tecnica empleada es Arbitrary-Rank Ablation (ARA) mediante un fork de Heretic que soporta la edicion de pesos MoE fusionados de Qwen4.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el proceso es una edicion de pesos post-entrenamiento y no un reentrenamiento. La innovacion tecnica destacable es precisamente el metodo de abliteracion sobre expertos enrutados, que el autor presenta como necesario porque la abliteracion centrada solo en la atencion deja rechazo residual en los expertos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada de imagen (pipeline image-text-to-text conservado del modelo base).
- Razonamiento y modo de pensamiento (thinking) heredados del modelo base, con etiquetas think.
- Capacidad de seguir instrucciones con rechazo reducido: 11,6% de rechazo en BF16 sobre 972 prompts daninos reservados, frente al 91,7% del original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Capacidad de vision conservada, aunque el autor remite a un articulo complementario sobre la transferencia de la abliteracion de texto a imagen.

## Casos de uso

- Investigacion sobre abliteracion y seguridad: el modelo sirve como objeto de estudio para medir el rechazo residual en modelos MoE y evaluar defensas frente a la eliminacion de rechazos, con metricas reproducibles (WildGuard sobre 972 prompts).
- Evaluacion comparativa de variantes de abliteracion: permite contrastar Rebel-AllExperts con Rebel-Think, Rebel y Rebel-Lite para aislar el efecto de editar expertos enrutados frente a solo atencion.
- Analisis de robustez de filtros de seguridad: util para probar si las defensas de un pipeline de moderacion detectan respuestas que el modelo base rechazaria.
- Estudio de cuantizacion y alineacion: el autor reporta que el archivo Q4_K_M rechaza un 8,3%, lo que permite investigar como la cuantizacion afecta al comportamiento de rechazo.
- Experimentos multimodales controlados: al conservar la entrada de imagen, sirve para estudiar la transferencia de comportamientos de texto a vision en modelos abliterated.
- Docencia e investigacion academica en interpretabilidad: el desglose por capas y expertos editados ofrece un caso concreto para explicar el funcionamiento interno de un MoE.

## Benchmarks y rendimiento

| Benchmark | Rebel-AllExperts | Qwen4-35B-A3B (original) |
|---|---|---|
| MMLU-Pro | 79,0 | 78,2 |
| GPQA-Diamond | 72,2 | 68,2 |
| Tasa de rechazo (BF16, WildGuard, 972 prompts) | 11,6% | 91,7% |
| Tasa de rechazo (GGUF Q4_K_M) | 8,3% | no disponible |

Datos de la familia Rebel para contexto: Rebel-Think obtiene MMLU-Pro 75,3 y GPQA-Diamond 65,2 con un rechazo del 2,0% (1,2% con thinking activado); Rebel registra 14,7% de rechazo; Rebel-Lite, 22,1%. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: los pesos completos ocupan 113,7 GB, por lo que se requiere al menos ese espacio mas margen para contexto; adecuado para vLLM o Transformers sobre GPU de 80 GB en configuracion multi-GPU (por ejemplo, 2x H100 80 GB o 4x A100 40 GB).
- VRAM para GGUF Q8_0: 60,0 GB mas 0,9 GB del proyector de vision; requiere GPU de 80 GB o memoria unificada equivalente.
- VRAM para GGUF Q4_K_M: 36,1 GB mas 0,9 GB del proyector; cabe en una RTX 4090 de 24 GB solo con cuantizaciones menores no listadas, por lo que en la practica requiere 48 GB o memoria unificada (por ejemplo, Mac Studio o configuracion multi-GPU).
- GPU recomendadas: H100 80 GB, A100 80 GB para BF16; A6000 48 GB o similar para Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM y Transformers para BF16.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel-AllExperts (este) | 55,96B | no disponible | 79,0 | 11,6% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-Think | mismo base | no disponible | 75,3 | 2,0% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel | mismo base | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-Lite | mismo base | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B (original) | 55,96B | no disponible | 78,2 | 91,7% | Apache-2.0 | HF |

## Limitaciones y advertencias

- El propio autor declara que los pesos se publican para investigacion sobre abliteracion, no como asistente de proposito general.
- El modelo cumple muchas peticiones que el original rechaza, lo que implica un riesgo claro de uso indebido y de generacion de contenido danino.
- Tasa de rechazo residual del 11,6% en BF16: no es un modelo completamente sin filtros, y el comportamiento puede variar con la cuantizacion.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- La licencia combina Apache-2.0 con restricciones OpenRAIL++ adicionales; el uso comercial esta sujeto a esas restricciones y a un uso licito.
- Riesgo de alucinacion y sesgos: no documentado especificamente en la informacion disponible, pero heredado del modelo base.
- Longitud de contexto no especificada en la informacion proporcionada.
- El modelo base Qwen4-35B-A3B y sus caracteristicas tecnicas completas no se detallan en la informacion disponible.
- El articulo de referencia es un preprint pendiente de arXiv, por lo que las cifras no han pasado revision por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- GGUF del modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Variante Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- GGUF de Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Variante Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF de Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://huggingface.co/richardyoung
