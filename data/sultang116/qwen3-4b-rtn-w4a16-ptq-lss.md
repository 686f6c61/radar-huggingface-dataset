# Sultang116/Qwen3-4B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una derivacion post-entrenamiento (PTQ, post-training quantization) generada con la tecnica RTN (round-to-nearest, sin calibracion) en formato weight-only W4A16: los pesos se almacenan en enteros de 4 bits y las activaciones permanecen en bfloat16. El objetivo declarado por el autor no es ofrecer un modelo de proposito general, sino servir de material de estudio para medir como la cuantizacion afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

El modelo base Qwen3-4B es un transformer denso de 4.022 millones de parametros (4,02 mil millones) desarrollado por el equipo Qwen de Alibaba. Esta ficha describe exclusivamente el checkpoint cuantizado, cuyas especificaciones de contexto, idiomas y capacidades heredan las del modelo original, aunque el autor no las documenta en la model card.

La relevancia de este checkpoint es acotada: se publica como artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, y su interes principal reside en la receta de cuantizacion reproducible (fichero `recipe.yaml` y metadatos de construccion en `agent30_build.json`) y en la medicion de perplejidad reportada, que cuantifica el coste de calidad de aplicar RTN 4 bits sobre Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); pesos cuantizados con compressed-tensors en formato pack-quantized |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B; el autor no la documenta) |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, group size 128, observer memoryless_minmax, sin calibracion (RTN); activaciones en bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible en la model card (heredados de Qwen3-4B) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con vLLM |
| Tamano del repositorio | 2,7 GB |
| Herramientas de construccion | llm-compressor 0.14.0.1, compressed-tensors 0.19.0 |
| Kernel verificado | Marlin, con vLLM 0.25.0 |
| Revision del modelo base | `1cfa9a7208912126459214e8b04321603b3df60c` |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos: replica la red del Qwen3-4B original y solo modifica la representacion numerica de los pesos. La cuantizacion se aplica capa a capa con RTN, es decir, redondeo al entero de 4 bits mas cercano sin fase de calibracion ni datos de ajuste. Los pesos se agrupan en bloques de 128 elementos con escala simetrica, y la capa de salida (`lm_head`) se excluye de la cuantizacion para preservar la fidelidad del vocabulario. El resultado se serializa en el formato pack-quantized de compressed-tensors, que empaqueta varios valores int4 por byte y permite su carga directa en vLLM con el kernel Marlin.

No hay entrenamiento adicional, RLHF ni DPO en este artefacto: es una transformacion puramente post-entrenamiento del modelo base. El autor documenta la integridad del checkpoint mediante un fingerprint (`ckpt_sha` = `37986f4ceb6ceaf647b326f3f595d1a9c96f3b64429a3db3c3e35032be76fa42`) y hashes SHA-256 por fichero en `SHA256SUMS`. La unica metrica de calidad publicada es la perplejidad de tokens sobre WikiText-2 raw test con ventanas no solapadas de 2048 tokens: 14,911 frente a 13,645 del base en bfloat16, lo que supone un incremento del 9,27 %.

## Capacidades

- Generacion de texto autoregresiva, heredada de Qwen3-4B.
- Razonamiento y matematicas: capacidades del modelo base, no reevaluadas tras la cuantizacion.
- Generacion de codigo: capacidad del modelo base, sin benchmarks especificos para este checkpoint.
- Modo thinking: el modelo base Qwen3 emplea etiquetas think; el autor no documenta si el proceso de cuantizacion afecta a este comportamiento.
- Tool calling y function calling: no documentado para este checkpoint; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas en la model card; dependen del modelo base.
- Vision y audio: no disponibles (el modelo base es solo texto).
- Carga y generacion verificadas en vLLM 0.25.0 con kernel Marlin.

## Casos de uso

- Estudio de cuantizacion en simulacion social: es el uso declarado por el autor. El checkpoint sirve para comparar predicciones de respuestas a encuestas y de efectos de tratamiento frente al Qwen3-4B en bfloat16, aislando el efecto de RTN 4 bits en tareas de simulacion.
- Investigacion sobre degradacion por PTQ: con una perplejidad medida de +9,27 % frente al base, permite analizar que tipos de tareas toleran ese coste y cuales no, usando el mismo prompt y semilla en ambos modelos.
- Reproducibilidad de recetas de cuantizacion: el repositorio incluye `recipe.yaml` y `agent30_build.json`, de modo que un equipo puede reconstruir el checkpoint con llm-compressor 0.14.0.1 y verificar los hashes de `SHA256SUMS`.
- Despliegue de bajo coste en vLLM: con 2,7 GB de pesos y kernel Marlin, el modelo ocupa aproximadamente la mitad que el base en bfloat16 y puede servirse con `vllm serve` en una GPU consumer con suficiente VRAM para el contexto elegido.
- Pruebas de integracion de compressed-tensors: util para validar pipelines que cargan checkpoints pack-quantized en vLLM 0.25.0 antes de pasar a modelos mayores.
- Docencia y formacion: ejemplo concreto de cuantizacion weight-only W4A16 con grupo 128 y observer minmax, con metrica de perplejidad publicada, adecuado para explicar el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

Unica metrica publicada por el autor: perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, protocolo de los papers de GPTQ y AWQ).

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Qwen3-4B-RTN-W4A16-PTQ-LSS | 14,911 | +9,27 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,7 GB en el repositorio; en ejecucion hay que sumar activaciones en bfloat16, cache KV y overhead del runtime de vLLM. Para contextos cortos, un presupuesto de 5-8 GB de VRAM es un punto de partida razonable; para contextos largos, la cache KV crece de forma proporcional y conviene reservar mas.
- GPU recomendadas: cualquier GPU con soporte del kernel Marlin en vLLM 0.25.0; para produccion, A100 o H100 si se necesita throughput alto y contextos largos.
- GPU consumer: el modelo cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para contextos moderados; en 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) hay margen para contextos mas amplios.
- Opciones de despliegue: vLLM es la via verificada por el autor (`vllm serve Sultang116/Qwen3-4B-RTN-W4A16-PTQ-LSS`). No se documenta compatibilidad con llama.cpp, Ollama ni TGI, ya que el formato pack-quantized de compressed-tensors esta orientado a vLLM.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-RTN-W4A16-PTQ-LSS (este) | 4,02 mil millones | no disponible | int4 W4A16, compressed-tensors | 14,911 | Apache-2.0 |
| Qwen/Qwen3-4B (base bf16) | 4,02 mil millones | no disponible en esta ficha | bfloat16 | 13,645 | Apache-2.0 |
| Otras cuantizaciones de Qwen3-4B (GPTQ, AWQ) | 4,02 mil millones | no disponible | int4 / int8 | no disponible en la informacion proporcionada | Apache-2.0 |

El autor menciona en la model card que el estudio compara RTN, GPTQ y AWQ a 8 y 4 bits, pero no incluye en el repositorio los resultados de esas variantes, por lo que no es posible completar la comparativa con cifras.

## Limitaciones y advertencias

- Perdida de calidad medible: +9,27 % de perplejidad en WikiText-2 frente al base en bfloat16; el impacto en tareas concretas (razonamiento, codigo, matematicas) no se ha evaluado.
- RTN sin calibracion es la variante mas simple de PTQ; tecnicas como GPTQ o AWQ suelen reducir la degradacion, por lo que este checkpoint no representa el mejor resultado posible a 4 bits.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Sesgos: no documentados para este checkpoint; hereda los del modelo base Qwen3-4B, que el autor no analiza.
- Riesgo de alucinacion: no medido tras la cuantizacion; la degradacion de pesos puede ampliarlo en tareas de conocimiento factual.
- Idiomas y contexto: no documentados en la model card; deben consultarse en la del modelo base y verificarse empiricamente.
- Licencia: Apache-2.0, lo que permite uso comercial, pero al ser un derivado conviene conservar los avisos de licencia del modelo base.
- Compatibilidad limitada: el formato pack-quantized de compressed-tensors esta pensado para vLLM; no hay evidencia de que cargue en otros runtimes.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor
- Repositorio de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Repositorio de vLLM: https://github.com/vllm-project/vllm
