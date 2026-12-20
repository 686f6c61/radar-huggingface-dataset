# Xylolabs/Mistral-7B-v0.3-MLX-8bit

## Resumen

Mistral-7B-v0.3-MLX-8bit es una cuantizacion a 8 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion en Apple Silicon. El modelo conserva la arquitectura transformer densa y la ventana de contexto de 32 000 tokens del original, pero reduce el peso de los ficheros a 7,7 GB para hacer viable la inferencia en equipos con memoria unificada de Apple.

La relevancia de esta publicacion radica en que ofrece una alternativa cuantizada con una fidelidad muy alta respecto a la referencia en BF16: segun la model card, la divergencia KL en WikiText-2 es de 0,000534 con un 98,74 % de coincidencia top-1, y en el conjunto de chat la KL baja a 0,000475 con un 99,06 % de top-1. El autor publica ademas variantes de 6, 4 y 3 bits con sus propias metricas, lo que permite elegir el compromiso entre tamano y calidad.

El modelo se distribuye bajo licencia Apache-2.0, la misma que el modelo base, y esta pensado para generacion de texto en el ecosistema MLX mediante la libreria mlx-lm. Su uso queda orientado a desarrolladores que trabajan en macOS con chips de la serie M y necesitan ejecutar un modelo de 7 000 millones de parametros sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Mistral-7B-v0.3) |
| Parametros totales | 7 000 millones (heredados del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 000 tokens |
| Tipos de cuantizacion | 8 bits (variantes del autor en 6, 4 y 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer denso Mistral-7B-v0.3, con 7 000 millones de parametros y atencion por ventana deslizante que habilita el contexto de 32 000 tokens. Xylolabs no ha realizado entrenamiento adicional: la model card indica que los cambios respecto al original se documentan en un fichero NOTICE, y el pipeline declarado es text-generation con relacion base_model_relation: quantized. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO.

La innovacion tecnica de esta ficha es el proceso de cuantizacion a 8 bits implementado por Xylolabs, que segun las metricas publicadas mantiene una fidelidad casi identica a la referencia BF16. La model card incluye una comparativa completa entre las variantes de 8, 6, 4 y 3 bits con divergencia KL y coincidencia top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar el coste de calidad de cada nivel de compresion. Las variantes de 4 y 3 bits se etiquetan como inferiores a 4,5 bits por peso y destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, aunque la lista de idiomas soportados no esta disponible en la ficha.
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-7B-v0.3.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo original.
- Procesamiento de contextos largos de hasta 32 000 tokens gracias a la atencion por ventana deslizante.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Ejecucion nativa en Apple Silicon mediante MLX y la libreria mlx-lm.

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse en un Mac con Apple Silicon mediante mlx-lm, gestionando conversaciones multi-turno con hasta 32 000 tokens de contexto sin enviar datos a la nube.
- Generacion de texto en aplicaciones de escritorio: integracion en apps nativas de macOS que necesiten completar texto, redactar borradores o resumir documentos con una huella de memoria de 7,7 GB.
- Prototipado y experimentacion con LLM en portatiles: investigadores que quieran probar tecnicas de prompting o evaluar modelos sin acceso a GPU dedicadas pueden cargar los pesos en un Mac con 16 GB o mas de memoria unificada.
- Procesamiento de documentos largos: la ventana de 32 000 tokens permite analizar informes, articulos o contratos extensos en una sola pasada, siempre que el hardware disponga de memoria suficiente.
- Generacion de codigo en entornos de desarrollo locales: el modelo puede asistir en tareas de autocompletado y explicacion de codigo dentro de editores o scripts en macOS, aunque sin garantias de tool calling.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion a 8 bits en modelos de 7 000 millones.
- Despliegue en entornos con memoria unificada de 128 GB o superior, donde la model card recomienda explicitamente este fichero de 8 bits con contexto de 32K.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 para las distintas cuantizaciones del autor:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | - |
| Xylolabs MLX 6-bit | 6,070 | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | - |
| Xylolabs MLX 3-bit | 3,528 | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden fidelidad respecto a BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7,7 GB para los pesos en 8 bits, mas el espacio necesario para el contexto KV; la model card recomienda configuraciones de Apple Silicon con 128, 256 o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada (series M); no se documenta soporte para GPU NVIDIA o AMD en esta ficha, ya que el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada para contextos moderados; para 32K de contexto se recomienda mas memoria.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX) mediante el comando mlx_lm.generate; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7 000 M | 32 000 | 8 bits | Apache-2.0 | MLX safetensors |
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7 000 M | 32 000 | 6 bits | Apache-2.0 | MLX safetensors |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7 000 M | 32 000 | 4 bits | Apache-2.0 | MLX safetensors |
| Xylolabs/Mistral-7B-v0.3-MLX-3bit | 7 000 M | 32 000 | 3 bits | Apache-2.0 | MLX safetensors |
| mistralai/Mistral-7B-v0.3 | 7 000 M | 32 000 | BF16 | Apache-2.0 | safetensors |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos cuantizados en formato MLX en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos del dataset de entrenamiento original de Mistral.
- Riesgo de alucinacion: presente como en cualquier LLM de 7 000 millones de parametros; la cuantizacion a 8 bits introduce una divergencia menor pero no nula respecto a BF16 (KL de 0,000534 en WikiText-2).
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto maximo es de 32 000 tokens y requiere memoria adicional para el KV cache.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; los cambios respecto al modelo base se documentan en NOTICE.
- Caveat para produccion: el formato MLX es especifico de Apple Silicon, por lo que no es portable a GPU NVIDIA o AMD sin reconversion; el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- El modelo no incluye en la informacion disponible soporte documentado de tool calling, agentes ni modo de razonamiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
