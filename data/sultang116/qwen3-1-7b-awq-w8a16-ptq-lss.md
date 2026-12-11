# Sultang116/Qwen3-1.7B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-1.7B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. No se trata de un modelo entrenado desde cero, sino de una derivacion post-training quantization (PTQ) del modelo base de Alibaba Qwen, en la que se han aplicado pesos de 8 bits mediante la tecnica AWQ (Activation-aware Weight Quantization) manteniendo las activaciones en bfloat16 (esquema W8A16). El resultado es un modelo de aproximadamente 1.720 millones de parametros que ocupa 2,1 GB en el repositorio, frente al peso mayor del checkpoint original en bfloat16.

La finalidad declarada del checkpoint es puramente de investigacion: forma parte de una rejilla controlada de experimentos (coleccion PTQ-LSS) disenada para medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos LLM empleados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo, el numero de bits y el modelo base.

El checkpoint es relevante ahora porque demuestra que una cuantizacion AWQ W8A16 bien ejecutada sobre Qwen3-1.7B conserva practicamente intacta la calidad del modelo original: la perplejidad en WikiText-2 pasa de 16,696 a 16,728, un incremento de solo el 0,19 %. Esta fidelidad, junto con el formato compressed-tensors compatible con vLLM y el kernel Marlin, lo hace util como referencia metodologica para quien quiera desplegar Qwen3-1.7B con menor huella de memoria sin renunciar a la calidad del bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); pesos cuantizados con AWQ W8A16 |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Pesos int8 group-wise (group size 128, simetrico, observer memoryless_minmax); activaciones bfloat16 (weight-only A16); lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B; esta ficha no dispone de detalles adicionales sobre la arquitectura interna del modelo base (numero de capas, dimension de atencion, tipo de atencion, etc.). Sobre esa base no se ha realizado ningun entrenamiento nuevo: el checkpoint es el resultado de aplicar cuantizacion post-entrenamiento AWQ sobre los pesos en bfloat16 del modelo base, en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.

La receta de cuantizacion esta documentada con detalle. Se empleo AWQ con pesos int8 agrupados (group size 128, simetrico, observer memoryless_minmax), activaciones sin cuantizar en bfloat16, `lm_head` excluido y mantenido en bfloat16, y ajustes AWQ `duo_scaling: true` y `n_grid: 20` con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj). Los datos de calibracion fueron C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria (`AWQModifier._run_samples` conserva unicamente `output[0]`, sin alterar los valores de retorno), registrado en `agent30_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas: capacidades del modelo base, no reevaluadas en este checkpoint.
- Generacion de codigo: capacidad del modelo base, no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la calibracion se realizo solo con datos en ingles.
- Modo thinking: no documentado en la informacion proporcionada.
- Vision o audio: no disponibles (el modelo base es solo texto).
- Inferencia eficiente en vLLM con kernel Marlin para pesos int8.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el proposito declarado del checkpoint es servir como una celda de una rejilla experimental controlada para medir el efecto de AWQ W8A16 sobre el comportamiento del modelo en tareas de simulacion social, comparandolo con el modelo base en bfloat16 y con variantes RTN y GPTQ a 8 y 4 bits.
- Prediccion de respuestas a encuestas: el checkpoint se diseno para experimentos de simulacion social en los que el LLM predice respuestas de encuesta; su bajo incremento de perplejidad (+0,19 %) lo hace adecuado como sustituto del bfloat16 en estas pruebas.
- Prediccion de efectos de tratamiento: dentro de la misma linea de investigacion, se emplea para estimar efectos de tratamiento en escenarios simulados, donde la fidelidad respecto al modelo original es critica para la validez del estudio.
- Despliegue con restricciones de memoria: al ocupar 2,1 GB y requerir solo pesos int8 con activaciones bfloat16, permite servir Qwen3-1.7B en GPUs con menos VRAM que el checkpoint original, manteniendo una calidad casi identica.
- Referencia metodologica reproducible: la model card incluye receta (`recipe.yaml`), metadatos de construccion (`agent30_build.json`), huella del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero, lo que permite reproducir o auditar el proceso de cuantizacion.
- Integracion en pipelines de evaluacion con vLLM: el checkpoint se carga directamente con `vllm serve` o la API `LLM` de vLLM 0.25.0, lo que facilita incorporarlo a baterias de evaluacion automatizadas que comparen variantes cuantizadas.

## Benchmarks y rendimiento

La model card solo reporta perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (AWQ W8A16) | 16,728 | +0,19 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para los pesos int8, mas el espacio de activaciones y cache KV en bfloat16; el consumo total dependera de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU compatible con el kernel Marlin de vLLM 0.25.0; el checkpoint fue verificado con esa version.
- Compatibilidad con GPU de consumo: el tamano de pesos (2,1 GB) permite en principio ejecutarlo en GPUs de consumo con suficiente VRAM, aunque la informacion proporcionada no confirma pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: vLLM (verificado, con kernel Marlin); no se documentan otros backends como llama.cpp, Ollama o TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B-AWQ-W8A16-PTQ-LSS) | 1,72 B | no disponible | AWQ W8A16, int8 group 128 | Apache-2.0 | Hugging Face, formato compressed-tensors para vLLM |
| Qwen/Qwen3-1.7B (base bf16) | 1,72 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS (RTN / GPTQ, 8 y 4 bits) | 1,72 B | no disponible | RTN o GPTQ, 8/4 bits | Apache-2.0 | Hugging Face (coleccion PTQ-LSS) |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoria mas alla de la perplejidad reportada frente al modelo base.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion generalista no esta validado.
- Calibracion solo en ingles: los datos de calibracion son C4 en ingles (128 secuencias de 2048 tokens), lo que puede afectar de forma desigual al rendimiento en otros idiomas.
- Riesgo de alucinacion: heredado del modelo base Qwen3-1.7B; no se han realizado evaluaciones especificas de fidelidad factual en este checkpoint.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; los sesgos del modelo base se mantienen.
- Perdida de calidad por cuantizacion: aunque el incremento de perplejidad es pequeno (+0,19 %), la cuantizacion int8 puede degradar tareas especificas de forma no capturada por la perplejidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3-1.7B; conviene revisar la licencia original.
- Soporte de backend limitado: el formato compressed-tensors `pack-quantized` esta pensado para vLLM; otros motores de inferencia pueden no cargarlo directamente.
- Fecha de creacion inusual en los metadatos (2026-12-08) y muy pocas descargas (29) y likes (0): senales de que el checkpoint es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
