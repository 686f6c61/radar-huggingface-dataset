# Sultang116/Qwen3-1.7B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-1.7B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-1.7B, el modelo denso de 1.720.574.976 parametros publicado por Alibaba Qwen. Lo desarrolla el usuario Sultang116 como parte de un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. No es un modelo nuevo ni afinado: es una version con pesos de 8 bits del modelo base, pensada para medir como la cuantizacion altera tareas de prediccion de respuestas a encuestas y efectos de tratamiento.

La relevancia practica esta en que demuestra una ruta de cuantizacion reproducible con una degradacion de perplejidad muy baja (+0,19% en WikiText-2 frente al modelo en bfloat16) y compatible con vLLM mediante el kernel Marlin. Para quien quiera desplegar Qwen3-1.7B con menos memoria sin reentrenar, es una opcion documentada con receta, metadatos de build y hashes de integridad.

Conviene subrayar que se trata de un checkpoint de investigacion: el autor lo publica para su estudio de PTQ y advierte de que no esta ajustado ni evaluado para otros usos. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B); pesos cuantizados con compressed-tensors |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors pack-quantized; libreria vllm |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-1.7B original (transformer denso con atencion y capas feed-forward estandar, sin mezcla de expertos). La unica transformacion es la cuantizacion de pesos: AWQ con 8 bits por peso, agrupacion de 128 elementos, esquema simetrico y observer memoryless_minmax. Las activaciones permanecen en bfloat16 (esquema A16) y la capa lm_head se mantiene en bfloat16 para preservar la calidad del vocabulario de salida. El almacenamiento usa el formato pack-quantized de compressed-tensors.

El proceso de calibracion uso 128 secuencias de 2048 tokens extraidas de C4 en ingles (ventanas aleatorias de 2048 tokens, siguiendo el cargador de C4 del paper de GPTQ). Se aplicaron los mapeos de suavizado por defecto de AWQ (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), con duo_scaling activado y n_grid de 20. Durante la calibracion se aplico un cambio en memoria en AWQModifier._run_samples que conserva solo output[0], documentado en agent30_build.json. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifico carga y generacion con vLLM 0.25.0 usando el kernel Marlin. No hubo RLHF ni DPO: es una cuantizacion pura del checkpoint base en la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo denso de 1,7 mil millones de parametros.
- Generacion de codigo, limitada por el tamano del modelo.
- Soporte de tool calling y function calling heredado de Qwen3 (no verificado de forma independiente en este checkpoint cuantizado).
- Capacidades multilingues heredadas del modelo base (no documentadas en esta ficha).
- Modo thinking heredado de Qwen3, con etiquetas think en la generacion (no verificado en esta version cuantizada).
- Inferencia eficiente en vLLM con kernel Marlin para los pesos int8.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el proposito declarado del checkpoint es medir como AWQ W8A16 altera tareas de simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento) frente al modelo en bfloat16, usando la misma receta y datos de calibracion.
- Simulacion social de agentes: desplegar varios agentes LLM concurrentes en un experimento de encuestas sinteticas, donde el menor consumo de memoria del checkpoint int8 permite mas instancias por GPU.
- Servicio de generacion de texto en vLLM: arrancar con `vllm serve` para tareas de completado general con un modelo de 1,7B cuantizado, aprovechando el kernel Marlin y la baja degradacion de perplejidad (+0,19%).
- Prototipado de pipelines de razonamiento y codigo: usar el checkpoint como sustituto ligero del base en entornos de desarrollo con VRAM limitada antes de pasar a produccion con el modelo completo.
- Evaluacion comparativa de tecnicas PTQ: servir como referencia AWQ W8A16 junto a variantes RTN y GPTQ en 4 y 8 bits, todas derivadas del mismo base, para analisis controlados de calidad.
- Docencia y experimentacion academica: reproducir el estudio con la receta (`recipe.yaml`) y los metadatos de build (`agent30_build.json`) publicados, verificando integridad mediante `SHA256SUMS` y `ckpt_sha`.
- Inferencia en hardware modesto: desplegar en GPUs de consumo con suficiente VRAM para pesos int8 de ~1,7 GB mas overhead de activaciones y KV cache.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (AWQ W8A16) | 16,728 | +0,19% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 1,7 GB en int8 (frente a ~3,4 GB en bfloat16), mas overhead de activaciones bfloat16, KV cache y buffers de vLLM.
- VRAM practica recomendada: 8 GB o mas para contexto moderado y batch pequeno; 16 GB o mas para contextos largos o mayor concurrencia.
- GPU recomendadas: A100, H100, L40S y RTX 4090 para produccion; tambien cabe en GPUs de consumo con 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) para inferencia ligera.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); llama.cpp, Ollama y TGI no estan verificados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; el kernel Marlin aporta aceleracion de matmul int8 en GPUs Ampere y posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-AWQ-W8A16-PTQ-LSS | 1,72B | no disponible | AWQ W8A16 (int8) | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (base bf16) | 1,72B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras variantes PTQ de Qwen3-1.7B (RTN, GPTQ 4/8 bits) | 1,72B | no disponible | RTN/GPTQ | Apache-2.0 | segun el estudio del autor |

La comparativa se limita al modelo base y a las variantes del mismo estudio, porque la informacion proporcionada no incluye resultados de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de su estudio de PTQ en simulacion social.
- Degradacion por cuantizacion: aunque la perplejidad sube solo un 0,19%, no se han medido tareas aguas abajo; el impacto en razonamiento, codigo o tool calling no esta cuantificado.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede degradarse mas que en ingles.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; la cuantizacion puede amplificarlo en tareas de conocimiento factual.
- Sesgos: no documentados en esta ficha; se heredan los del modelo base Qwen3-1.7B.
- Dependencia de toolchain: requiere compressed-tensors 0.19.0 y vLLM 0.25.0 (kernel Marlin); otros runners no estan verificados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; conviene validar en el caso de uso concreto.
- Cambio en memoria durante la calibracion (AWQModifier._run_samples) documentado por el autor; la reproducibilidad exacta depende de la version de llm-compressor.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
