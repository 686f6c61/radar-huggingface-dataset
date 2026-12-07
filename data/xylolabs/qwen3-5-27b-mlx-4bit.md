# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Qwen3.5-27B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs y optimizada especificamente para el framework MLX de Apple. El modelo base es un transformer de la familia Qwen3.5 de Alibaba, con 26.895.993.856 parametros totales (aproximadamente 27B) y licencia Apache 2.0. Esta version cuantizada reduce el peso del repositorio a 15,5 GB, lo que permite ejecutar un modelo de casi 27B de parametros en equipos Apple Silicon con memoria unificada de 24 GB o superior.

La relevancia de esta ficha radica en que demuestra la viabilidad de desplegar modelos de gran tamano en hardware de consumo de Apple, un segmento tradicionalmente limitado por la VRAM de las GPU dedicadas. Xylolabs aplica una cuantizacion mixta (4/6/8 bits) con calibracion Hessian OBS y mantiene normas, escalas y sesgos en BF16, lo que segun la model card preserva un 94,28% de acuerdo top-1 con la referencia BF16 en WikiText-2.

El modelo esta pensado para generacion de texto y conversacion, con soporte de MLX como libreria de inferencia. No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (8K en configuracion de 24 GB) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit mixed affine, group size 64), normas/escalas/sesgos en BF16; existe version 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 15,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-27B es un transformer de la familia Qwen3.5 desarrollada por Alibaba. La informacion proporcionada no detalla la arquitectura interna (atencion, capas, posibles componentes MoE o hibridos), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion: Xylolabs aplica una cuantizacion afina mixta con calibracion Hessian OBS (Optimal Brain Surgeon), usando precisiones de 4, 6 y 8 bits segun la sensibilidad de cada capa, con group size de 64 y manteniendo normas, escalas y sesgos en BF16. La evaluacion se realiza midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. El autor publica tambien una version de 8 bits para comparacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-27B, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no se especifican).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 36 GB o mas de memoria unificada, sin depender de servicios en la nube.
- Generacion de texto y redaccion asistida en portatiles Apple: con 24 GB de memoria unificada y contexto de 8K, es viable para tareas de redaccion, resumen y reescritura en local.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que trabajan con MLX pueden integrar el modelo mediante `mlx_lm.generate` para validar flujos de generacion antes de escalar a infraestructura mayor.
- Procesamiento por lotes de documentos en estaciones Mac Studio: con 64-256 GB de memoria unificada y contexto de 32K, se pueden procesar documentos largos de forma secuencial en local.
- Evaluacion comparativa de cuantizaciones: el par 4-bit / 8-bit del mismo autor permite medir el impacto de la cuantizacion en la calidad (KL y top-1) para decidir el equilibrio tamano/calidad en produccion.
- Investigacion sobre cuantizacion: la publicacion incluye metodologia (Hessian OBS, evaluacion KL) util para reproducir y comparar tecnicas de compresion en otros modelos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K):

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 15,49 GB | 28,58 GB |
| WikiText-2 KL | 0,021178 | 0,003420 |
| WikiText-2 top-1 | 94,28% | 98,40% |
| Held-out KL | 0,022542 | 0,000993 |
| Held-out top-1 | 94,14% | 98,67% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos en 4 bits; se necesita margen adicional para KV cache y overhead de MLX.
- MacBook Pro / Mac mini con 24 GB: cabe con contexto de 8K.
- MacBook Pro con 36 GB, Mac mini / MacBook Pro con 48 GB, MacBook Pro / Mac Studio con 64 GB: contexto de 32K.
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX esta disenado para Apple Silicon y no se indica soporte para CUDA.
- Opciones de despliegue: MLX (`mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | ~27B | 32K (8K en 24 GB) | MLX safetensors, 4-bit | Apache 2.0 | 15,49 GB, top-1 94,28% en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-8bit | ~27B | no disponible | MLX safetensors, 8-bit | Apache 2.0 | 28,58 GB, top-1 98,40% en WikiText-2 |
| Qwen/Qwen3.5-27B (base) | ~27B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere mas memoria |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 94,28% de acuerdo top-1 frente a BF16 en WikiText-2, con divergencia KL de 0,021178; para tareas sensibles a la precision puede ser preferible la version 8-bit.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles (presumiblemente) no esta verificado.
- El contexto maximo practico depende de la memoria del equipo: 8K en configuraciones de 24 GB frente a 32K en 36 GB o mas.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA o AMD sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-27B.
- El repositorio tiene un numero muy bajo de descargas (58) y ningun like, por lo que la validacion por parte de la comunidad es limitada.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales, lo que impide confirmar su idoneidad para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo (https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit/blob/main/BENCHMARKS.md)
