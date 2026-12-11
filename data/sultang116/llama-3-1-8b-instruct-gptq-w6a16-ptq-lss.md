# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W6A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantizacion GPTQ de solo pesos (W6A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo, sino de una version comprimida del Llama 3.1 8B Instruct de Meta, con pesos en enteros de 6 bits y activaciones en bfloat16, generada con llm-compressor y empaquetada en formato compressed-tensors para su uso con vLLM.

El modelo forma parte de un conjunto controlado de checkpoints (coleccion PTQ-LSS) construido para un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social. Todos los checkpoints de la cuadricula comparten receta, datos de calibracion y versiones de herramientas; solo varian el metodo (RTN, GPTQ, AWQ), el numero de bits del peso y el modelo base.

Es relevante ahora porque permite reproducir experimentos de cuantizacion a 6 bits con una perdida de calidad medida muy baja respecto al modelo bf16: un incremento de perplejidad de solo el 0,42 % en WikiText-2 y una recuperacion del 99,63 % de la precision MMLU. Su uso previsto es exclusivamente de investigacion; no esta ajustado ni evaluado para otros fines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GPTQ W6A16, pesos int6 simetricos por grupo (group size 128), activaciones bf16, lm_head en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only de Meta. Este checkpoint no se ha reentrenado: es una cuantizacion post-entrenamiento de solo pesos. Los pesos se cuantizan a enteros de 6 bits con estrategia de grupo de tamano 128 y simetria activada, usando un observador memoryless_minmax. Las activaciones permanecen en bfloat16 y la capa lm_head se excluye de la cuantizacion, manteniendose en bfloat16.

La receta GPTQ emplea actorder estatico, block_size de 128 y dampening_frac de 0,01. La calibracion se hizo con C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas usadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Para este ancho de bits, vLLM 0.25.0 selecciona el kernel HummingLinearKernel para compressed-tensors WNA16, ya que el kernel Marlin usado en los checkpoints W8A16 y W4A16 solo soporta pesos de 4 y 8 bits.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.1 8B Instruct.
- Respuesta a instrucciones y conversaciones multi-turno.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades multilingues segun el modelo base (no se detallan en la informacion proporcionada).
- No incluye vision, audio ni modo de razonamiento explicito; estas capacidades no se mencionan en la informacion disponible.

## Casos de uso

- Estudio de cuantizacion: el modelo sirve como celda de una cuadricula experimental para medir el efecto de la cuantizacion W6A16 frente a bf16 en tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento.
- Reproduccion de experimentos: al compartir receta, calibracion y versiones de herramientas con el resto de la coleccion PTQ-LSS, permite replicar resultados de forma controlada.
- Inferencia eficiente en vLLM: se despliega con `vllm serve` y reduce el peso en disco frente al modelo bf16, manteniendo activaciones en 16 bits.
- Evaluacion comparativa de metodos de cuantizacion: util para contrastar GPTQ W6A16 con RTN y AWQ en el mismo modelo base.
- Analisis de robustez de kernels: permite probar el kernel HummingLinearKernel de vLLM para WNA16 en cargas de trabajo reales.
- Docencia e investigacion sobre compresion de modelos: sirve como ejemplo documentado de receta GPTQ reproducible con ficheros de receta y metadatos de construccion.

## Benchmarks y rendimiento

| Modelo | Perplejidad de token (WikiText-2) | Incremento de perplejidad | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo | 7,246 | +0,42 % | 0,6802 | 99,63 % |

La perplejidad se mide sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, y MMLU con 5-shot. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,5 GB, por lo que la inferencia cabe en GPUs con al menos 8-10 GB de VRAM, dejando margen para el contexto y el cache KV.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: vLLM 0.25.0 es la opcion documentada por el autor; el formato compressed-tensors pack-quantized esta pensado para vLLM. No se mencionan otros motores como llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W6A16) | 8,03 B | no disponible | int6 pesos, bf16 activaciones | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | no disponible | sin cuantizar | Llama 3.1 Community | Hugging Face |
| Otros checkpoints PTQ-LSS (W8A16, W4A16, W3A16, W2A16) | 8,03 B | no disponible | int8/int4/int3/int2 | Llama 3.1 Community | Coleccion PTQ-LSS |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion; el autor indica que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- La cuantizacion introduce una perdida pequena pero no nula: +0,42 % de perplejidad y 99,63 % de recuperacion MMLU respecto a bf16.
- La calibracion se hizo solo con datos en ingles (C4), lo que puede afectar al rendimiento en otros idiomas.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.1 8B Instruct; no se documentan mitigaciones adicionales.
- El uso comercial esta sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Llama 3.1.
- El kernel HummingLinearKernel de vLLM para WNA16 puede tener un rendimiento distinto al de Marlin usado en W8A16 y W4A16; conviene validar latencia en produccion.
- La fecha de creacion del repositorio (2026-12-08) y el reducido numero de descargas (23) sugieren un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
