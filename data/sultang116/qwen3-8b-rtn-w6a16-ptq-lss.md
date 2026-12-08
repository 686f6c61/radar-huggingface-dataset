# Sultang116/Qwen3-8B-RTN-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116 como artefacto de un estudio academico sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. El modelo aplica cuantizacion RTN (round-to-nearest, sin calibracion) exclusivamente a los pesos, con precision de 6 bits para los pesos y 16 bits (bfloat16) para las activaciones, manteniendo el `lm_head` en bfloat16.

El interes practico reside en su relacion calidad/compresion: sobre el modelo base en bfloat16, el checkpoint presenta un incremento de perplejidad de solo el 0,80% en WikiText-2 y retiene el 99,88% de la precision MMLU 5-shot (0,7485 frente a 0,7494). Esto lo convierte en una alternativa atractiva cuando se necesita reducir el espacio de pesos manteniendo un comportamiento casi identico al original, aunque su proposito declarado es la investigacion, no el despliegue en produccion.

El modelo hereda la arquitectura y capacidades de Qwen3-8B (8.190.735.360 parametros, transformer denso con modo de razonamiento), pero el autor no documenta en la model card los detalles de arquitectura del modelo base ni sus capacidades funcionales. La licencia es Apache-2.0, heredada de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B; detalles no disponibles en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W6A16: pesos int6 simetricos, group size 128, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos respecto a Qwen3-8B: es un transformer denso de aproximadamente 8,19 mil millones de parametros. La unica transformacion es la cuantizacion de pesos mediante RTN, un metodo sin calibracion que redondea cada peso al valor representable mas cercano en una rejilla int6 simetrica con grupos de 128 elementos. Las activaciones permanecen en bfloat16 y la capa de salida (`lm_head`) se excluye de la cuantizacion para preservar la calidad de la distribucion de logits.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor documenta la receta exacta (`recipe.yaml`) y metadatos de construccion (`agent38_build.json`), ademas de un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`. No se describe ningun entrenamiento adicional, ajuste fino ni etapa de RLHF/DPO sobre el checkpoint cuantizado; el modelo base Qwen3-8B incorpora el entrenamiento original de Qwen, que no se detalla en esta model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen3-8B (no verificadas de forma independiente en este checkpoint).
- Capacidad de razonamiento en modo extendido (etiquetas think) propia de la familia Qwen3, segun el modelo base; no documentada explicitamente en esta model card.
- Generacion de codigo y matematicas como parte del perfil de Qwen3-8B; no evaluada en la model card.
- Soporte de tool calling y function calling: no documentado en esta model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Capacidades multilingues: no documentadas (el campo de idiomas figura como no disponible).
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigacion sobre cuantizacion: el proposito declarado es medir como RTN a 6, 4, 3 y 2 bits altera el comportamiento de LLMs en simulaciones sociales (prediccion de respuestas a encuestas y efectos de tratamiento). Este checkpoint W6A16 sirve como punto de la curva de bits.
- Despliegue con memoria reducida: al almacenar pesos en int6 (repo de 7,8 GB frente a los ~16 GB en bfloat16), permite servir Qwen3-8B en GPUs con menos VRAM manteniendo una calidad casi identica al original.
- Servicio de inferencia con vLLM: se lanza directamente con `vllm serve Sultang116/Qwen3-8B-RTN-W6A16-PTQ-LSS`; vLLM 0.25.0 selecciona `HummingLinearKernel` para WNA16 de 6 bits.
- Reproducibilidad de experimentos: los hashes SHA-256 y el `ckpt_sha` permiten verificar la integridad del checkpoint en pipelines de evaluacion.
- Baseline de comparacion: util como referencia W6A16 frente a variantes W8A16, W4A16, W3A16 y W2A16 del mismo estudio.
- Pruebas de regresion de calidad: comparar perplejidad y MMLU del checkpoint cuantizado frente al base bf16 en un pipeline de validacion antes de adoptar cuantizacion en produccion.

## Benchmarks y rendimiento

| Modelo | Perplejidad (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,800 | +0,80% | 0,7485 | 99,88% |

Perplejidad medida en el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens (protocolo GPTQ/AWQ). No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 7,8 GB en int6; con cache KV y overhead de runtime, se estima un consumo en torno a 10-14 GB para contextos moderados (estimacion, no documentada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio concurrente; suficiente una GPU consumer de 16-24 GB para inferencia de un solo usuario con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080/5090) para contextos no muy largos.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado y el unico validado por el autor; requiere el kernel `HummingLinearKernel` para WNA16 de 6 bits. Otros runtimes (llama.cpp, Ollama, TGI) no estan documentados para este formato compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B W6A16) | 8,19 B | no disponible | W6A16 RTN | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible en esta ficha | bf16 | Apache-2.0 | Hugging Face |
| Variantes W8A16/W4A16 del mismo estudio | 8,19 B | no disponible | W8A16 / W4A16 | Apache-2.0 | Segun el autor (no enlazadas) |
| Variantes W3A16/W2A16 del mismo estudio | 8,19 B | no disponible | W3A16 / W2A16 | Apache-2.0 | Segun el autor (no enlazadas) |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad en produccion sin evaluacion propia.
- Perdida de calidad por cuantizacion: aunque pequena (+0,80% PPL, 99,88% de recuperacion MMLU), existe una degradacion medible frente a bf16 que puede acumularse en tareas sensibles.
- Compatibilidad de runtime limitada: solo vLLM 0.25.0 con `HummingLinearKernel` esta documentado; otros motores pueden no soportar W6A16 de compressed-tensors.
- Sesgos: no documentados en la model card; hereda los sesgos del modelo base Qwen3-8B, no evaluados aqui.
- Riesgo de alucinacion: no evaluado en este checkpoint; el modelo base es un LLM generativo y presenta el riesgo habitual.
- Idiomas y contexto: no documentados; no se puede confirmar el soporte multilingue ni la ventana de contexto desde esta ficha.
- Sin datos de adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Uso comercial: permitido por Apache-2.0, pero el autor no lo recomienda fuera del ambito de investigacion declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
