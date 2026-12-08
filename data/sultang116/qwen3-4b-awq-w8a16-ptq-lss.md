# Sultang116/Qwen3-4B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario Sultang116. La cuantizacion aplicada es AWQ (Activation-aware Weight Quantization) en modalidad weight-only W8A16: los pesos se almacenan en enteros de 8 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. El resultado es un modelo de aproximadamente 4.500 millones de parametros que ocupa 4,5 GB en disco, frente a los cerca de 8 GB del original en bfloat16.

El modelo no es un lanzamiento de proposito general, sino un artefacto de investigacion producido para medir como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos usados en simulacion social, en concreto en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. La model card es explicita al respecto: no esta ajustado ni evaluado para otros usos.

Su relevancia practica es doble. Por un lado, demuestra que una cuantizacion AWQ a 8 bits puede practicamente no degradar la perplejidad (aumento del 0,05 por ciento en WikiText-2 respecto al base en bfloat16), lo que lo convierte en un sustituto razonable del Qwen3-4B original cuando se busca reducir huella de memoria. Por otro, su integracion verificada con vLLM 0.25.0 y el kernel Marlin lo hace directamente desplegable en infraestructura de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-4B base, un transformer denso de la familia Qwen3. Sobre esa base no se ha realizado ningun entrenamiento adicional: la unica transformacion es una cuantizacion post-entrenamiento AWQ de solo pesos. Los pesos se cuantizan a int8 con granularidad de grupo de 128 y esquema simetrico, con observer memoryless_minmax, y la capa lm_head se mantiene en bfloat16 para preservar la calidad de la distribucion de salida.

La calibracion se realizo con datos C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Se aplicaron los mapeos de smoothing por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), con duo_scaling activado y n_grid de 20. Durante la calibracion se aplico un cambio solo en memoria en AWQModifier._run_samples (conservar unicamente output[0]) que no altera los valores de retorno, documentado en agent30_build.json. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la carga se verifico con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: al conservar intacta la arquitectura y los pesos cuantizados del Qwen3-4B, mantiene las capacidades del base, si bien no se han evaluado de forma independiente en este checkpoint.
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas en la model card.
- Tool calling y function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso y agentes: no documentado; el modelo base Qwen3 soporta modos de razonamiento con etiquetas think, pero este checkpoint no lo especifica.
- Capacidades multilingues: no documentadas; la calibracion AWQ se hizo solo con datos en ingles.
- Capacidades especiales (vision, audio): no disponibles.
- Inferencia eficiente: soporte verificado en vLLM con kernel Marlin, lo que habilita despliegue con pesos int8.

## Casos de uso

- Investigacion en cuantizacion: el proposito declarado del checkpoint es medir el impacto de PTQ (RTN, GPTQ, AWQ a 8 y 4 bits) en tareas de simulacion social, como prediccion de respuestas a encuestas y de efectos de tratamiento, comparando con el base en bfloat16. Es su uso principal y el unico evaluado.
- Simulacion social con presupuesto de memoria reducido: al ocupar 4,5 GB en lugar de 8 GB, permite ejecutar experimentos de simulacion con mas instancias en paralelo o en GPUs con menos VRAM.
- Sustituto ligero del Qwen3-4B en prototipos: para tareas de generacion de texto donde el aumento de perplejidad del 0,05 por ciento sea aceptable, sirve como reemplazo directo reduciendo la huella de memoria a la mitad.
- Despliegue en vLLM: se puede servir con `vllm serve Sultang116/Qwen3-4B-AWQ-W8A16-PTQ-LSS` y usar el kernel Marlin para acelerar la inferencia de pesos int8.
- Reproducibilidad de estudios: la model card incluye huella ckpt_sha y hashes SHA-256 por fichero, lo que facilita replicar experimentos y verificar la integridad del checkpoint.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como punto de referencia AWQ W8A16 frente a variantes RTN o GPTQ del mismo modelo base en estudios academicos.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Aumento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Este modelo (AWQ W8A16) | 13,652 | +0,05 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser W8A16, los pesos ocupan aproximadamente 4,5 GB; con activaciones en bfloat16 y cache KV, el consumo realista se situa en torno a 6-8 GB para contextos moderados, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contextos cortos; A100, H100, L40S o RTX 4090 para mayor throughput y contextos largos.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs con 8 GB o mas, siempre que el contexto no sea muy extenso.
- Opciones de despliegue: vLLM 0.25.0 verificado con kernel Marlin (metodo recomendado); otros motores compatibles con compressed-tensors no estan verificados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; el uso del kernel Marlin sugiere aceleracion frente a kernels genericos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-AWQ-W8A16-PTQ-LSS (este) | 4,02 B | no disponible | AWQ W8A16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible | bfloat16 | Apache-2.0 | Hugging Face |
| Otras variantes AWQ de Qwen3-4B | 4,02 B | no disponible | AWQ W4A16 / W8A16 | Apache-2.0 | Hugging Face (no verificado) |

La comparativa se limita al modelo base y a variantes de cuantizacion del mismo modelo, ya que no se dispone de datos de rendimiento en tareas que permitan una comparacion sustantiva con alternativas de otros fabricantes. La ventaja principal de este checkpoint frente al base es la reduccion de memoria (4,5 GB frente a ~8 GB) con un coste de perplejidad minimo (+0,05 por ciento).

## Limitaciones y advertencias

- Checkpoint de investigacion: no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion para otras tareas no esta respaldado por evaluaciones.
- Calibracion solo en ingles: los datos de calibracion AWQ son C4 en ingles, lo que puede degradar el rendimiento en otros idiomas respecto al base.
- Sesgos heredados: al no reentrenarse, conserva los sesgos del Qwen3-4B original, no documentados en esta model card.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion no lo corrige y podria amplificarlo ligeramente en casos limite.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones originales de Qwen3-4B.
- Integridad: la model card documenta un cambio solo en memoria durante la calibracion (AWQModifier._run_samples); aunque se afirma que no altera los valores de retorno, es un detalle a tener en cuenta al replicar el proceso.
- Sin datos de benchmarks de tareas: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas, por lo que la calidad en tareas concretas no esta cuantificada.
- Sin descargas ni likes: el repositorio es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
