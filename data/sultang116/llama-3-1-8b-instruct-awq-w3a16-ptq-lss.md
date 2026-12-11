# Sultang116/Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion weight-only de 3 bits en los pesos (W3A16) aplicada mediante AWQ (Activation-aware Weight Quantization) sobre el modelo base en bfloat16, con el objetivo de estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en tareas de simulacion social.

El checkpoint forma parte de una coleccion controlada (PTQ-LSS) en la que todos los modelos se generan con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo de cuantizacion (RTN, GPTQ, AWQ), el numero de bits de los pesos y el modelo base. Esto lo convierte en una celda de un grid experimental, no en un modelo pensado para uso general en produccion.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 25 descargas y 0 likes, cuya calidad medida cae de forma notable respecto al modelo bf16 (aumento de perplejidad del 57,48 % en WikiText-2 y recuperacion del 74,84 % de la precision MMLU). Es util como referencia para quien evalue el impacto de la cuantizacion a 3 bits, pero no como sustituto recomendable del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Llama 3.1: 128.000 tokens, segun la documentacion oficial de Meta) |
| Tipos de cuantizacion | AWQ weight-only W3A16: pesos int3, grupo de 128, simetrico, observador memoryless_minmax; activaciones en bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles; calibracion en C4 English) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atencion por grupos (GQA) y RoPE, distribuido por Meta en bfloat16. Este checkpoint no se ha reentrenado ni afinado: es el mismo modelo base con los pesos cuantizados a 3 bits mediante AWQ, usando llm-compressor 0.14.0.1 y compressed-tensors 0.19.0.

La calibracion se realizo con datos de C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. La receta AWQ emplea duo_scaling activado, n_grid de 20 y los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj). Durante la calibracion se aplico un cambio en memoria (AWQModifier._run_samples conserva solo output[0]), documentado en agent38_build.json. La revision exacta del modelo base es 0e9e39f249a16976918f6564b8830bc894c89659.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de instrucciones y conversacion multi-turno, al ser un checkpoint Instruct.
- Capacidad de seguir instrucciones y responder a prompts en formato chat de Llama 3.1.
- Capacidades multilingues heredadas del base, aunque la calibracion se hizo solo en ingles.
- No se documentan capacidades de vision, audio ni tool calling especificas en esta model card; cualquier capacidad de ese tipo seria la del modelo base y no ha sido evaluada en este checkpoint.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre cuantizacion post-entrenamiento: el checkpoint sirve como celda experimental para medir el efecto de AWQ a 3 bits frente a bf16 en tareas de simulacion social, comparando perplejidad y precision MMLU.
- Simulacion social y prediccion de respuestas a encuestas: es el uso previsto por el autor, ya que el modelo se creo para estudiar como la cuantizacion altera el comportamiento en tareas de survey-response y treatment-effect prediction.
- Analisis de degradacion de calidad: util para cuantificar la perdida de rendimiento (aumento de PPL del 57,48 %) y decidir si 3 bits es aceptable en un pipeline concreto.
- Pruebas de despliegue con vLLM: permite validar el kernel HummingLinearKernel para compressed-tensors WNA16 en vLLM 0.25.0, ya que Marlin no soporta 3 bits.
- Comparativas controladas de metodos de cuantizacion: al compartir receta y datos de calibracion con los demas checkpoints de la coleccion PTQ-LSS, sirve para aislar el efecto del metodo (RTN, GPTQ, AWQ) y del bit-width.
- Reproducibilidad de experimentos: los hashes SHA-256 por fichero y el fingerprint ckpt_sha permiten verificar la integridad de los pesos en estudios replicables.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y precision MMLU 5-shot):

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W3A16) | 11,364 | +57,48 % | 0,5109 | 74,84 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB, por lo que la inferencia en 3 bits requiere aproximadamente 5-6 GB de VRAM para los pesos, mas el espacio para el contexto y el cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contextos cortos; para contextos largos se recomienda 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070), siempre que el contexto no sea muy largo.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado; con este bit-width vLLM selecciona HummingLinearKernel para compressed-tensors WNA16. No se documenta soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W3A16) | 8,03 B | no disponible | 3 bits pesos, 16 bits activaciones | Llama 3.1 Community | Hugging Face, vLLM |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | bf16 | Llama 3.1 Community | Hugging Face, amplio ecosistema |
| Otros checkpoints PTQ-LSS (W8A16, W4A16, W6A16, W2A16) | 8,03 B | no disponible | 8, 6, 4 o 2 bits | Llama 3.1 Community | Coleccion PTQ-LSS en Hugging Face |

La comparativa detallada con alternativas de cuantizacion de otros autores (por ejemplo GPTQ o AWQ de terceros sobre el mismo base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad significativa: el aumento de perplejidad del 57,48 % y la recuperacion MMLU del 74,84 % indican una perdida sustancial frente al modelo bf16.
- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para otros usos distintos de la simulacion social.
- Riesgo de alucinacion: heredado del modelo base y probablemente agravado por la cuantizacion a 3 bits.
- Sesgos conocidos: no documentados en la model card; los del modelo base Llama 3.1 no se han reevaluado en esta version cuantizada.
- Limitaciones de idioma: la calibracion se hizo solo con C4 en ingles, por lo que el comportamiento en otros idiomas no esta validado.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; el uso comercial esta sujeto a los terminos de dicha licencia.
- Compatibilidad de runtime: requiere vLLM 0.25.0 y el kernel HummingLinearKernel; el kernel Marlin usado en los checkpoints W8A16/W4A16 no soporta 3 bits.
- Integridad: conviene verificar los hashes SHA-256 y el fingerprint ckpt_sha antes de usar los pesos en experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del proyecto: https://anonymous.4open.science/r/ptq-lss-6112
- Acceptable Use Policy de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
