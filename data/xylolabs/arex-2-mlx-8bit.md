# Xylolabs/AREX-2-MLX-8bit

## Resumen

AREX-2-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal BAAI/AREX-2 (pipeline image-text-to-text), publicada por Xylolabs para su ejecucion en Apple Silicon a traves de la libreria `mlx_lm`. El modelo base pertenece a la familia arquitectonica `qwen3_5` segun los tags del repositorio y la licencia Apache 2.0 se mantiene en la version cuantizada. La cuantizacion emplea un esquema afin de 8 bits con group size de 64 y normas, escalas y sesgos en BF16.

El artefacto ocupa 28,58 GB en disco y esta pensado para equipos con memoria unificada de 48 GB o superior, con una ventana de contexto operativa de 32K tokens segun la tabla de hardware publicada por el autor. La relevancia practica reside en que acerca un modelo multimodal de gran tamano a portatiles y estaciones Mac sin renunciar apenas a calidad: la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,001616 con una coincidencia top-1 del 98,42 %.

El modelo se publica junto a una variante de 4 bits (Xylolabs/AREX-2-MLX-4bit) para equipos con menos memoria. No se dispone de informacion sobre parametros totales, idiomas soportados ni datos de entrenamiento mas alla de lo indicado en la model card y los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text; familia `qwen3_5` segun tags del repo (detalle no disponible) |
| Parametros totales | no disponible (el recuento de parametros de la plataforma no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin, group size 64, normas/escalas/sesgos en BF16 (variante 4 bits OBS publicada aparte) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors en libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base BAAI/AREX-2 ni su proceso de entrenamiento. Los tags del repositorio indican la familia arquitectonica `qwen3_5` y el pipeline `image-text-to-text`, lo que implica un modelo multimodal capaz de procesar imagenes y texto de entrada y generar texto. No hay informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica atribuible a esta publicacion concreta es el metodo de cuantizacion: cuantizacion afin de 8 bits con group size de 64, manteniendo normas, escalas y sesgos en precision BF16, junto con la variante de 4 bits basada en OBS (Optimal Brain Surgeon). El autor documenta la fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada. El checkpoint cuantizado corresponde al commit `d4e3502f` del modelo base.

## Capacidades

- Generacion de texto a partir de entradas que combinan imagen y texto (pipeline image-text-to-text).
- Conversacion multi-turno, segun el tag `conversational` del repositorio.
- Razonamiento, codigo y matematicas: no hay documentacion especifica en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de imagenes en local con privacidad: al ejecutarse en Apple Silicon mediante MLX, el modelo permite describir, resumir o extraer informacion de imagenes sin enviar datos a servicios en la nube, lo que resulta adecuado para documentos sensibles en portatiles Mac.
- Flujos de trabajo conversacionales sobre documentos mixtos: la ventana de 32K tokens permite mantener conversaciones multi-turno con varias imagenes y texto largo en un mismo contexto, util para revision de informes con graficos.
- Asistentes de escritorio integrados en macOS: la integracion con `mlx_lm.generate` y el Model Zoo run guide facilita incorporar el modelo como backend local en aplicaciones nativas de Mac con memoria unificada de 48 GB o mas.
- Prototipado de pipelines multimodal en investigacion: la cuantizacion de 8 bits con KL de 0,0016 frente a BF16 permite validar ideas con una fidelidad muy cercana a la referencia antes de desplegar en hardware mayor.
- Catalogacion y etiquetado de imagenes en lotes: el pipeline image-text-to-text sirve para generar captions y clasificaciones textuales sobre conjuntos de imagenes, con el modelo residente en un Mac Studio de 64-128 GB.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas de fidelidad frente a la variante 4 bits, lo que permite a equipos de ingenieria decidir entre 8 bits (28,58 GB) y 4 bits (15,49 GB) segun memoria disponible y tolerancia a perdida de calidad.
- Demostraciones y entornos sin GPU dedicada: para desarrolladores que no disponen de aceleradores NVIDIA, MLX ofrece una alternativa consistente en macOS sobre el mismo checkpoint.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16) | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB (MacBook Pro / Mac mini) segun la tabla del autor; 64 GB, 128 GB y 256 GB en MacBook Pro, Mac Studio y Mac Studio Ultra, todos con contexto de 32K.
- Tamano en disco: 28,58 GB para el checkpoint de 8 bits; la variante de 4 bits ocupa 15,49 GB.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplicable directamente; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: `mlx_lm` (libreria MLX) y el Model Zoo de Xylolabs; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Fidelidad frente a BF16 | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Xylolabs/AREX-2-MLX-8bit | 8 bits afin g=64 | 28,58 GB | 32K | Apache 2.0 | KL 0,001616 (WikiText-2) | Hugging Face, MLX |
| Xylolabs/AREX-2-MLX-4bit | 4 bits OBS | 15,49 GB | no disponible | Apache 2.0 | KL 0,023979 (WikiText-2) | Hugging Face, MLX |
| BAAI/AREX-2 (base) | BF16 | no disponible | no disponible | Apache 2.0 | referencia | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al tratarse de un modelo multimodal de gran tamano, persiste el riesgo habitual de sesgos en descripciones de imagenes y texto generado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe validarse en produccion, especialmente en tareas de lectura de imagenes con texto.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue sin evaluacion previa.
- La cuantizacion introduce una perdida medible de fidelidad (KL 0,001616 en WikiText-2), pequena pero no nula; para tareas sensibles conviene comparar con la referencia BF16.
- Restriccion de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es desplegable en GPUs CUDA sin reconversion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se han identificado restricciones adicionales.
- El contexto de 32K que aparece en la tabla de hardware es la ventana operativa indicada por el autor para las configuraciones listadas; no se ha verificado su comportamiento en longitudes cercanas al limite.
- El recuento de parametros de la plataforma no esta verificado, por lo que las estimaciones de VRAM basadas en parametros no son fiables; debe usarse el tamano de checkpoint (28,58 GB) como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arex-2-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
