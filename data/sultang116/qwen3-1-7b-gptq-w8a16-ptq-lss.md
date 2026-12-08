# Sultang116/Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS es una version cuantizada del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de un checkpoint de investigacion creado para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje empleados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. No es un modelo afinado ni optimizado para uso general, sino una variante derivada que conserva las capacidades del modelo base.

La cuantizacion aplicada es GPTQ de solo pesos en 8 bits (W8A16): los pesos se almacenan como enteros de 8 bits con grupo de tamano 128 y simetria, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` queda excluida de la cuantizacion en bfloat16. El resultado ocupa 2,1 GB en el repositorio, frente a los aproximadamente 3,4 GB del modelo base en bfloat16, con un incremento de perplejidad de solo +0,07% en WikiText-2.

El modelo hereda la arquitectura y el contexto de Qwen3-1.7B y se distribuye bajo licencia Apache-2.0. Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para medir el impacto de la cuantizacion en tareas de simulacion social, con huellas SHA-256 por fichero y una receta de cuantizacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W8A16 (pesos int8, activaciones bfloat16), grupo 128, simetrica, observer memoryless_minmax |
| Idiomas soportados | No disponible (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), por lo que su arquitectura subyacente es la del transformer decoder-only de Qwen3 en su variante de 1.700 millones de parametros. No se ha reentrenado ni afinado: la unica transformacion es la cuantizacion de pesos GPTQ. La receta empleada esta documentada en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`.

La cuantizacion se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con los siguientes ajustes GPTQ: `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, grupo de tamano 128, simetria activada y observer `memoryless_minmax`. Los datos de calibracion proceden de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. La capa `lm_head` se excluyo de la cuantizacion y se mantiene en bfloat16. El checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-1.7B, incluido su modo de razonamiento con etiquetas think.
- Codigo y matematicas: soporta generacion de codigo y resolucion de problemas matematicos en la medida en que lo hace el modelo base.
- Soporte multilingue: no documentado de forma especifica para esta variante; depende del modelo base.
- Tool calling y function calling: no documentado en la model card de esta variante.
- Razonamiento multi-paso y agentes: no documentado en la model card de esta variante.
- Capacidades especiales (vision, audio): no disponibles.
- Inferencia cuantizada eficiente: compatible con vLLM y el kernel Marlin, lo que reduce el uso de memoria de pesos.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como PTQ (RTN, GPTQ, AWQ a 8 y 4 bits) altera tareas de prediccion de respuestas a encuestas y de efectos de tratamiento frente al modelo base en bfloat16. Se usaria como una de las condiciones experimentales del estudio.
- Reproducibilidad de experimentos: gracias a la huella `ckpt_sha` y a los hashes SHA-256 por fichero, sirve para replicar resultados de investigacion sobre cuantizacion con trazabilidad completa.
- Referencia de linea base cuantizada: util como punto de comparacion W8A16 frente a variantes W4A16 o RTN en estudios academicos de degradacion por cuantizacion.
- Despliegue de bajo coste en investigacion: con 2,1 GB de pesos, permite ejecutar el modelo en GPUs de consumo para experimentos de laboratorio donde el rendimiento absoluto no es critico.
- Evaluacion de perplejidad y metricas de calidad: su PPL medida en WikiText-2 (16,707) permite comparar recetas de cuantizacion sobre un mismo modelo base.
- Prototipado de pipelines vLLM: al cargarse con vLLM 0.25.0 y kernel Marlin, sirve para validar flujos de servicio con pesos cuantizados antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS | 16,707 | +0,07% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perplejidad de tokens en WikiText-2 raw con ventanas no solapadas de 2048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB solo para pesos en int8; con overhead de activaciones en bfloat16 y cache KV, el consumo tipico se situa en torno a 3-4 GB para contextos moderados (estimacion, no reportada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el kernel Marlin esta verificado en vLLM 0.25.0.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: vLLM 0.25.0 (verificado, con kernel Marlin); `vllm serve Sultang116/Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS`. Otros motores no estan verificados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS | 1,72 B | GPTQ W8A16 | 16,707 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | Ninguna | 16,696 | Apache-2.0 | Hugging Face |
| Otras variantes PTQ del estudio (RTN, AWQ a 8 y 4 bits) | 1,72 B | RTN/AWQ | No disponible | Apache-2.0 (presumible) | No disponible |

La comparativa directa con otras variantes cuantizadas del mismo modelo base no esta disponible en la informacion proporcionada; el autor menciona RTN y AWQ a 8 y 4 bits como parte del estudio, pero no publica sus cifras en esta model card.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigacion: no esta afinado ni evaluado para usos distintos de la simulacion social; su uso en produccion no esta respaldado por el autor.
- Sesgos: no documentados de forma especifica; hereda los sesgos del modelo base Qwen3-1.7B y de los datos de calibracion C4 en ingles.
- Riesgo de alucinacion: no evaluado en esta variante; se asume el del modelo base, con el incremento minimo de perplejidad observado (+0,07%).
- Limitaciones de idioma: la calibracion se hizo con C4 en ingles, lo que puede afectar de forma desigual al rendimiento en otros idiomas; no se documentan los idiomas soportados.
- Contexto: la longitud de contexto no se especifica en la model card; debe consultarse la del modelo base Qwen3-1.7B.
- Licencia: Apache-2.0, heredada de Qwen/Qwen3-1.7B; permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Compatibilidad: verificado solo con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia no estan validados.
- Trazabilidad: la integridad depende de verificar `ckpt_sha` y los hashes de `SHA256SUMS` antes de usar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
