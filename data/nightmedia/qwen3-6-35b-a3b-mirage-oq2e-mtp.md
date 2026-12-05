# nightmedia/Qwen3.6-35B-A3B-Mirage-oQ2e-mtp

## Resumen

Qwen3.6-35B-A3B-Mirage-oQ2e-mtp es un modelo de lenguaje de tipo merge experimental publicado por el usuario nightmedia en Hugging Face. Se construye a partir de la fusión de dos linajes principales (TerminalHorizon-35B-A3B y Brainwaves-Nex-Uncensored) y agrega componentes de modelos como Iris-mini, Thomson-1.0-Small, Qwen-AgentWorld-35B-A3B y variantes abliterated. La arquitectura subyacente es qwen3_5_moe, un transformer con mezcla de expertos, con 35.951.822.704 parámetros totales y un tamaño de repositorio de 14,1 GB en cuantización de 2 bits.

El modelo se distribuye como un checkpoint de 2 bits (oQ2e-mtp) orientado a despliegue con memoria reducida, e incluye una tabla comparativa de cuantizaciones con métricas de perplejidad, memoria pico y tokens por segundo. Está etiquetado como image-text-to-text en el pipeline, aunque las capacidades multimodales no se detallan en la información disponible. Su licencia es Apache 2.0 y declara soporte para inglés, chino, japonés y español.

La relevancia de esta ficha es acotada: se trata de un merge comunitario con fines de investigación y experimentación, con 207 descargas y sin likes, lo que sugiere un uso nicho. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K) en la información disponible; solo se ofrecen métricas internas de la familia "brainwaves" y evaluaciones parciales en ARC-Challenge, TruthfulQA y HumanEval para las variantes oQ4e y oQ3e.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (oQ2e-mtp); la model card referencia otras variantes: bf16, q8-hi, mxfp8, qx86-hi, oQ8e-mtp, q6-hi, qx64-hi, oQ6e-mtp, oQ4e-mtp, mxfp4, oQ3e-mtp, oQ2.7e-mtp, oQ2.5e-mtp |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5_moe, es decir, un transformer con capas de mezcla de expertos (MoE) sobre la familia Qwen 3.5/3.6. El modelo es un merge construido con mergekit a partir de dos linajes: shunzou05/TerminalHorizon-35B-A3B y nightmedia/Qwen3.6-35B-A3B-Brainwaves-Nex-Uncensored. A su vez, en la composición participan AllSpark-Research/Iris-mini, thomsonreuters/Thomson-1.0-Small, nightmedia/Qwen3.6-35B-A3B-Fable-Holo3.1, nightmedia/Qwen3.6-35B-A3B-FSM, Qwen/Qwen-AgentWorld-35B-A3B, orcarouter/Nex-N2.5-mini-Uncensored y Jiunsong/SuperQwen-AgentWorld-35B-A3B-abliterated.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Las etiquetas del modelo mencionan distillation, reasoning, chain-of-thought, long-cot, sft, lora e instruction-tuned, lo que sugiere un pipeline de destilación y ajuste supervisado sobre el modelo base, pero no se aportan detalles cuantitativos. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; el sufijo "mtp" aparece en el nombre de la cuantización, pero su significado no se explica en la model card.

## Capacidades

- Generación de texto conversacional e instruction-tuned, según las etiquetas del modelo.
- Razonamiento con cadena de pensamiento (chain-of-thought) y cadenas largas (long-cot), con etiquetas think mencionadas en las etiquetas del autor.
- Capacidades matemáticas y STEM, según las etiquetas math y stem.
- Generación de código, respaldada por la etiqueta coding y por la evaluación en HumanEval de las variantes oQ3e y oQ4e.
- Capacidades multilingües limitadas a inglés, chino, japonés y español.
- Pipeline declarado image-text-to-text, aunque no se detallan las capacidades de visión en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el nombre del modelo base Qwen-AgentWorld sugiere orientación a agentes, pero no se confirma.
- Modo thinking explícito: las etiquetas incluyen reasoning y long-cot, pero no se documenta un modo de pensamiento conmutable.

## Casos de uso

- Investigación sobre fusiones de modelos: el checkpoint permite estudiar el efecto de mergekit sobre un MoE de 35B y comparar las métricas "brainwaves" entre cuantizaciones, gracias a la tabla de perplejidad y memoria incluida.
- Despliegue en hardware con memoria limitada: la variante oQ2e-mtp ocupa 19,58 GB de memoria pico según la model card, lo que permite ejecutar un modelo de 35B en GPUs de consumo alto o en estaciones de trabajo con menos de 24 GB.
- Evaluación comparativa de cuantizaciones: la tabla de perplejidad y tokens por segundo (de 1697 tok/s en bf16 a 1726 tok/s en oQ2e-mtp) sirve para seleccionar el equilibrio entre calidad y memoria en un pipeline de inferencia.
- Experimentación con modelos abliterated y sin censura: la inclusión de Nex-N2.5-mini-Uncensored y SuperQwen-AgentWorld-abliterated permite investigar el comportamiento de modelos con filtros reducidos, siempre con las cautelas éticas correspondientes.
- Generación de código en entornos de prueba: la evaluación en HumanEval de las variantes oQ3e (95,7%) y oQ4e (96,3%) sugiere utilidad para tareas de autocompletado y generación de funciones en prototipos.
- Respuesta a preguntas factuales: la evaluación en TruthfulQA (91,4% en oQ3e y 91,7% en oQ4e) indica un rendimiento razonable en preguntas de sentido común, aunque con tasas de omisión por límite de tokens.
- Multilingüismo acotado: para aplicaciones en inglés, chino, japonés o español, el modelo puede gestionar conversaciones multi-turno, aunque no se documenta la longitud de contexto.

## Benchmarks y rendimiento

La model card incluye métricas internas de la familia "brainwaves" (arc, arc/e, boolq, hswag, obkqa, piqa, wino) por cuantización, además de perplejidad, memoria pico y tokens por segundo. Los resultados de oQ2e-mtp son: arc 0,657; arc/e 0,847; boolq 0,905; hswag 0,736; obkqa 0,430; piqa 0,813; wino 0,724. La perplejidad es 4,160 ± 0,026, la memoria pico 19,58 GB y la velocidad 1726 tokens/s.

| Benchmark | oQ4e-mtp | oQ3e-mtp |
|---|---|---|
| ARC-Challenge | 97,5% (1172 muestras) | 96,7% (1172 muestras, 1 omitida) |
| TruthfulQA | 91,7% (817 muestras, 12 omitidas) | 91,4% (817 muestras, 17 omitidas) |
| HumanEval | 96,3% (164 muestras, 3 omitidas) | 95,7% (164 muestras, 2 omitidas) |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. Las cifras de ARC-Challenge, TruthfulQA y HumanEval corresponden a evaluaciones parciales de omlx.ai y solo están documentadas para oQ4e-mtp y oQ3e-mtp, no para la variante oQ2e-mtp de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,58 GB de memoria pico para oQ2e-mtp según la model card; 23,40 GB para oQ3e-mtp; 27,64 GB para oQ4e-mtp; 76,22 GB para bf16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por memoria, oQ2e-mtp podría caber en GPUs de 24 GB (RTX 4090, A10G, L4) y en Apple Silicon con memoria unificada suficiente; bf16 requeriría GPUs de 80 GB (A100, H100).
- Cabe en GPU de consumo: sí, la variante oQ2e-mtp con 19,58 GB de memoria pico es compatible con GPUs de 24 GB, aunque el margen es ajustado.
- Opciones de despliegue: transformers es la librería declarada; las etiquetas mencionan unsloth y mlx, lo que sugiere soporte para Unsloth y MLX. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card reporta 1726 tokens/s para oQ2e-mtp, 1673 tokens/s para oQ3e-mtp, 1584 tokens/s para oQ4e-mtp y 1697 tokens/s para bf16, medidos en el entorno del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Mirage-oQ2e-mtp | 35,95B (MoE) | no disponible | Apache 2.0 | Hugging Face, 207 descargas |
| Qwen3.6-35B-A3B-Instruct (base) | 35B (MoE) | no disponible | no disponible en la información | Referenciado como baseline en la model card |
| Qwen3.6-35B-A3B-Brainwaves-Nex-Uncensored | 35B (MoE) | no disponible | no disponible en la información | Componente del merge |
| TerminalHorizon-35B-A3B | 35B (MoE) | no disponible | no disponible en la información | Componente del merge |

No se dispone de datos de rendimiento comparables entre estos modelos más allá de las métricas "brainwaves" y de perplejidad incluidas en la model card. El baseline Qwen3.6-35B-A3B-Instruct presenta una perplejidad de 5,138 ± 0,037 en mxfp8 frente a 3,776 ± 0,023 del modelo fusionado en la misma cuantización, lo que sugiere una mejora en la modelación del lenguaje, aunque no se puede atribuir a capacidades específicas sin benchmarks estándar.

## Limitaciones y advertencias

- Modelo experimental y merge comunitario: no es un lanzamiento oficial de Qwen ni de un laboratorio consolidado, y su robustez en producción no está validada.
- Sin benchmarks estándar publicados: no hay resultados de MMLU, GSM8K ni otras evaluaciones ampliamente aceptadas en la información disponible.
- Las evaluaciones de ARC-Challenge, TruthfulQA y HumanEval solo están documentadas para oQ3e-mtp y oQ4e-mtp, no para la variante oQ2e-mtp de este repositorio.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; la evaluación en TruthfulQA muestra tasas de omisión por límite de tokens (12 y 17 muestras en oQ4e y oQ3e respectivamente).
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones de contexto largo.
- Cobertura idiomática limitada a en, zh, ja y es; no se declara soporte para otras lenguas.
- La inclusión de componentes abliterated y uncensored puede reducir los filtros de seguridad y aumentar el riesgo de generar contenido inapropiado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las licencias de los modelos base y componentes del merge.
- El pipeline declarado image-text-to-text no está respaldado por documentación sobre capacidades de visión en la información disponible.
- El significado del sufijo "mtp" y de las etiquetas "Deckard(qx)" y "Fable" no se explica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage-oQ2e-mtp
- Benchmark ARC-Challenge oQ4e: https://omlx.ai/benchmarks/intelligence/at212qt2
- Benchmark TruthfulQA oQ4e: https://omlx.ai/benchmarks/intelligence/0cfturoz
- Benchmark HumanEval oQ4e: https://omlx.ai/benchmarks/intelligence/9203c64r
- Benchmark ARC-Challenge oQ3e: https://omlx.ai/benchmarks/intelligence/vcdqpguq
- Benchmark TruthfulQA oQ3e: https://omlx.ai/benchmarks/intelligence/3zij6idy
- Benchmark HumanEval oQ3e: https://omlx.ai/benchmarks/intelligence/3zij6idy
