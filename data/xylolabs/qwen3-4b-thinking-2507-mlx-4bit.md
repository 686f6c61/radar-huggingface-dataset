# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen3-4B-Thinking-2507 de Qwen, orientada a ejecucion local en Mac con memoria unificada limitada. El paquete ocupa 2,318 GB y se distribuye en pesos safetensors con la libreria `mlx`, lo que permite cargarlo con `mlx_lm` en equipos con 16 GB de memoria unificada o mas, manteniendo una ventana de contexto de 32K segun la tabla de hardware del autor.

El modelo base es un transformer denso de 4.000 millones de parametros de la familia Qwen3 en su variante "Thinking", disenada para razonamiento explicito mediante etiquetas think antes de emitir la respuesta final. La cuantizacion emplea calibracion Hessian OBS (Optimal Brain Surgeon) a 4 bits, y el autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, conversacion y prosa reservada.

Es relevante porque ofrece una alternativa de bajo consumo para desplegar un modelo de razonamiento en portatiles Apple sin GPU dedicada, con una perdida de fidelidad medible y documentada (KL de 0,055 en WikiText-2 y 88,86 % de acuerdo top-1) que permite decidir si la compresion es aceptable para la tarea concreta. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, variante Thinking) |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits MLX (calibracion Hessian OBS); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,3 GB (2,318 GB segun la tabla de precision) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 (commit 768f209d) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parametros. La variante Thinking del modelo base incorpora un modo de razonamiento que genera etiquetas think antes de la respuesta final, de modo que el modelo produce una cadena de pensamiento intermedia antes de contestar. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha concreta es el proceso de cuantizacion: el autor aplica calibracion Hessian OBS a 4 bits (por debajo de 4,5 bits por peso) y evalua la fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y prosa reservada). El resultado es un paquete de 2,318 GB que cabe en equipos con 16 GB de memoria unificada manteniendo 32K de contexto. El autor mantiene ademas variantes de 3, 6 y 8 bits para distintos presupuestos de memoria.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modo de razonamiento explicito (etiquetas think) heredado del modelo base.
- Razonamiento multi-paso y resolucion de problemas mediante la cadena de pensamiento intermedia.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, aunque no se publican resultados de benchmarks en esta ficha.
- Conversacion multi-turno con ventana de 32K tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta cuantizacion concreta.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.
- Ejecucion local en Apple Silicon mediante `mlx_lm`.

## Casos de uso

- Asistente de razonamiento en portatil Apple: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB para tareas de analisis y respuesta razonada sin conexion a la nube, aprovechando la ventana de 32K para incluir documentos largos en el prompt.
- Prototipado de agentes locales: usar el modo Thinking para generar cadenas de razonamiento antes de actuar en flujos multi-paso, con la ventaja de no depender de APIs externas y de mantener los datos en el dispositivo.
- Generacion y revision de codigo en el editor: integrar el modelo via `mlx_lm` en un flujo local de autocompletado o explicacion de codigo, aceptando la perdida de fidelidad del 4 bits a cambio de latencia baja en hardware consumer.
- Analisis de documentos extensos: aprovechar los 32K de contexto para resumir o extraer informacion de contratos, informes o articulos en un Mac con 24 GB o mas, donde el modelo cabe con margen.
- Educacion y tutoria: desplegar un tutor local que explique paso a paso problemas de matematicas o ciencias, beneficiandose del modo Thinking para mostrar el razonamiento intermedio.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL y top-1 publicadas para decidir entre las variantes de 3, 4, 6 y 8 bits segun la memoria disponible y la tolerancia a errores en la tarea.
- Procesamiento por lotes en Mac Studio: con 64 GB o mas de memoria unificada, ejecutar el modelo para tareas de clasificacion o generacion masiva sin coste de GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,318 | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | - |
| Xylolabs MLX 8-bit | 4,274 | 0,001442 | 98,27 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | - |
| Xylolabs MLX 6-bit | 3,269 | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % | 7/7 |
| Xylolabs MLX 3-bit | 2,061 | 0,101756 | 87,28 % | 0,104437 | 87,78 % | 0,087469 | 86,24 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el paquete de 4 bits ocupa 2,318 GB en disco; segun la tabla del autor cabe con 32K de contexto desde 16 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Air y Mac mini con 16 GB; MacBook Pro y Mac mini con 24, 36, 48 y 64 GB; Mac Studio con 64 y 128 GB; Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No se proporciona informacion sobre ejecucion en GPU NVIDIA.
- Cabe en GPU consumer: si, en el sentido de que cabe en Apple Silicon consumer (16 GB o mas de memoria unificada); no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Fidelidad / notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B | 32K | 2,318 GB | apache-2.0 | KL WikiText-2 0,0554; top-1 88,86 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4B | 32K | 4,274 GB | apache-2.0 | KL 0,00144; top-1 98,27 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6-bit | 4B | 32K | 3,269 GB | apache-2.0 | KL 0,00397; top-1 96,81 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit | 4B | 32K | 2,061 GB | apache-2.0 | KL 0,1018; top-1 87,28 % |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | no disponible | no disponible | apache-2.0 | Referencia de fidelidad |

La comparativa natural es con las otras cuantizaciones del mismo autor: la variante de 4 bits supone un compromiso entre la de 3 bits (mas pequena pero con el doble de divergencia KL) y la de 6 bits (3,269 GB, con KL 14 veces menor). No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia KL de 0,055 en WikiText-2 y un acuerdo top-1 de 88,86 %, lo que implica una perdida de fidelidad no trivial frente al BF16; el autor la etiqueta explicitamente como "for memory-limited setups".
- El modo Thinking genera etiquetas think y cadenas de razonamiento antes de la respuesta, lo que aumenta el numero de tokens generados y la latencia; hay que presupuestar tokens adicionales en produccion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de 4B con razonamiento; conviene validar salidas en tareas criticas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el campo de idiomas no esta informado en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 tiene su propia licencia (tambien Apache 2.0 segun los tags) que conviene verificar.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversion.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que el rendimiento real en tareas concretas debe medirse localmente.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe usarse para inferir el tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
