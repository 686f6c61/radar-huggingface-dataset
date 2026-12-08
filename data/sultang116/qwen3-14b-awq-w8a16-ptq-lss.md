# Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B, publicado por el usuario Sultang116. Se trata de una cuantizacion weight-only en 8 bits (W8A16) mediante AWQ, generada con llm-compressor 0.14.0.1 y almacenada en formato compressed-tensors. El modelo conserva las activaciones en bfloat16 y mantiene el `lm_head` sin cuantizar, de modo que la perdida de calidad medida sobre WikiText-2 es de solo +0,10 % de perplejidad respecto al modelo base en bfloat16 (8,652 frente a 8,643).

El objetivo declarado no es el despliegue general, sino la investigacion: el checkpoint forma parte de un estudio sobre como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulacion social, en concreto en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Por tanto, es un artefacto de investigacion, no un modelo afinado para produccion.

Con 14.768.307.200 parametros y un repositorio de 16,5 GB, hereda del Qwen3-14B la arquitectura transformer densa y la licencia Apache-2.0. Su interes practico inmediato es servir como sustituto casi identico del modelo base con menor huella de memoria de pesos, verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B); no se detalla en la model card |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8 simetricos, group size 128, observador memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16; formato pack-quantized de compressed-tensors |
| Idiomas soportados | no disponible (la calibracion uso C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized); compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La model card no describe la arquitectura interna del modelo base; lo que si detalla es el proceso de cuantizacion. Se aplico AWQ con pesos int8 simetricos agrupados de 128 en 128, observador memoryless_minmax, `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj). Las activaciones no se cuantizan y `lm_head` queda excluido de la cuantizacion.

La calibracion se realizo sobre C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. La model card documenta ademas un cambio en memoria durante la calibracion (`AWQModifier._run_samples` conserva solo `output[0]`, sin alterar los valores de retorno), registrado en `agent30_build.json`. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Se incluye una huella del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS` para verificar la integridad.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B base, aunque la model card no las enumera ni las evalua.
- Codigo y matematicas: no se documenta evaluacion especifica en este checkpoint.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la calibracion se hizo solo con datos en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia eficiente: compatible con vLLM 0.25.0 y kernel Marlin, lo que permite servir el modelo con pesos de 8 bits.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso principal declarado. El checkpoint sirve para medir como AWQ a 8 bits altera la prediccion de respuestas a encuestas y de efectos de tratamiento frente al modelo bfloat16, permitiendo comparar contra las variantes RTN y GPTQ a 8 y 4 bits del mismo estudio.
- Servicio de inferencia con vLLM: al cargarse con `vllm serve Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS`, reduce la memoria ocupada por pesos respecto al bfloat16 manteniendo una perplejidad practicamente identica (8,652 frente a 8,643), lo que lo hace util como sustituto directo en pipelines ya montados sobre Qwen3-14B.
- Reproducibilidad de experimentos: los hashes `ckpt_sha` y `SHA256SUMS` permiten verificar que el checkpoint usado en un experimento es exactamente el publicado, algo relevante en estudios comparativos de cuantizacion.
- Evaluacion de robustez de metricas: al tener una degradacion de perplejidad documentada y muy pequena, sirve como control para aislar el efecto de la cuantizacion de pesos frente a otros factores en tareas de generacion.
- Prototipado con restricciones de memoria: en entornos donde el bfloat16 de 14B no cabe comodamente, la version int8 permite mantener el modelo en una sola GPU con menos presion de memoria de pesos, a costa de que las activaciones sigan en bfloat16.
- Base para experimentos de cuantizacion adicional: el formato compressed-tensors y la receta publicada permiten reutilizar el pipeline (llm-compressor, C4, group size 128) para generar variantes comparables.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048) | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Qwen3-14B-AWQ-W8A16-PTQ-LSS | 8,652 | +0,10 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en int8 ocupan aproximadamente 14,8 GB (14.768.307.200 parametros a 8 bits), mas el `lm_head` en bfloat16 y las activaciones en bfloat16. En la practica, el repositorio completo pesa 16,5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con al menos 24 GB para servir con vLLM y margen para cache KV; el modelo se ha verificado con vLLM 0.25.0 y kernel Marlin.
- GPU de consumo: es plausible en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contexto moderado, ya que los pesos int8 dejan margen para cache KV; en GPUs de 16 GB no cabe sin reducciones adicionales. No se documentan medidas concretas en la model card.
- Opciones de despliegue: vLLM es la via soportada y verificada (`vllm serve`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Qwen3-14B-AWQ-W8A16-PTQ-LSS | 14,77 B | no disponible | AWQ W8A16 | 8,652 | Apache-2.0 |
| Qwen/Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna | 8,643 | Apache-2.0 |
| Otras variantes RTN/GPTQ del mismo estudio | 14,77 B | no disponible | 8 y 4 bits | no disponible | Apache-2.0 |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social, por lo que su uso en produccion no esta respaldado por evaluaciones.
- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base y calibrarse solo con C4 en ingles, los sesgos del Qwen3-14B original se mantienen.
- Riesgo de alucinacion: no evaluado en este checkpoint; la cuantizacion a 8 bits introduce una degradacion minima de perplejidad (+0,10 %), pero no se han medido efectos sobre tasas de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta y la calibracion es solo en ingles, lo que puede afectar de forma desigual a idiomas distintos del ingles.
- Restricciones de licencia: Apache-2.0, heredada del modelo base, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Trazabilidad: conviene verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos reproducibles, ya que el autor los publica con ese fin.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
