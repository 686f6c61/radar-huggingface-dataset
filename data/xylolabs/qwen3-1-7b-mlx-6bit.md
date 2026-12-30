# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen/Qwen3-1.7B, publicada por Xylolabs el 7 de diciembre de 2026 y orientada a la libreria mlx-lm de Apple (Apple Silicon y macOS). El modelo base es un transformer causal denso de la familia Qwen3, con 1.700 millones de parametros totales (1.400 millones sin contar los embeddings), 28 capas y una ventana de contexto de 32.768 tokens.

La relevancia de esta release es de despliegue: reproduce el modelo base con una fidelidad medida frente a la referencia BF16 y libera un peso de 1,50 GB, lo que permite ejecutar Qwen3-1.7B en memoria unificada de equipos Apple sin acudir a GPU dedicadas. El autor documenta un KL de 0,005406 sobre WikiText-2 y un acuerdo top-1 del 96,82 % frente a BF16, cifras que situan a la cuantizacion de 6 bits en un punto intermedio entre la de 8 bits (1,83 GB) y la de 4 bits (0,99 GB).

El modelo base hereda las capacidades de Qwen3: conmutacion entre modo thinking y modo no thinking con etiquetas think, razonamiento, generacion de codigo, soporte de tool calling, integracion en agentes y cobertura de mas de 100 idiomas y dialectos. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA con 16 cabezas Q y 8 cabezas KV |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits en formato MLX (peso del repo: 1,50 GB) |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun el modelo base; la model card de esta release no detalla el listado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm), 1,5 GB de repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen/Qwen3-1.7B (commit del base 70d244cc86cc) a 6 bits con el formato de MLX, pensado para ejecutarse con mlx-lm sobre Apple Silicon. La arquitectura subyacente es la de Qwen3 denso: 28 capas de atencion con Grouped Query Attention (16 cabezas de query, 8 de key/value), embeddings no incluidos de 1,4B parametros y contexto de 32.768 tokens. El proceso de cuantizacion se muestra, segun el propio autor, con el proyecto tensix-bfp-gptq, aunque la model card no detalla el algoritmo exacto ni la calibracion empleada.

El modelo base Qwen3-1.7B ha sido entrenado en dos fases (pretraining y post-training) y soporta la conmutacion entre modo de razonamiento (etiquetas think) y modo directo dentro del mismo modelo. La documentacion de la release no proporciona el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Si la model card recomienda activar presence_penalty de 1,5 para mitigar repeticiones infinitas durante la generacion.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline text-generation, modelo marcado como conversational).
- Razonamiento en modo thinking, con etiquetas think, para problemas logicos, matematicos y de programacion; el usuario puede desactivarlo para respuestas mas directas.
- Generacion de codigo en lenguajes habituales y asistencia a la programacion.
- Tool calling y function calling desde el chat template de la libreria.
- Integracion en pipelines de agentes y razonamiento multi-paso.
- Capacidad multilingue del modelo base (mas de 100 idiomas), heredada de Qwen3.
- Ejecucion local en Apple Silicon mediante mlx-lm; la cuantizacion de 6 bits mantiene alta fidelidad frente a BF16 (top-1 del 96,82 % en WikiText-2 y 95,92 % en el conjunto held-out).
- Sin capacidades de vision, audio ni multimodalidad: es un modelo puramente textual.

## Casos de uso

- Asistente conversacional local en macOS: con 32.768 tokens de contexto y solo 1,5 GB de pesos, puede montarse como chatbot de escritorio sobre un MacBook con memoria unificada de 8 a 16 GB, sin GPU dedicada ni conexion a la nube.
- Generacion de codigo asistida en editor o IDE local para Apple Silicon: el modelo base Qwen3-1.7B es competitivo en tareas de programacion de baja complejidad y la cuantizacion preserva casi el 96 % del comportamiento top-1, suficiente para autocompletado y explicaciones de codigo.
- Pipelines de agentes con tool calling en prototipos: soporta function calling desde el chat template y permite orquestar llamadas a APIs locales o remotas en flujos multi-paso donde se prioriza baja latencia y bajo consumo de memoria.
- Clasificacion y extraccion estructurada de informacion en documentos largos: la ventana de 32.768 tokens permite procesar contratos, articulos o logs extensos en una sola pasada para extraer entidades y resumenes JSON.
- Traduccion y atencion al usuario multilingue en aplicaciones internas: el modelo hereda la cobertura de mas de 100 idiomas del Qwen3 base y puede atender consultas en varios idiomas sin modelos adicionales.
- Prototipado y evaluacion rapida en portatiles sin GPU: la libreria mlx-lm expone un comando de generacion en una linea y permite iterar sobre prompts y system prompts sin infraestructura de servidor.
- Educacion y demos offline: al no requerir red ni cuentas de terceros, sirve para talleres y demostraciones en equipos personales Apple, cumpliendo confidencialidad si los datos no salen del equipo.

## Benchmarks y rendimiento

La model card publica evaluaciones de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este modelo) | 1,50 GB | 0,005406 | 96,82 % | 0,006347 | 96,69 % | 0,005015 | 95,92 % |
| Xylolabs MLX 8-bit | 1,83 GB | 0,003834 | 97,25 % | 0,004314 | 97,22 % | 0,004460 | 96,55 % |
| Xylolabs MLX 4-bit | 0,99 GB | 0,096942 | 86,67 % | 0,104359 | 87,96 % | 0,095403 | 85,04 % |

El salto del 4 bits al 6 bits reduce la divergencia KL en mas de un orden de magnitud y recupera entre 9 y 11 puntos de acuerdo top-1 con coste de solo 0,51 GB adicionales. El 6 bits queda a 0,33 GB del 8 bits con una perdida media inferior a 1,5 puntos porcentuales de top-1. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco y en memoria de los pesos: 1,50 GB en formato MLX de 6 bits; la memoria efectiva durante la inferencia es ligeramente superior por el KV cache.
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No esta disenado para GPU NVIDIA, ROCm ni CPU x86 convencional, aunque puede intentarse con otras herramientas siempre que soporten MLX, lo cual no es habitual fuera de macOS.
- Cabe en equipos consume: un Mac mini con 8 GB de memoria unificada o mas puede cargar el modelo con holgura suficiente para generar con contexto moderado; con 16 GB la holgura es amplia.
- KV cache: la ventana de contexto de 32.768 tokens con 8 cabezas KV en 28 capas exige memoria adicional sustancial; para contextos muy largos conviene considerar Mac con 16 GB o mas.
- Despliegue: `mlx_lm.generate` para CLI y la API de mlx-lm para integracion en Python. No se documentan instrucciones para vLLM, TGI ni llama.cpp, que no ejecutan pesos MLX de forma nativa; Ollama si soporta MLX en versiones recentes pero la model card no lo menciona.
- Latencia y throughput: no se proporcionan cifras de generacion (tokens/s) en la informacion disponible. Como referencia general, un modelo de 1,7B con 6 bits suele ser fluido en Apple M2 o superiores, pero no se dispone de numeros verificables de esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-6bit (este) | 1,7 B (1,4 B sin embeddings) | 32.768 | MLX 6 bits, safetensors | Apache 2.0 | Pensado para Apple Silicon; KL 0,0054 vs BF16 en WikiText-2 |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7 B | 32.768 | MLX 8 bits | Apache 2.0 | 1,83 GB; KL 0,0038; mayor fidelidad, mas peso |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7 B | 32.768 | MLX 4 bits | Apache 2.0 | 0,99 GB; KL 0,097; caida notable de acuerdo top-1 |
| Qwen/Qwen3-1.7B (original) | 1,7 B | 32.768 | safetensors BF16 | Apache 2.0 | Modelo base en transformers; necesita mas memoria y hardware no Apple si usa GPU |

Frente a otras familias de tamano comparable (Llama 3.2 1B, Gemma 2 2B), la comparacion directa no se ha publicado en la informacion disponible; el modelo base Qwen3-1.7B declara mejor rendimiento que Qwen2.5 instruct en razonamiento, codigo y matematicas segun la documentacion oficial de Qwen.

## Limitaciones y advertencias

- Cuantizacion de 6 bits: implica una perdida medible frente a BF16 (aprox. 3,2 puntos de top-1 en WikiText-2 y 4,1 en held-out). Para tareas sensibles a matices conviene usar el 8 bits.
- Sesgos: se desconoce el dataset de entrenamiento del base Qwen3 y la model card no documenta sesgos verificados; hay que aplicar pruebas de sesgo propias si se usa en produccion.
- Alucinaciones: como cualquier LLM pequeno (1,7B), el riesgo de inventar datos es alto; no confiar en sus respuestas factuales sin verificacion externa.
- Repeticiones infinitas: la documentacion del base advierte explicitamente de espirales repetitivas y recomienda presence_penalty de 1,5 y parametros de muestreo cuidadosos.
- Idiomas: soporta mas de 100 idiomas segun Qwen3, pero la calidad por idioma no esta verificada en esta cuantizacion; la model card de la release no lista los idiomas concretos.
- Dependencia de plataforma: solo puede ejecutarse con libreria MLX; en entornos Linux o Windows con GPU NVIDIA es necesario el modelo base en otro formato (no se mezclan pesos entre ambos).
- Licencia Apache 2.0: permite uso comercial sin royalties; requiere cumplir las obligaciones de atribucion y conservar avisos de licencia, y no incluye garantias.
- El repositorio tiene 601 descargas y 0 likes en la fecha de redaccion: es una release reciente y poco evaluada por la comunidad, por lo que conviene ejecutar validaciones propias antes de llevarla a produccion.
- La model card no detalla el proceso de cuantizacion ni la calibracion usada; si la reproducibilidad es critica, no hay garantia de que otros metodos de cuantizacion den resultados identicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Version 8 bits de la misma familia: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Version 4 bits de la misma familia: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Fichero de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit/blob/main/BENCHMARKS.md
- Guia de la plaza de modelos de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Articulo arXiv de Qwen3: https://arxiv.org/abs/2505.09388
