# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3 (segun los tags del repositorio) y cuenta con 32.762.123.264 parametros, lo que lo situa en la categoria de modelos densos de aproximadamente 32B. Esta version esta pensada especificamente para ejecutarse en Apple Silicon mediante la libreria MLX, reduciendo el peso del repositorio a 19 GB frente a los aproximadamente 65 GB que ocuparia el modelo en BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo de 32B en equipos de consumo con memoria unificada relativamente modesta (desde 36 GB), algo impensable con los pesos en precision completa. La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion Hessian OBS y grupos afines de tamano 64, manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numerica.

El modelo esta etiquetado como text-generation y conversational, con licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion publicada por el autor se centra casi exclusivamente en el proceso de cuantizacion y en las metricas de divergencia respecto al modelo BF16; los detalles sobre arquitectura interna, datos de entrenamiento, capacidades y benchmarks de tarea no aparecen en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun tags); detalles internos no disponibles |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4/6/8-bit, affine g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de los tags, que lo asocian a la familia Qwen3. Se trata, por tanto, de un transformer denso de aproximadamente 32B parametros. Tampoco se detallan los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal, ya que la informacion proporcionada se limita a la cuantizacion.

El trabajo de Xylolabs se centra en la cuantizacion: aplica una estrategia de precision mixta (4, 6 y 8 bits) con calibracion basada en el metodo Hessian OBS (Optimal Brain Surgeon) y grupos afines de tamano 64, manteniendo en BF16 las normas, escalas y sesgos. El resultado es un artefacto de 18,98 GB que, segun las metricas del autor, alcanza una divergencia KL media de 0,019234 frente al BF16 en WikiText-2 y de 0,013142 en prosa reservada, con una concordancia top-1 del 94,64 % y 95,30 % respectivamente.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el tag conversational sugiere uso en dialogos multi-turno.
- Razonamiento y generacion de codigo: presumiblemente heredadas del modelo base Qwen3, aunque no se documentan explicitamente en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon via MLX, con soporte de contexto de 32K segun la tabla de hardware.

## Casos de uso

- Inferencia local en MacBook Pro: con 36 GB de memoria unificada el modelo cabe con 32K de contexto, lo que permite ejecutar un 32B en un portatil para tareas de generacion y asistencia sin conexion a la nube.
- Prototipado y desarrollo en Mac Studio: con 64-128 GB se puede mantener el modelo cargado y trabajar con contextos largos de 32K para analisis de documentos extensos.
- Asistente conversacional de escritorio: el tag conversational y el contexto de 32K permiten mantener dialogos multi-turno con historial amplio en aplicaciones locales.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores medir el impacto de la cuantizacion 4-bit frente a 8-bit y BF16 en sus propios pipelines.
- Generacion de texto por lotes en equipos Apple: el formato MLX y el peso reducido (18,98 GB) facilitan tareas de generacion offline en hardware de consumo.
- Investigacion sobre cuantizacion: el uso de Hessian OBS con precision mixta sirve como referencia metodologica para estudiar tecnicas de compresion en modelos de 32B.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion (divergencia KL y concordancia top-1) frente al modelo BF16 de referencia. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 18,98 GB | 34,81 GB |
| WikiText-2 KL | 0,019234 | 0,001346 |
| WikiText-2 top-1 | 94,64 % | 98,54 % |
| Held-out KL | 0,013142 | 0,000927 |
| Held-out top-1 | 95,30 % | 98,88 % |

## Requisitos de hardware

- VRAM / memoria unificada: el modelo ocupa 18,98 GB en disco; se recomienda al menos 36 GB de memoria unificada para cargarlo con contexto de 32K.
- Equipos compatibles segun la model card: MacBook Pro con 36 GB, MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (desde 36 GB).
- Opciones de despliegue: MLX (mlx_lm.generate); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Sophon-Realtime-32B-Flash-MLX-4bit | 32,76B | 32K | 18,98 GB | Apache 2.0 | MLX safetensors |
| Sophon-Realtime-32B-Flash-MLX-8bit | 32,76B | 32K | 34,81 GB | Apache 2.0 | MLX safetensors |
| Sophon-Realtime-32B-Flash-BF16 | 32,76B | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento de tarea para comparar con modelos de otras familias; la comparativa se limita a las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Solo es ejecutable en Apple Silicon mediante MLX; no hay pesos GGUF ni soporte CUDA documentado, lo que limita su despliegue en servidores con GPU NVIDIA.
- La cuantizacion 4-bit introduce degradacion medible: divergencia KL de 0,019 en WikiText-2 y concordancia top-1 del 94,64 %, inferior al 98,54 % de la version 8-bit.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La model card no detalla los datos de entrenamiento del modelo base, por lo que no se puede evaluar la composicion del dataset ni posibles sesgos de origen.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16.
- El contexto maximo documentado es de 32K; no se confirma si el modelo base soporta ventanas mayores.
- Las metricas publicadas son de fidelidad de cuantizacion, no de calidad de tarea; no sustituyen a una evaluacion en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
