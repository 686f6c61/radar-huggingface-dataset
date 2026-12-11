# Sultang116/Qwen3-8B-GPTQ-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion GPTQ de solo pesos (weight-only) a 6 bits, con activaciones en 16 bits (bfloat16), generada con el objetivo de estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en tareas de simulacion social. El checkpoint forma parte de una rejilla controlada de experimentos (coleccion PTQ-LSS) que varia metodo (RTN, GPTQ, AWQ), ancho de bits (8, 6, 4, 3 y 2) y modelo base, manteniendo constante la receta, los datos de calibracion y las versiones de las herramientas.

El modelo hereda la arquitectura y capacidades del Qwen3-8B original: un transformer denso de aproximadamente 8.190 millones de parametros con ventana de contexto nativa de 32.768 tokens (extensible), soporte de modo de razonamiento con etiquetas think, tool calling y capacidades multilingues. La cuantizacion a 6 bits reduce el tamano del repositorio a unos 7,8 GB, lo que permite desplegarlo en GPUs de consumo con VRAM ajustada sin una perdida apreciable de calidad segun las metricas reportadas por el autor.

La relevancia de este checkpoint es doble: por un lado, ofrece una variante de 6 bits de Qwen3-8B que conserva practicamente intacta la perplejidad y el rendimiento en MMLU respecto al modelo en bfloat16; por otro, su proposito declarado es la investigacion (paper en revision), por lo que no esta ajustado ni evaluado para usos en produccion distintos de la simulacion social. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta 32.768 tokens nativos, extensible) |
| Tipos de cuantizacion | GPTQ weight-only W6A16: pesos int6, grupo de 128, simetrico; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del Qwen3-8B en bfloat16 (revision `b968826d9c46dd6066d109eabc6255188de91218`). La receta GPTQ emplea pesos enteros de 6 bits con estrategia de grupo (tamano 128), simetria y observador `memoryless_minmax`; las activaciones no se cuantizan y permanecen en bfloat16. Se excluye la capa `lm_head`, que se conserva en bfloat16. Los hiperparametros GPTQ son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), usando ventanas aleatorias de 2048 tokens conforme al cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la inferencia se valida con vLLM 0.25.0, que para este ancho de bits selecciona el kernel `HummingLinearKernel` (el kernel Marlin solo soporta 4 y 8 bits). El checkpoint incluye metadatos de construccion (`agent38_build.json`), la receta exacta (`recipe.yaml`) y huellas de integridad (`SHA256SUMS` y `ckpt_sha`).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B, incluido el modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: el modelo base esta entrenado para tareas de programacion y resolucion de problemas matematicos.
- Tool calling / function calling: soportado por el modelo base Qwen3.
- Razonamiento multi-paso y uso en agentes: el modelo base admite flujos de varios pasos, aunque el autor no lo evalua para estos fines.
- Capacidades multilingues: heredadas del modelo base; el autor no documenta la lista de idiomas del checkpoint cuantizado.
- Capacidades especiales: modo de pensamiento (etiquetas think) del Qwen3 original; no se documentan vision ni audio.
- Simulacion social: capacidad de interes para el estudio del autor (prediccion de respuestas a encuestas y efectos de tratamiento), aunque el checkpoint no esta ajustado para ello.

## Casos de uso

- Investigacion sobre cuantizacion: usar el checkpoint como celda de la rejilla PTQ-LSS para medir el impacto del ancho de bits en tareas de simulacion social frente al modelo en bfloat16.
- Simulacion social controlada: reproducir experimentos de prediccion de respuestas a encuestas y efectos de tratamiento con un modelo de 6 bits que conserva el 99,61 % de la recuperacion en MMLU.
- Despliegue con VRAM limitada: servir el modelo con vLLM en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) aprovechando que el repositorio ocupa unos 7,8 GB y las activaciones son bfloat16.
- Generacion de codigo asistida: integrar el modelo en un servidor vLLM compatible con la API de OpenAI para autocompletado y explicacion de codigo en entornos de desarrollo.
- Asistente conversacional multilingue: emplear el modelo base cuantizado para chatbots de atencion al cliente con contexto largo, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion comparativa de kernels: comparar el rendimiento de `HummingLinearKernel` frente a alternativas de 4 y 8 bits en vLLM para estudiar latencia y throughput en W6A16.
- Prototipado de agentes con tool calling: construir pipelines de agentes que invoquen funciones externas, verificando previamente que la cuantizacion no degrada el formato de llamada a herramientas.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,714 | -0,09 % | 0,7465 | 99,61 % |

Los datos proceden de la model card del autor: perplejidad de tokens sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens y precision MMLU 5-shot. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7,8 GB; con activaciones bfloat16 y cache KV para contexto largo, se recomienda un minimo de 16 GB de VRAM y 24 GB para contextos amplios.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para produccion; RTX 4090 (24 GB) o L40S (48 GB) para entornos de desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB puede requerir contextos reducidos.
- Opciones de despliegue: vLLM 0.25.0 es la opcion validada por el autor (kernel `HummingLinearKernel`); llama.cpp, Ollama y TGI no estan documentados para este formato compressed-tensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B W6A16) | 8,19 B | no disponible | GPTQ W6A16 | 0,7465 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19 B | 32.768 tokens (modelo base) | ninguna | 0,7494 | Apache-2.0 |
| Otras celdas PTQ-LSS (W8A16, W4A16, W3A16, W2A16) | 8,19 B | no disponible | GPTQ/AWQ/RTN | no disponible en esta ficha | Apache-2.0 |

La comparativa se limita al modelo base y a las demas celdas de la misma coleccion, ya que no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara como material para un paper en revision y no lo evalua para usos distintos de la simulacion social.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; la cuantizacion no elimina este riesgo y puede alterar ligeramente el comportamiento en tareas abiertas.
- Sesgos: no documentados por el autor; se heredan los sesgos del modelo base y de los datos de calibracion C4 en ingles.
- Limitaciones de idioma: la calibracion se realizo solo con datos en ingles, lo que puede afectar de forma desigual al rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza la idoneidad del checkpoint cuantizado para produccion.
- Compatibilidad de kernels: el formato W6A16 requiere vLLM 0.25.0 con `HummingLinearKernel`; otras herramientas (llama.cpp, Ollama, TGI) no estan soportadas de forma documentada.
- Integridad: verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint, especialmente en entornos de investigacion reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
