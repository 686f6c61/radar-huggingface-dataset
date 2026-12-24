# Xylolabs/gemma-4-E4B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it`, publicada por Xylolabs el 1 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google en su variante E4B instruct, orientada a tareas de imagen-texto-a-texto, es decir, entrada combinada de imagenes y texto con salida conversacional.

La ficha cubre la version cuantizada, no el modelo original: los pesos estan empaquetados en safetensors para ejecutarse con la libreria `mlx` y `mlx-lm` sobre Apple silicon. El repositorio ocupa 5.3 GB y el autor lo recomienda para entornos con memoria limitada, declarando una ventana de contexto de 32K en la tabla de seleccion por hardware.

Su relevancia practica reside en que permite ejecutar un modelo de la familia Gemma 4 con capacidades de vision en equipos Apple con memoria unificada, sin necesidad de GPU dedicada, a cambio de una perdida medible de fidelidad frente al modelo en BF16 (divergencia KL de 0.041 sobre WikiText-2 y 93.12% de coincidencia top-1 en el conjunto held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia Gemma 4; no se detalla si emplea transformer, MoE o hibrida) |
| Parametros totales | No disponible; el identificador "E4B" sugiere del orden de 4 mil millones, dato no verificado en la ficha |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de seleccion por hardware de la model card) |
| Tipos de cuantizacion | 4 bits (por debajo de 4.5 bpw); el autor publica tambien versiones de 8 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun metadatos del repositorio); la model card remite a la licencia de `google/gemma-4-E4B-it` y a un archivo `NOTICE` con los cambios |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `quantized`) |
| Tamano del repositorio | 5.3 GB |
| Pipeline | image-text-to-text |
| Libreria | `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E4B-it`: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se indica el numero de capas, dimensiones de atencion o si emplea atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO. Los datos de parametros totales y activos aparecen sin verificar en el recuento del repositorio, por lo que no deben inferirse a partir del tamano de los pesos.

Lo que si documenta el autor es el proceso de cuantizacion: Xylolabs publica variantes de 3, 4 y 8 bits generadas con su herramienta de cuantizacion (referenciada en el repositorio `tensix-bfp-gptq`) y evalua cada una contra una referencia en BF16 mediante divergencia KL sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de un control de respuestas correctas (answer check) de 7 casos. La version de 4 bits se situa por debajo de 4.5 bits por peso, orientada explicitamente a configuraciones con memoria restringida.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Procesamiento multimodal de imagen y texto con salida de texto (`image-text-to-text`), es decir, descripcion y razonamiento sobre imagenes.
- Razonamiento y respuesta a preguntas de proposito general, evaluados por el autor sobre WikiText-2, un conjunto de chat y un conjunto held-out.
- Ejecucion local en Apple silicon mediante `mlx-lm`, con comandos de generacion (`mlx_lm.generate`) y de chat interactivo (`mlx_lm.chat`).
- Soporte de tool calling, function calling y flujos de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking), audio u otras modalidades: no disponible.

## Casos de uso

- **Asistente conversacional local en Mac**: ejecutar `mlx_lm.chat` en un equipo Apple silicon con 32K de contexto para conversaciones multi-turno sin enviar datos a la nube, aprovechando que los pesos ocupan 5.3 GB y caben en memoria unificada.
- **Analisis de imagenes en escritorio**: usar el pipeline image-text-to-text para tareas como describir capturas de pantalla, extraer texto de imagenes o responder preguntas sobre fotografias en una aplicacion local de escritorio.
- **Prototipado rapido de aplicaciones multimodales**: validar prompts y flujos de imagen mas texto con `mlx-lm` antes de escalar al modelo base en BF16 o a un despliegue en servidor.
- **Evaluacion comparativa de cuantizaciones**: emplear las metricas publicadas (KL de 0.041 frente a BF16 en WikiText-2, coincidencia top-1 del 93.12% en held-out) para decidir entre las variantes de 3, 4 y 8 bits segun el presupuesto de memoria del dispositivo.
- **Resumen y anotacion de documentos y presentaciones**: procesar diapositivas o paginas escaneadas como imagenes junto con texto de consulta dentro de la ventana de 32K tokens.
- **Entornos con memoria restringida**: el autor ubica esta variante en configuraciones de memoria limitada, de modo que resulta adecuada para equipos Apple de 128 GB o menos donde la version de 8 bits (7.93 GB) seria menos practica junto al resto de procesos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 del modelo base, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5.282 | 0.041469 | 91.37% | 0.026450 | 94.22% | 0.034664 | 93.12% | 7/7 |
| Xylolabs MLX 8-bit | 7.930 | 0.007639 | 96.38% | 0.004035 | 97.72% | 0.007378 | 97.13% | No disponible |
| Xylolabs MLX 3-bit | 3.715 | 0.290100 | 77.42% | 0.225526 | 83.02% | 0.255459 | 81.05% | 7/7 |

## Requisitos de hardware

- **VRAM/memoria estimada**: los pesos de 4 bits ocupan 5.3 GB; debe sumarse la memoria de la cache KV para el contexto de hasta 32K, no cuantificada en la informacion disponible.
- **Hardware recomendado por el autor**: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB, con esta variante de 4 bits y contexto de 32K.
- **GPU NVIDIA**: no disponible; el formato MLX esta orientado a silicio de Apple y la model card no menciona CUDA, A100, H100 ni RTX 4090.
- **Cabe en GPU de consumo**: si, en equipos Apple silicon de gama alta con memoria unificada; no hay datos para GPU de consumo NVIDIA.
- **Despliegue**: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`) sobre MLX. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos pesos.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs gemma-4-E4B-it MLX 4-bit (objeto de esta ficha) | 5.282 GB | 32K | KL 0.041469 en WikiText-2; 93.12% top-1 en held-out | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs gemma-4-E4B-it MLX 8-bit | 7.930 GB | No disponible | KL 0.007639 en WikiText-2; 97.13% top-1 en held-out | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 3-bit | 3.715 GB | No disponible | KL 0.290100 en WikiText-2; 81.05% top-1 en held-out | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base, BF16) | No disponible | No disponible | Referencia | Licencia de Gemma (remision en la model card) | Hugging Face |

No se dispone de datos de otros modelos comparables (parametros, contexto o benchmarks por tarea), por lo que la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- La informacion sobre arquitectura, parametros reales, datos de entrenamiento e idiomas es incompleta; el identificador "E4B" no debe interpretarse como un dato verificado de parametros.
- La cuantizacion a 4 bits introduce perdida de fidelidad medible: KL de 0.041469 frente a BF16 en WikiText-2 y 91.37% de coincidencia top-1, con degradacion adicional en generacion conversacional (94.22% en chat). Para tareas sensibles a la precision, la variante de 8 bits reduce el KL a 0.007639.
- La variante de 3 bits muestra una degradacion severa (KL de 0.290100, top-1 del 77.42%) y no es adecuada para cargas de produccion exigentes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente al modelo base y puede incrementarse con la cuantizacion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: los metadatos declaran Apache 2.0, pero la model card remite a la licencia de `google/gemma-4-E4B-it` y a un archivo `NOTICE`; conviene revisar ambos antes de uso comercial, ya que la politica de licencia del modelo base prevalece sobre la del modelo derivado.
- Dependencia de plataforma: los pesos MLX estan pensados para Apple silicon y no son directamente portables a CUDA sin conversion.
- Contexto limitado a 32K segun la tabla del autor; no hay datos de rendimiento mas alla de esa ventana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papelera: no disponible
- Blog del autor: no disponible
- Demo: no disponible
