# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen

Qwen3-1.7B-MLX-8bit es una version cuantizada a 8 bits del modelo Qwen3-1.7B de Alibaba, publicada por Xylolabs con pesos en formato MLX para su uso con la libreria mlx-lm en Apple Silicon. El modelo base es un transformer generativo de 1.700 millones de parametros con una ventana de contexto de 32.000 tokens, disenado para generacion de texto y conversacion.

La relevancia de esta version concreta esta en el compromiso entre tamano y fidelidad numerica: segun los datos del autor, la cuantizacion a 8 bits produce una divergencia KL media de 0,0034 frente al modelo en BF16 sobre WikiText-2, chat y prosa reservada, con una tasa de coincidencia top-1 del 97,3 %. El fichero ocupa 1,828 GB en disco, lo que permite ejecutar un modelo de 32K de contexto en equipos Apple Silicon con memoria unificada moderada.

La ficha se centra en esta distribucion cuantizada; las capacidades del modelo base se describen a partir de los datos disponibles en la tarjeta y en los tags del repositorio, sin datos de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-1.7B); formato de inferencia MLX |
| Parametros totales | 1.700 millones (no verificado en este repositorio; el recuento de parametros del repo no es fiable) |
| Parametros activos | No aplica (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | 32.000 tokens (segun la tarjeta del modelo) |
| Tipos de cuantizacion | 8 bits, con variantes del mismo autor en 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (pesos de 8 bits); tamano del repo 1,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer autoregresivo de 1.700 millones de parametros. Esta distribucion no reelabora la arquitectura: toma los pesos del modelo base y los cuantiza a 8 bits para el backend MLX, de modo que la inferencia se ejecuta con mlx-lm sobre Apple Silicon (GPU integrada y memoria unificada).

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de post-entrenamiento como RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion documentada del repositorio es metodologica: el autor publica curvas de divergencia KL y coincidencia top-1 por tamano de fichero, de modo que el 8-bit se presenta como el punto de mayor fidelidad al BF16 (KL medio 0,0034, top-1 97,3 %) frente al 6-bit (KL 0,0057, top-1 96,7 %), 4-bit (KL 0,0924, top-1 86,4 %) y 3-bit (KL 0,3729, top-1 74,4 %).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation) y los tags conversational.
- Ventana de contexto de 32.000 tokens, adecuada para documentos largos y conversaciones extensas.
- Etiquetas think: la tarjeta del modelo base Qwen3 documenta un modo de razonamiento con etiquetas think, aunque esta distribucion cuantizada no describe su comportamiento especifico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada para esta version.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Vision y audio: no disponibles; el pipeline es exclusivamente de texto.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se ejecuta con mlx-lm sobre memoria unificada y ocupa 1,828 GB de pesos, lo que permite mantener un asistente de chat en un portatil Apple Silicon sin conexion a la nube y con 32K de contexto para historiales largos.
- Generacion de codigo asistida en el editor: con 1.700 millones de parametros y una divergencia KL de 0,0034 respecto a BF16, es adecuado para autocompletado, explicacion de fragmentos y refactorizacion ligera en local, donde la latencia de red y la privacidad del codigo son criticas.
- Resumen y extraccion sobre documentos extensos: la ventana de 32.000 tokens permite procesar contratos, informes o articulos completos en una sola pasada, con un coste de memoria acotado por el formato de 8 bits.
- Prototipado rapido de aplicaciones LLM: al integrarse mediante `mlx_lm.generate` y el cargador de mlx-lm, sirve para validar prompts, plantillas de chat y flujos de generacion antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto por lotes en local: un modelo de este tamano puede procesar volumenes moderados de documentos sin coste por token, siempre que la precision requerida tolere la cuantizacion a 8 bits.
- Base para experimentos de investigacion sobre cuantizacion: las tablas de KL y top-1 del autor permiten comparar directamente 3, 4, 6 y 8 bits sobre el mismo modelo base y documentar el impacto de la precision en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos aportados por el autor son metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 0,749 GB | 0,3800 | 0,3505 | 0,3883 | 0,3729 | 74,4 % |
| MLX 4-bit | 0,990 GB | 0,0952 | 0,0859 | 0,0960 | 0,0924 | 86,4 % |
| MLX 6-bit | 1,504 GB | 0,0059 | 0,0050 | 0,0061 | 0,0057 | 96,7 % |
| MLX 8-bit | 1,828 GB | 0,0036 | 0,0029 | 0,0037 | 0,0034 | 97,3 % |

## Requisitos de hardware

- Memoria: los pesos en 8 bits ocupan 1,828 GB en Apple Silicon; la tarjeta indica que el contexto soportado es de 32.000 tokens. La memoria adicional para la cache KV depende de la longitud de contexto utilizada y no esta cuantificada en la informacion disponible.
- GPU recomendadas: el backend MLX esta orientado a Apple Silicon (series M de Apple). No se documenta ejecucion en GPU NVIDIA, A100, H100 ni RTX 4090 con este formato de pesos.
- Cabe en equipos de consumo: si, en Mac con chip de la serie M y memoria unificada; no aplica a GPUs de consumo con backend CUDA para estos pesos concretos.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-8bit --prompt "Hello"`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta distribucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Fidelidad a BF16 | Licencia |
|---|---|---:|---|---|---|
| Xylolabs MLX 8-bit (este) | 1,7B (base) | 1,828 GB | 32K | KL medio 0,0034, top-1 97,3 % | Apache-2.0 |
| Xylolabs MLX 6-bit | 1,7B (base) | 1,504 GB | 32K | KL medio 0,0057, top-1 96,7 % | Apache-2.0 |
| Xylolabs MLX 4-bit | 1,7B (base) | 0,990 GB | 32K | KL medio 0,0924, top-1 86,4 % | Apache-2.0 |
| Xylolabs MLX 3-bit | 1,7B (base) | 0,749 GB | 32K | KL medio 0,3729, top-1 74,4 % | Apache-2.0 |
| Qwen3-1.7B (BF16, base) | 1,7B | No disponible | 32K | Referencia | Apache-2.0 |

No se dispone de datos sobre cuantizaciones de terceros comparables (por ejemplo, GGUF de 8 bits) en la informacion proporcionada, aunque la tarjeta enlaza un fichero BENCHMARKS.md del autor con metodos y textos comparados.

## Limitaciones y advertencias

- Idiomas: el campo de idiomas del repositorio esta vacio; no hay datos que confirmen el soporte multilingue de esta distribucion.
- Precisión: la cuantizacion a 8 bits introduce una divergencia no nula respecto al BF16 (KL medio 0,0034); en tareas sensibles a la exactitud numerica conviene validar frente al modelo base.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion en la informacion disponible; un modelo de 1,7B tiene menor fiabilidad factual que modelos de mayor tamano.
- Portabilidad: el formato MLX solo es utilizable en entornos con soporte mlx-lm (Apple Silicon); no se documentan pesos GGUF ni safetensors estandar para otros backends.
- Benchmarks: no se publican resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede comparar rendimiento de tareas sin evaluacion propia.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las condiciones habituales de atribucion y aviso de licencia; conviene verificar los requisitos de la licencia del modelo base Qwen3-1.7B.
- Estado del repositorio: 328 descargas y 0 likes en el momento de la consulta; la distribucion no tiene un historial amplio de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-8bit/
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de coincidencia top-1: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor citado en la tarjeta: https://github.com/XylolabsInc/tensix-bfp-gptq
