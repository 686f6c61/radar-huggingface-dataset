# Sultang116/Qwen3-8B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116 como artefacto de un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. No es un modelo nuevo: es una derivacion cuantizada del Qwen3-8B original (Apache-2.0), que conserva la arquitectura y los pesos entrenados por Alibaba Qwen y solo reduce la precision de los pesos de 16 a 8 bits enteros.

La cuantizacion aplicada es AWQ de solo pesos (W8A16): los pesos se almacenan como enteros de 8 bits con tamano de grupo 128 y escala simetrica, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se mantiene en bfloat16. El resultado es un repositorio de 9,6 GB y 8.190.735.360 parametros, cargable directamente en vLLM 0.25.0 mediante el formato compressed-tensors.

Su relevancia es doble: por un lado sirve como ejemplo reproducible de un pipeline de cuantizacion AWQ con receta y metadatos publicos; por otro, su proposito declarado es medir como la PTQ de 8 y 4 bits altera el comportamiento de LLM en tareas de simulacion social (respuestas a encuestas y prediccion de efectos de tratamiento), no el uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | No disponibles (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura del Qwen3-8B base (revision `b968826d9c46dd6066d109eabc6255188de91218`); la model card no describe la arquitectura interna, por lo que los detalles de atencion, normalizacion o modo thinking deben consultarse en la documentacion del modelo original. Lo relevante aqui es el proceso de cuantizacion: se aplico AWQ con `duo_scaling: true` y `n_grid: 20`, usando los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`.

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (`en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`), registrado en `agent30_build.json`. Las herramientas usadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0. No hubo entrenamiento adicional ni ajuste fino: es puramente una transformacion de pesos.

## Capacidades

- Generacion de texto y razonamiento: conserva las capacidades del Qwen3-8B base, incluido su modo de razonamiento con etiquetas think, aunque la model card no las evalua.
- Codigo y matematicas: no evaluadas especificamente en este checkpoint; se esperan las del modelo base.
- Tool calling y function calling: no documentado en la model card; depende de las capacidades del Qwen3-8B original.
- Agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Multilingue: no documentado; la calibracion se hizo solo con texto en ingles.
- Capacidad especial declarada: servir como checkpoint de investigacion para estudiar el efecto de la PTQ en simulacion social (encuestas y efectos de tratamiento).

## Casos de uso

- Estudio de robustez de la cuantizacion: usar este checkpoint junto al Qwen3-8B en bf16 para medir la degradacion en perplejidad y MMLU, y extrapolar el metodo a otros modelos.
- Simulacion social controlada: replicar experimentos de respuesta a encuestas y prediccion de efectos de tratamiento comparando el modelo cuantizado con el base, que es el proposito declarado del autor.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` para reducir huella de memoria frente al bf16 en entornos donde la precision de 8 bits es suficiente.
- Baseline en pipelines de evaluacion: integrarlo como referencia cuantizada en suites que comparen RTN, GPTQ y AWQ a 8 y 4 bits.
- Pruebas de integracion con compressed-tensors: validar que stacks de inferencia (vLLM 0.25.0 o superior) cargan correctamente checkpoints `pack-quantized`.
- Docencia y formacion: ilustrar un flujo completo de cuantizacion AWQ con receta, metadatos de build y hashes de integridad publicos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Perplejidad (token) | Incremento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo | 9,731 | +0,09% | 0,7492 | 99,97% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,6 GB en disco; en vLLM con pesos int8 y cache KV en bfloat16 se necesita aproximadamente 10-12 GB de VRAM para contexto moderado, y mas para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para una sola instancia.
- GPU de consumo: cabe en tarjetas de 16 GB o mas con contexto limitado; en 12 GB puede requerir reducir el contexto o el numero de secuencias concurrentes.
- Opciones de despliegue: vLLM (verificado con 0.25.0); el formato compressed-tensors es el soportado nativamente por vLLM. No se documenta soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-AWQ-W8A16-PTQ-LSS | 8,19 B | no disponible | AWQ W8A16 int8 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones AWQ/GPTQ de Qwen3-8B | 8,19 B | no disponible | AWQ/GPTQ 4 u 8 bits | Apache-2.0 | Hugging Face (multiples autores) |

La comparativa cuantitativa frente a otras cuantizaciones de Qwen3-8B no esta disponible en la informacion proporcionada; el autor solo compara con el modelo base en bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion.
- Calibracion solo en ingles: el conjunto de calibracion es C4 en ingles, lo que puede sesgar el comportamiento en otros idiomas.
- Sesgos: hereda los sesgos del Qwen3-8B original; la cuantizacion no los corrige y puede alterarlos de forma no medida.
- Riesgo de alucinacion: no evaluado en este checkpoint; se mantiene el riesgo del modelo base.
- Perdida de precision: aunque el incremento de perplejidad es del 0,09% y la recuperacion MMLU del 99,97%, estas metricas no cubren generacion larga, tool calling ni tareas de agente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia y los terminos del Qwen3-8B original.
- Integridad: el autor publica `SHA256SUMS` y un `ckpt_sha`; verificar los hashes antes de desplegar.
- Soporte limitado: solo verificado en vLLM 0.25.0; otros runtimes no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
