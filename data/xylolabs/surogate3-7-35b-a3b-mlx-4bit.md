# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Surogate3.7-35B-A3B, publicado por Xylolabs a partir del modelo base de surogate. El modelo original sigue una arquitectura Qwen3.5 MoE de tipo mixto (expertos con activacion dispersa, segun la etiqueta `qwen3_5_moe` y la nomenclatura 35B-A3B, que indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token). El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo Apple (MacBook Pro, Mac mini, Mac Studio) con una ventana de contexto efectiva de 32K tokens y un peso en disco de 21,39 GB. La cuantizacion emplea una estrategia mixta 4-bit/6-bit/8-bit con cuantizacion affine de grupo 64 y normas, escalas y sesgos en BF16, lo que reduce la perdida de calidad frente a una cuantizacion 4-bit uniforme.

El repositorio tiene 270 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0. El modelo base es `surogate/Surogate3.7-35B-A3B` (revision `29246e71`) y existe una variante complementaria de 8 bits en el mismo espacio de nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (segun la nomenclatura del nombre; el recuento del repo no esta verificado) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun nomenclatura; no verificado) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixta 4/6/8-bit, affine group size 64, normas/escalas/sesgos en BF16; existe variante MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Surogate3.7-35B-A3B emplea una arquitectura Mixture-of-Experts con etiqueta de arquitectura `qwen3_5_moe`, lo que indica una familia derivada de Qwen3.5 MoE. El nombre 35B-A3B indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B pese a la capacidad total de 35B. La modalidad declarada es `image-text-to-text`, por lo que el modelo incorpora un codificador visual y un decodificador de lenguaje que consume texto e imagenes.

La cuantizacion de Xylolabs se ha realizado con su metodo Tensorix BFP-GPTQ (segun el enlace al repositorio `XylolabsInc/tensix-bfp-gptq`), con precision mixta 4/6/8 bits, group size 64 y parametros normativos en BF16. La model card reporta metricas de fidelidad frente a la referencia BF16: KL media de 0,026673 y acuerdo top-1 del 93,07 % en WikiText-2, y KL de 0,041799 con acuerdo top-1 del 92,94 % en prosa no vista (held-out). La variante 8-bit obtiene 0,012688 / 95,15 % y 0,014562 / 95,72 %, respectivamente. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni sobre innovaciones tecnicas de decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Comprension de imagenes combinada con texto (image-text-to-text): descripcion, respuesta a preguntas visuales y tareas VQA, condicionada al modelo base.
- Procesamiento de contexto largo hasta 32K tokens en la configuracion de hardware indicada por la model card.
- Compatibilidad con la libreria `mlx-lm` de Apple, que incluye el flag `--model` para carga directa y soporte de plantillas de chat.
- No se documenta en la informacion disponible soporte especifico de tool calling, agentes, modo thinking, audio o multi-step reasoning; dichas capacidades deberian verificarse contra la model card del modelo base.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo en MacBook Pro de 36 GB o superior con `mlx_lm.generate`, sin GPU dedicada ni servicios en la nube, reutilizando la ventana de 32K para sesiones largas.
- Asistencia a programadores en local: el pipeline conversacional y la ventana de 32K permiten pegar contexto de ficheros y mantener conversaciones de depuracion sobre una base de codigo sin salir del portatil.
- Analisis de capturas e imagenes con texto: el pipeline image-text-to-text permite describir diagramas, leer pantallazos o responder preguntas sobre figuras en un Mac.
- Prototipado de agentes conversacionales: aprovecha el formato `conversational` y la integracion con `mlx-lm` para validar flujos de chat antes de desplegar en servidor.
- Resumen de documentos largos: los 32K tokens de contexto permiten resumir informes, articulos o transcripciones de varias decenas de paginas en una sola pasada.
- Evaluacion de investigacion en privacidad: al ejecutarse en hardware local, evita el envio de datos sensibles a APIs externas, util para pruebas con imagenes medicas, documentos internos o datos personales.
- Comparacion de fidelidad de cuantizacion: los datos publicados de KL y acuerdo top-1 permiten evaluar el compromiso entre el repositorio de 21,39 GB (4-bit) y el de 36,83 GB (8-bit) para un caso de uso concreto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.). Solo ofrece metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, affine g=64) | 21,39 GB | 0,026673 | 93,07 % | 0,041799 | 92,94 % |
| Xylolabs MLX 8-bit | 36,83 GB | 0,012688 | 95,15 % | 0,014562 | 95,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por la model card: MacBook Pro de 36 GB, 48 GB, 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB, todos con contexto de 32K.
- Tamano de pesos del repositorio: 21,4 GB (4-bit). La variante 8-bit ocupa 36,83 GB.
- GPU compatibles: exclusivamente Apple Silicon (MLX). No es un formato CUDA; no se han publicado instrucciones para NVIDIA A100, H100 ni RTX 4090 en la informacion disponible.
- Encaje en hardware de consumo: si, en Mac con 36 GB de memoria unificada o superior, segun la tabla del autor.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`) y MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en el repositorio (MLX requiere el runtime de Apple).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | 35B totales, ~3B activos | 32K | Apache 2.0 | MLX / Apple Silicon | Hugging Face |
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | 35B totales, ~3B activos | 32K | Apache 2.0 | MLX / Apple Silicon | Hugging Face |
| surogate/Surogate3.7-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | no disponible | Rojo (BF16), requiere runtime con soporte CUDA o compatibles | Hugging Face |

No se han encontrado en la informacion disponible otros modelos comparables de la misma familia o tamano con datos suficientes para una comparativa numerica de rendimiento.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible: KL media de 0,0267 en WikiText-2 y 0,0418 en datos held-out, con acuerdo top-1 del 93 % aproximadamente. Para tareas sensibles a la precision podria ser preferible la variante 8-bit (36,83 GB).
- No hay resultados de benchmarks por tarea; la calidad real en MMLU, codigo o matematicas no es verificable con los datos publicados.
- Los parametros totales/activos derivan de la nomenclatura y no estan verificados segun la propia ficha de Hugging Face.
- Plataforma restringida a Apple Silicon: no sirve para servidores NVIDIA sin re-cuantizacion o conversion.
- Contexto maximo efectivo fijado en 32K por la model card; no se documenta soporte de contexto extendido.
- No se especifican idiomas soportados; la ventana de la model card base y la etiqueta `region:us` no aclaran la cobertura linguistica.
- La licencia del modelo base `surogate/Surogate3.7-35B-A3B` no esta confirmada en la informacion disponible; el uso comercial deberia verificarse contra la model card del base antes de producción.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos LLM; no hay evaluaciones de fiabilidad publicadas.
- El repositorio tiene un numero bajo de descargas (270) y 0 likes, por lo que el soporte comunitario y el mantenimiento son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Tensorix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
