# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

Gemma 4 E2B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado con licencia Apache 2.0. Esta ficha concreta corresponde a `Xylolabs/gemma-4-E2B-MLX-4bit`, una cuantizacion a 4 bits en formato MLX de los pesos de texto del modelo original `google/gemma-4-E2B`, preparada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. La conversion omite deliberadamente las torres de vision y audio, por lo que el artefacto resultante es exclusivamente de generacion de texto.

El modelo base pertenece a la gama pequena de Gemma 4, disenada para ejecucion local en portatiles y dispositivos moviles. Segun la model card upstream, la familia incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con ventanas de contexto de 128K para los modelos pequenos y 256K para los medianos, soporte de mas de 140 idiomas y modos de razonamiento configurables.

La relevancia de esta publicacion es practica: ofrece un artefacto de 3,16 GB que cabe en un Mac con 8 GB de memoria unificada manteniendo una ventana de 32K tokens, con una divergencia KL de 0,027 frente a los pesos BF16 originales y un 92,676 % de acuerdo top-1. Es, por tanto, una opcion de despliegue local en macOS para tareas de texto, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante E2B de Gemma 4; densa o MoE segun familia, no confirmado para E2B) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens segun la guia de hardware del autor de la cuantizacion; la familia Gemma 4 pequena declara 128K en la model card upstream |
| Tipos de cuantizacion | 4-bit (este repo); 8-bit disponible en repo hermano; GGUF en repo separado |
| Idiomas soportados | no disponible en este repo; la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4. La model card upstream describe una familia con variantes densas y de mezcla de expertos (MoE), con modos de razonamiento configurables y multimodalidad nativa (texto, imagen, video y audio en los modelos E2B, E4B y 12B). Para el modelo E2B concreto no se detalla en la informacion disponible el numero de parametros activos, la composicion del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO.

Esta publicacion de Xylolabs no reentrena el modelo: convierte los pesos de texto a formato MLX y los cuantiza a 4 bits, eliminando las torres de vision y audio. El resultado son 4.628.569.379 parametros en un repo de 3,2 GB. La model card documenta la fidelidad de la cuantizacion mediante divergencia KL y acuerdo top-1 frente a los pesos MLX BF16, que es el dato tecnico mas relevante del artefacto.

## Capacidades

- Generacion de texto autoregresiva en castellano y otros idiomas (la familia declara mas de 140 idiomas; este repo no lista idiomas).
- Razonamiento con modos de pensamiento configurables, heredado del modelo base Gemma 4 (etiquetas think en la familia).
- Generacion de codigo y matematicas, segun las capacidades declaradas para la familia Gemma 4.
- Capacidades agenticas y de codigo mejoradas respecto a generaciones anteriores, segun la model card upstream.
- Vision y audio: no disponibles en este artefacto, ya que las torres correspondientes fueron omitidas en la conversion.
- Tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de texto local en macOS: con 3,16 GB de pesos y 32K de contexto, se puede ejecutar en un Mac mini M1 de 8 GB para tareas de redaccion, resumen y Q&A sin conexion a servicios externos.
- Prototipado rapido de aplicaciones LLM en portatiles Apple: la instalacion se reduce a `pip install mlx-lm==0.32.2` y un comando `mlx_lm.generate`, lo que permite iterar sobre prompts y flujos sin infraestructura GPU.
- Procesamiento por lotes de documentos de hasta 32K tokens: clasificacion, extraccion y resumen de contratos o informes en un equipo de sobremesa con memoria unificada de 16-24 GB.
- Generacion de codigo en editor local: el modelo base esta orientado a tareas de codigo y razonamiento; la cuantizacion 4-bit mantiene un 92,676 % de acuerdo top-1 con BF16, suficiente para autocompletado y explicacion de fragmentos en un IDE.
- Chat multilingue de bajo coste: al heredar el soporte multilingue de Gemma 4, puede atender conversaciones en varios idiomas en entornos con recursos limitados, aunque la calidad por idioma no esta verificada en este repo.
- Educacion y experimentacion: servir como modelo de referencia para comparar tecnicas de cuantizacion (4-bit frente a 8-bit) usando las metricas KL y top-1 publicadas, o como banco de pruebas de `mlx-lm` en docencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion del autor, medidas con WikiText-2 frente a los pesos MLX BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,160 GB | 0,027355 | 92,676 % | 0,025299 | 93,069 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918266 GB | 0,002446 | 97,441 % | 0,002459 | 97,902 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 3,16 GB solo para los pesos en 4-bit; con overhead de contexto y cache, un equipo con 8 GB de memoria unificada es el minimo practico segun la guia del autor.
- Hardware Apple Silicon soportado segun la model card: Mac mini M1 (8 GB), Mac mini M4 (16 y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB), todos con contexto de 32K.
- GPU NVIDIA: no aplicable a este artefacto MLX; para CUDA habria que usar los pesos GGUF del repo hermano o los pesos originales.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (requisito explicito de la model card); para GGUF, llama.cpp u Ollama con el repo `Xylolabs/gemma-4-E2B-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | 4.628.569.379 | 32K (guia del autor) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; 3,16 GB; KL 0,027 |
| Xylolabs/gemma-4-E2B-MLX-8bit | no disponible | 32K (guia del autor) | MLX safetensors 8-bit | Apache 2.0 | Solo texto; 4,92 GB; KL 0,0024 |
| google/gemma-4-E2B | no disponible | 128K (familia pequena) | safetensors originales | Apache 2.0 | Multimodal completo (texto, imagen, audio) |
| Xylolabs/gemma-4-E2B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Alternativa para llama.cpp/Ollama |

Los modelos comparables de otros fabricantes en el rango de 2-5B no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Este artefacto es solo de texto: las torres de vision y audio fueron eliminadas en la conversion, por lo que no puede procesar imagenes ni audio a pesar de que el modelo base si lo hace.
- La ventana de contexto practica indicada por el autor es de 32K, inferior a los 128K que declara la familia Gemma 4 para modelos pequenos; conviene verificar el comportamiento en contextos largos antes de usarlo en produccion.
- La cuantizacion 4-bit introduce degradacion medible: 92,676 % de acuerdo top-1 y KL de 0,027 frente a BF16, con un fallo en la comprobacion de respuesta (6/7). Para tareas sensibles a la precision, el 8-bit es preferible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de veracidad publicadas para este artefacto.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas: el repo no declara lista de idiomas; el soporte multilingue de la familia no esta verificado para esta cuantizacion concreta.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` y la atribucion a Google DeepMind y a Xylolabs.
- Dependencia de version: la model card fija `mlx-lm==0.32.2`; otras versiones pueden no cargar los pesos correctamente.
- Solo ejecutable en Apple Silicon; no hay soporte CUDA en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Pesos GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
