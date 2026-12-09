# Sultang116/Llama-3.1-70B-Instruct-GPTQ-W4A16-PTQ-LSS

## Resumen

Este repositorio contiene un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento de solo pesos (weight-only) en formato GPTQ W4A16: los pesos se almacenan en enteros de 4 bits con grupo de tamano 128, mientras que las activaciones permanecen en bfloat16 de 16 bits. El objetivo declarado no es la distribucion general, sino servir como una celda dentro de un estudio controlado sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social.

El checkpoint forma parte de la coleccion PTQ-LSS, una rejilla de experimentos donde la cuantizacion se trata como variable independiente. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, los mismos datos de calibracion y las mismas versiones de herramientas, variando unicamente el metodo (RTN, GPTQ o AWQ), el numero de bits y el modelo base. Esto permite comparaciones controladas entre metodos de cuantizacion.

Es relevante para desarrolladores e investigadores porque documenta de forma exhaustiva la receta de cuantizacion, las herramientas empleadas y una metrica de calidad (perplejidad) frente al modelo original, ademas de incluir huellas de integridad para verificar los ficheros. No obstante, es un artefacto de investigacion, no un modelo afinado ni evaluado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado con GPTQ W4A16 |
| Parametros totales | 11.193.820.256 segun safetensors del repo (el modelo base declara 70B; el recuento del repo corresponde a los tensores empaquetados en 4 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card de este checkpoint no lo especifica) |
| Tipos de cuantizacion | GPTQ, pesos int4 con grupo de tamano 128, simetrico, observer memoryless_minmax; activaciones en bfloat16 (A16); lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized; libreria vllm |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 70B Instruct, un transformer decoder-only de Meta. Este checkpoint no reentrena el modelo: aplica cuantizacion GPTQ de solo pesos sobre la revision 1605565b47bb9346c5515c34102e054115b4f98b del modelo base en bfloat16. La configuracion GPTQ emplea actorder estatico, block_size de 128 y dampening_frac de 0.01, con observer memoryless_minmax y cuantizacion simetrica por grupos de 128 elementos. La capa lm_head queda fuera de la cuantizacion y se conserva en bfloat16.

La calibracion se realizo con datos C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), usando 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. No se documenta ningun proceso de RLHF o DPO adicional en este repositorio; las capacidades de instruccion provienen del modelo base.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.1 70B Instruct.
- Razonamiento y respuesta conversacional multi-turno, en la medida en que lo permite el modelo base.
- Generacion de codigo y matematicas, segun las capacidades del modelo original.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en este checkpoint).
- Capacidades multilingues del modelo base (la calibracion se hizo solo en ingles, lo que puede afectar la fidelidad de la cuantizacion en otros idiomas).
- No se documentan capacidades especiales adicionales (modo thinking, vision o audio) en la informacion disponible.

## Casos de uso

- Investigacion sobre cuantizacion: usar este checkpoint como una celda de la rejilla PTQ-LSS para medir el efecto de GPTQ W4A16 frente a RTN, AWQ y el modelo bfloat16 en tareas de simulacion social.
- Prediccion de respuestas a encuestas: el modelo se empleo en el estudio para tareas de respuesta a encuestas, comparando su comportamiento con el del modelo base sin cuantizar.
- Estimacion de efectos de tratamiento: dentro del estudio, sirve para predecir efectos de tratamiento en escenarios simulados y analizar como la cuantizacion altera esas predicciones.
- Reproducibilidad de experimentos: gracias a la huella ckpt_sha y a SHA256SUMS, permite verificar que los ficheros coinciden con los del estudio original antes de replicar resultados.
- Despliegue en vLLM para pruebas de inferencia a gran escala: la model card documenta su uso con pipeline parallelism (PP=2, Ray) en dos maquinas NVIDIA GB10.
- Evaluacion comparativa de kernels: al estar verificado con el kernel Marlin de vLLM 0.25.0, sirve para medir latencia y throughput de GPTQ W4A16 frente a otras variantes de cuantizacion en el mismo hardware.

## Benchmarks y rendimiento

La unica metrica de calidad publicada es la perplejidad de tokens sobre WikiText-2 raw test, con ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los papers de GPTQ y AWQ.

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3.778 | — |
| Este modelo (GPTQ W4A16) | 4.536 | +20,07% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 39,5 GB, por lo que los pesos en 4 bits caben en torno a 40 GB; a ello hay que sumar el espacio para la cache KV y el estado de activaciones en bfloat16.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. La model card documenta generacion con pipeline parallelism (PP=2, Ray) sobre dos NVIDIA GB10.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no aloja los pesos completos. Seria necesario repartir el modelo entre varias GPU o recurrir a otras variantes de cuantizacion mas agresivas.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0 y kernel Marlin), con soporte de pipeline parallelism. No se documenta compatibilidad con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo (GPTQ W4A16) | 70B (base) | no disponible | int4 grupo 128, activaciones bf16 | 4.536 | llama3.1 |
| Llama-3.1-70B-Instruct (bf16) | 70B | 128K (modelo base) | ninguna | 3.778 | llama3.1 |
| Otras celdas de la coleccion PTQ-LSS (RTN, AWQ, 8 y 4 bits) | 70B (base) | no disponible | RTN / AWQ, 8 y 4 bits | no disponible en esta ficha | llama3.1 |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: no esta afinado ni evaluado para usos distintos de la simulacion social, y la model card lo indica explicitamente.
- La cuantizacion degrada la calidad: la perplejidad aumenta un 20,07% frente al modelo bfloat16, lo que puede traducirse en mayor tasa de errores y alucinaciones en tareas sensibles.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede desviarse mas respecto al modelo original.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se heredan los sesgos del modelo base.
- Riesgo de alucinacion: presente en el modelo base y potencialmente amplificado por la cuantizacion; requiere verificacion en produccion.
- Restricciones de licencia: sujeto a la Llama 3.1 Community License, que incluye la Acceptable Use Policy de Llama 3.1; el uso comercial debe cumplir sus terminos.
- Limitaciones de contexto: la model card no especifica la longitud de contexto efectiva de este checkpoint, por lo que no debe asumirse la del modelo base sin verificacion.
- Integridad: conviene comprobar ckpt_sha y SHA256SUMS antes de usar el checkpoint en experimentos, ya que la model card advierte de diferencias en agent30_build.json respecto al fichero original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-GPTQ-W4A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
