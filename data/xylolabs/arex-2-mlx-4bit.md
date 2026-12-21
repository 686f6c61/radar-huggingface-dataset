# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo BAAI/AREX-2, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, lo que lo situa en la categoria de modelos vision-language. La cuantizacion emplea una mezcla de precisiones 4/6/8 bits con calibracion OBS basada en Hessian y parametros de normalizacion, escalas y sesgos en BF16.

El modelo es relevante porque permite ejecutar un modelo multimodal de gran tamano en equipos Apple Silicon con memoria unificada moderada: el repositorio ocupa 15,49 GB y la model card indica que cabe en un Mac con 24 GB de memoria unificada con contexto de 8K, y en equipos de 36 GB o mas con contexto de 32K. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BAAI/AREX-2, multimodal image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K en 24 GB de memoria unificada; 32K en 36 GB o mas (segun la model card) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8 bits, affine con grupo g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base BAAI/AREX-2 en la informacion proporcionada. Los metadatos indican que es un modelo image-text-to-text, por lo que combina un codificador visual con un modelo de lenguaje, pero no se especifican el tipo de transformer, el numero de capas, la dimension oculta ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: cuantizacion mixta 4/6/8 bits con calibracion OBS (Optimal Brain Surgeon) basada en Hessian, con grupos affine de tamano 64 y normas, escalas y sesgos mantenidos en BF16. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,023979 en WikiText-2 y 0,047571 en prosa reservada, con una tasa de acuerdo top-1 del 93,31 % y 92,84 % respectivamente.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Conversacion multi-turno (etiqueta conversational en los metadatos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Otras capacidades especiales (audio, vision adicional): no disponibles.

## Casos de uso

- Asistente conversacional con imagenes en local: el modelo puede mantener conversaciones multi-turno donde el usuario adjunta capturas, fotos o diagramas, aprovechando la ventana de 8K a 32K tokens segun el equipo. Es adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Analisis de documentos escaneados en Mac: con 32K de contexto en equipos de 36 GB o mas, puede procesar varias paginas de un documento con imagenes y extraer resumenes o respuestas concretas.
- Prototipado de aplicaciones vision-language en Apple Silicon: al ejecutarse con mlx_lm, permite a desarrolladores probar flujos de image-text-to-text en un MacBook sin GPU dedicada.
- Soporte a accesibilidad: descripcion de imagenes o lectura de graficos para usuarios con discapacidad visual, ejecutandose localmente en un Mac mini o MacBook Pro de 24 GB.
- Clasificacion y etiquetado asistido de imagenes en pipelines internos: el modelo puede generar descripciones estructuradas de imagenes para alimentar bases de datos o sistemas de busqueda, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas de KL y top-1 frente a BF16, por lo que es util como referencia para equipos que quieran medir el impacto de la cuantizacion 4-bit en sus propias tareas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos en 4 bits; la model card indica que cabe en 24 GB de memoria unificada con contexto de 8K y en 36 GB o mas con contexto de 32K.
- GPU recomendadas: exclusivamente Apple Silicon (MLX). La model card detalla MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada de 24 GB o superior; no esta pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/AREX-2-MLX-4bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-MLX-4bit | no disponible | 8K-32K segun memoria | MLX safetensors 4-bit | apache-2.0 | 15,49 GB, top-1 93,31 % en WikiText-2 |
| Xylolabs/AREX-2-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | apache-2.0 | 28,58 GB, top-1 98,42 % en WikiText-2 |
| BAAI/AREX-2 (BF16) | no disponible | no disponible | safetensors BF16 | apache-2.0 | Modelo base de referencia |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, otros vision-language de tamano similar), ya que no se han proporcionado especificaciones de parametros ni benchmarks de tareas.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no se debe inferir el tamano del modelo a partir de los pesos.
- La cuantizacion 4-bit introduce degradacion medible: la divergencia KL en prosa reservada (0,047571) es aproximadamente el doble que en WikiText-2 (0,023979), y la tasa de acuerdo top-1 baja al 92,84 %.
- El modelo esta restringido al ecosistema MLX de Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en frameworks como vLLM o TGI.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion proporcionada.
- La ventana de contexto efectiva depende de la memoria unificada del equipo: 8K en 24 GB y 32K en 36 GB o mas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base BAAI/AREX-2 antes de uso comercial.
- El repositorio tiene muy pocas descargas (183) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante 8-bit: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/arex-2-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
