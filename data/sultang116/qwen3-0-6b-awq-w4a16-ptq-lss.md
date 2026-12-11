# Sultang116/Qwen3-0.6B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-0.6B, desarrollado por el usuario Sultang116. Se trata de una cuantización de solo pesos en 4 bits (W4A16) mediante el método AWQ, generada con la herramienta llm-compressor 0.14.0.1 y almacenada en formato compressed-tensors. El objetivo declarado no es ofrecer un modelo de propósito general optimizado, sino servir como una celda dentro de un grid experimental controlado que estudia cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de modelos usados en simulación social.

El modelo hereda la arquitectura y capacidades del Qwen3-0.6B original (596.049.920 parámetros reales según safetensors) y la licencia Apache-2.0. Su relevancia es fundamentalmente metodológica: forma parte de la colección PTQ-LSS, en la que todos los checkpoints comparten receta de calibración, datos y versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el ancho de bits y el modelo base. Esto permite aislar el efecto de la cuantización como variable independiente.

El checkpoint está pensado para investigación y no ha sido ajustado ni evaluado para otros usos. Su calidad se reporta mediante perplejidad de tokens en WikiText-2, con un incremento del +18,61 % respecto al modelo base en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ W4A16: pesos int4 simetricos, group size 128, activaciones bfloat16 |
| Idiomas soportados | No disponible (datos de calibracion en ingles C4) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantización de solo pesos (weight-only) del Qwen3-0.6B en su revision `c1899de289a04d12100db370d81485cdf75e47ca`. Los pesos se almacenan como enteros de 4 bits con estrategia de grupo (group size 128) y simetria, usando un observer `memoryless_minmax`. Las activaciones permanecen en bfloat16, y la capa `lm_head` queda excluida de la cuantizacion y se mantiene en bfloat16. El formato de almacenamiento es `pack-quantized` de compressed-tensors.

La receta AWQ emplea `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`. Los datos de calibracion son C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria (`AWQModifier._run_samples` conserva unicamente `output[0]`), registrado en `agent30_build.json`. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-0.6B.
- Soporte de etiquetas think, segun las capacidades del Qwen3 original (no verificado especificamente en este checkpoint).
- Generacion de codigo y matematicas basicas propias de un modelo de 0,6 mil millones de parametros.
- Capacidades multilingues del modelo base (no documentadas en esta ficha).
- Inferencia optimizada mediante vLLM con kernel Marlin para pesos int4.
- Uso como unidad experimental en estudios de cuantizacion: permite comparar el efecto de AWQ W4A16 frente a bf16 y otras recetas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente especificas para este checkpoint.

## Casos de uso

- Estudio de cuantizacion controlada: usar este checkpoint como celda del grid PTQ-LSS para medir el impacto de AWQ 4 bits frente a RTN, GPTQ y bf16 en tareas de simulacion social, manteniendo constantes calibracion y herramientas.
- Prediccion de respuestas a encuestas: emplear el modelo en tareas de survey-response dentro de simulaciones sociales, que es el proposito declarado del checkpoint, comparando su comportamiento con el del modelo base.
- Estimacion de efectos de tratamiento: aplicar el modelo en experimentos de treatment-effect prediction en entornos simulados, donde la cuantizacion se trata como variable independiente.
- Validacion de pipelines de cuantizacion: servir el modelo con `vllm serve` para comprobar que la receta AWQ y el formato compressed-tensors cargan correctamente con el kernel Marlin en vLLM 0.25.0.
- Prototipado de bajo coste en GPU de consumo: al ocupar aproximadamente 0,5 GB en disco, el checkpoint permite ejecutar inferencia en GPUs modestas para pruebas de integracion y demos.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante el fingerprint `ckpt_sha` y los hashes de `SHA256SUMS` antes de incorporarlo a un estudio.
- Generacion de texto ligera en ingles: usar el modelo para tareas de continuacion de texto en ingles, idioma de los datos de calibracion, en entornos con recursos limitados.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20.950 | — |
| Este modelo (AWQ W4A16) | 24.848 | +18,61 % |

La perplejidad se mide en ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB para los pesos int4, mas la memoria de activaciones y cache KV en bfloat16; el consumo total depende de la longitud de contexto y del batch.
- GPU recomendadas: cualquier GPU compatible con vLLM 0.25.0 y kernel Marlin; se ha verificado la carga y generacion con esa version.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo (0,5 GB de repo), es apto para GPUs de gama media y baja con suficiente VRAM para el contexto elegido.
- Opciones de despliegue: vLLM es la opcion documentada (`vllm serve` o `LLM(model=...)`). No se documentan otras opciones como llama.cpp, Ollama o TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B AWQ W4A16) | 596.049.920 | No disponible | AWQ W4A16, int4 grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-0.6B (bf16) | 0,6 B | No disponible | Ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (RTN, GPTQ, 8 y 4 bits) | Segun modelo base | No disponible | RTN / GPTQ / AWQ | Apache-2.0 | Hugging Face |

La comparacion mas directa es con el modelo base bf16, del que este checkpoint es derivado y frente al que se reporta un incremento de perplejidad del +18,61 %. No se dispone de datos de rendimiento frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion AWQ W4A16 degrada la calidad: la perplejidad en WikiText-2 sube de 20.950 a 24.848 (+18,61 %), lo que puede afectar a tareas sensibles a la precision.
- Es un checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Los datos de calibracion son exclusivamente en ingles (C4), por lo que el comportamiento en otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion y sesgos inherentes al modelo base Qwen3-0.6B, no evaluados en esta ficha.
- No se documenta soporte de tool calling, agentes ni modo thinking verificado para este checkpoint.
- El formato compressed-tensors `pack-quantized` esta pensado para vLLM; otras herramientas de inferencia pueden no cargarlo directamente.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y debe respetarse la atribucion correspondiente.
- La fecha de creacion del repositorio (2026-12-08) y el bajo numero de descargas (35) sugieren un uso muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
