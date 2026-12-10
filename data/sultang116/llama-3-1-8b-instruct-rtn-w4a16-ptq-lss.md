# Sultang116/Llama-3.1-8B-Instruct-RTN-W4A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 4 bits con activaciones en 16 bits (W4A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion) sobre los pesos en bfloat16 del modelo base. El resultado es un checkpoint de aproximadamente 8.030 millones de parametros almacenados en formato compressed-tensors, con un tamano de repositorio de 5,7 GB, pensado para cargarse con vLLM.

El modelo no es un modelo nuevo ni ha sido reentrenado: es una celda de una parrilla experimental controlada (la coleccion PTQ-LSS) disenada para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs usados en simulacion social, en tareas como prediccion de respuestas a encuestas y de efectos de tratamiento. Todas las celdas de la coleccion se construyeron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base.

Su relevancia es por tanto metodologica y de investigacion: ofrece un punto de referencia reproducible (con huella criptografica del checkpoint y hashes SHA-256 por fichero) para medir la degradacion que introduce una cuantizacion agresiva a 4 bits sin calibracion. No esta ajustado ni evaluado para usos distintos del estudio para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados W4A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso de 8.030 millones de parametros. Sobre esa base, este checkpoint aplica cuantizacion de solo pesos: los pesos lineales se almacenan como enteros de 4 bits con cuantizacion simetrica por grupos de 128 elementos, usando un observer memoryless_minmax, mientras que las activaciones permanecen en bfloat16. La capa lm_head se mantiene en bfloat16 para preservar la calidad de la proyeccion final. El almacenamiento emplea el formato pack-quantized de compressed-tensors.

No hay entrenamiento adicional ni ajuste fino: la receta es RTN puro, es decir, redondeo al valor representable mas cercano sin calibracion ni correccion de error. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0. La model card reporta la revision exacta del modelo base (0e9e39f249a16976918f6564b8830bc894c89659), una receta reproducible (recipe.yaml), metadatos de construccion (agent30_build.json) y una huella del checkpoint (ckpt_sha 88989f06...b726e) junto con hashes SHA-256 por fichero en SHA256SUMS.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento, codigo y matematicas en la medida en que las soporta Llama 3.1 8B Instruct (no reevaluadas en este checkpoint).
- Seguimiento de instrucciones con formato de chat de Llama 3.1.
- Capacidad de servir con vLLM mediante compressed-tensors, con decodificacion estandar.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling especifico ni modo de razonamiento extendido (etiquetas think) para este checkpoint.
- Capacidades multilingues: no disponibles en la model card (el modelo base las tiene, pero no se confirman aqui).

## Casos de uso

- Estudio de cuantizacion como variable independiente: comparar este checkpoint RTN W4A16 con las variantes GPTQ y AWQ de la misma coleccion para aislar el efecto del metodo de cuantizacion sobre el comportamiento del modelo en tareas de simulacion social.
- Prediccion de respuestas a encuestas: usar el modelo como agente que simula encuestados y medir cuanto se desvia la distribucion de respuestas respecto al modelo en bfloat16, tal como plantea el estudio original.
- Prediccion de efectos de tratamiento: generar resultados contrafactuales en experimentos simulados y cuantificar la perdida de fidelidad atribuible a la cuantizacion a 4 bits.
- Referencia de linea base de bajo coste: desplegar esta variante como baseline ligero (5,7 GB) frente al modelo completo en bfloat16 para comparar calidad y requisitos de memoria en el mismo pipeline.
- Validacion de pipelines de cuantizacion: reproducir la receta con llm-compressor y compressed-tensors y verificar la huella ckpt_sha y los hashes SHA-256 como control de integridad en entornos de investigacion.
- Pruebas de carga y compatibilidad con vLLM: usar el checkpoint para validar que una version concreta de vLLM (0.25.0) carga correctamente pesos pack-quantized antes de desplegar variantes propias.
- Evaluacion de robustez en produccion simulada: medir la perplexity en WikiText-2 y la precision MMLU 5-shot para decidir si una cuantizacion W4A16 RTN es aceptable en un caso concreto antes de adoptarla.

## Benchmarks y rendimiento

Datos reportados en la model card. Perplexity de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens) y precision MMLU 5-shot. El incremento de PPL y la recuperacion de MMLU son relativos al modelo base en bfloat16 en la revision indicada.

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (RTN W4A16) | 7,992 | +10,76 % | 0,6510 | 95,36 % |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,7 GB, por lo que los pesos en int4 caben en GPUs consumer con 8 GB o mas, dejando margen para el contexto y las activaciones en bfloat16.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM a concurrencia alta; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para contexto corto; 12-16 GB recomendables para contextos largos.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor) mediante `vllm serve`; el formato compressed-tensors pack-quantized esta pensado para este motor. No se documenta soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 8,03 B | no disponible | W4A16 int4, grupo 128 | Llama 3.1 Community | Hugging Face, vLLM |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | no disponible | sin cuantizar | Llama 3.1 Community | Hugging Face |
| Variantes GPTQ / AWQ de la misma coleccion PTQ-LSS | 8,03 B | no disponible | W4A16 / W8A16 segun celda | Llama 3.1 Community | Hugging Face |

La comparacion relevante es contra el modelo base en bfloat16 y contra las otras celdas de la coleccion PTQ-LSS, construidas con la misma receta y datos de calibracion. No se dispone de datos de benchmarks de las variantes GPTQ y AWQ en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica entre metodos.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigacion: no esta ajustado ni evaluado para usos distintos del estudio de simulacion social, segun indica el autor.
- Degradacion medible de calidad: +10,76 % de perplexity en WikiText-2 y recuperacion del 95,36 % de MMLU respecto al bf16; la cuantizacion RTN sin calibracion es la variante mas agresiva de la parrilla.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama 3.1 8B Instruct; no se han documentado evaluaciones especificas de sesgo para este checkpoint.
- Idiomas y contexto: no confirmados en la model card; deben validarse contra el modelo base antes de asumir sus capacidades.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; el uso comercial esta sujeto a los terminos de dicha licencia.
- Compatibilidad de despliegue limitada: el formato compressed-tensors pack-quantized esta verificado con vLLM 0.25.0; otros motores pueden no cargarlo correctamente.
- Trazabilidad: conviene verificar ckpt_sha y SHA256SUMS antes de usar el checkpoint en experimentos reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
