# Xylolabs/Hy4.1-flash-MLX-3bit

## Resumen
Hy4.1-flash-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal Hy4.1-flash de Tencent, realizada por Xylolabs a partir de los pesos BF16 de la revision `0db369642c` y destinada al runtime oMLX. El modelo base acepta texto e imagenes como entrada, genera texto y combina un backbone de lenguaje de 42 capas con un total de 220B parametros (incluidos 64B de parametros Engram) y solo 12B activos por token. Su relevancia practica es el ahorro de memoria: el paquete pasa de 440,6 GB en BF16 a 113,2 GB, lo que hace viable la inferencia en una unica GPU H200 de 141 GB.

La cuantizacion introduce una divergencia medible frente al modelo original: la divergencia KL sobre las propias respuestas del modelo BF16 es de 0,0637 (frente a 0,018 de la variante de 4 bits, que ocupa 131,8 GB), con un acierto Top-1 del 94,8%. La ficha documenta explicitamente el comportamiento en oMLX 0.8.9 sobre MLX CUDA 0.32.5 y una H200, con avisos sobre limites de contexto en memoria y sobre el troceado de prompts.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje de 42 capas: 1 capa densa feed-forward y 41 capas MoE, con Hyper-Connections de identidad (iHC); multimodal texto+imagen a texto |
| Parametros totales | 220B (incluye 64B de parametros Engram), segun el modelo base |
| Parametros activos | 12B por token (MoE) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en esta cuantizacion se probo con exito hasta 8.427 tokens y fallo por memoria con 94.827 tokens en una H200 de 141 GB (no se probaron longitudes intermedias) |
| Tipos de cuantizacion | 3 bits (MLX); existe variante de 4 bits del mismo autor |
| Idiomas soportados | Ingles y chino (segun la model card del modelo base y los tags); las pruebas de fidelidad usan preguntas en ingles y coreano |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other", `tencent-hy-license`) |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo base Hy4.1-flash es un modelo MoE multimodal de 220B parametros totales con 12B activos por token. El backbone de lenguaje tiene 42 capas: una capa densa feed-forward y 41 capas Mixture-of-Experts, con Hyper-Connections de identidad (iHC) para el intercambio de informacion entre capas. Incorpora 64B de parametros Engram dentro del total y acepta nativamente entradas de texto e imagen. La model card del modelo base menciona que el modelo "piensa" antes de responder y que este comportamiento se desactiva con `reasoning_effort: no_think`.

Esta version concreta no se ha reentrenado: es una cuantizacion post-entrenamiento a 3 bits generada por Xylolabs desde los pesos BF16 (revision `0db369642c`) con su herramienta de cuantizacion (el repositorio referenciado `tensix-bfp-gptq`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El modelo base documenta decodificacion especulativa mediante DFly2.1, asi como soporte de vLLM y SGLang en su distribucion original.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento activado por defecto y desactivable mediante `chat_template_kwargs`.
- Entrada multimodal texto-imagen: la model card indica que el modelo acepta texto e imagenes; la bateria de comprobaciones incluyo una tarea con dos imagenes.
- Tool calling / function calling: una de las 11 tareas de comprobacion consistio en una llamada a herramienta.
- Razonamiento multi-paso orientado a agentes y a uso de ordenador (la documentacion del modelo base incluye secciones de "computer use" y desarrollo frontend).
- Contexto largo: hasta 1M tokens en el modelo base; en la practica, el limite lo marca la memoria disponible.
- Capacidades multilingues: ingles y chino como idiomas declarados.
- Compatibilidad con la API OpenAI de oMLX en `http://localhost:8000/v1`.

## Casos de uso
- Asistente conversacional multimodal en local: el modelo procesa texto e imagenes en el mismo hilo y mantiene conversaciones multi-turno, lo que permite desplegar una alternativa autoalojada a APIs comerciales en entornos con requisitos de privacidad.
- Analisis de documentos con imagenes: capturas de pantalla, diagramas o paginas escaneadas pueden acompanar a una pregunta de texto, con la ventaja de que el paquete de 113,2 GB cabe en una H200 unica.
- Automatizacion con tool calling: las pruebas validan al menos una llamada a herramienta, de modo que el modelo puede integrarse en flujos que consulten APIs o ejecuten funciones dentro de un pipeline de agentes.
- Agentes de uso de ordenador y desarrollo frontend: el modelo base documenta mejoras especificas en computer use y frontend development, lo que lo hace adecuado para prototipado de interfaces y tareas de interaccion con el navegador.
- Evaluacion de inferencia en hardware de un solo nodo: con 113,2 GB de pesos, equipos con una H200 (141 GB) pueden servir el modelo sin paralelismo de tensor, reduciendo la complejidad operativa.
- Experimentacion con modelos de razonamiento: el modo de pensamiento se puede activar o desactivar por peticion, lo que facilita comparar coste y calidad en tareas de razonamiento en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las metricas de fidelidad de la cuantizacion publicadas por el autor:

| Metrica | Valor |
|---|---|
| KL, respuestas propias (120 preguntas, ingles y coreano, sin thinking) | 0,0637 |
| KL, WikiText-2 | 0,1027 |
| KL, texto coreano y de codigo apartado dentro de un turno de chat | 0,0928 |
| KL, thinking activado (40 respuestas) | 0,0612 |
| Top-1 (coincidencia de token con el BF16) | 94,8 % |
| Tareas cortas superadas | 10 de 11 |
| Tamano de pesos | 113,2 GB (frente a 440,6 GB en BF16 y 131,8 GB en 4 bits) |

La unica comprobacion fallida fue una pregunta sobre un prompt de unos 95.000 tokens, que agoto la memoria de la H200.

## Requisitos de hardware
- VRAM estimada: 113,2 GB solo para los pesos, a los que se suma el coste del contexto; según la model card, "los pesos ocupan 113,2 GB de memoria y el contexto viene por encima".
- GPU validadas: una NVIDIA H200 de 141 GB con MLX CUDA 0.32.5 y oMLX 0.8.9. No hay datos de otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo actual con 113,2 GB de pesos; el autor recomienda usar la variante de 4 bits solo si hay memoria suficiente (131,8 GB) y esta 3 bits cuando no.
- Despliegue: oMLX 0.8.9 o superior con `omlx serve --model-dir`; el modelo base soporta ademas vLLM, SGLang y Transformers, y tiene cuantizaciones propias para esos runtimes.
- Nota operativa: los prompts se enviaron en fragmentos de 2.048 tokens en lugar de los 4.096 que usa oMLX, porque MLX CUDA 0.32.5 no admite fragmentos mayores.
- No se ha ejecutado en Mac (aunque MLX es originariamente un runtime de Apple Silicon).
- Latencia y throughput: no disponibles en la documentacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-3bit (esta version) | 220B totales / 12B activos | 1M en el base; probado hasta 8.427 tokens en H200 | 113,2 GB | Tencent Hy License 1.0 | Hugging Face, runtime oMLX |
| Hy4.1-flash-MLX-4bit | 220B / 12B activos | Igual que el base | 131,8 GB | Tencent Hy License 1.0 | Hugging Face, runtime oMLX |
| Hy4.1-flash BF16 (tencent/Hy4.1-flash) | 220B / 12B activos | 1M | 440,6 GB | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit; vLLM, SGLang, Transformers |

Frente a la version de 4 bits, la 3 bits ocupa 18,6 GB menos pero empeora la divergencia KL de 0,018 a 0,064. Otros modelos comparables de la misma categoria y tamano: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 3 bits introduce perdida de calidad apreciable: KL de 0,064 frente a 0,018 de la variante 4 bits en las respuestas propias del modelo, con un Top-1 del 94,8 %.
- El contexto efectivo esta limitado por la memoria: un prompt de 94.827 tokens provoco fallo por memoria en una H200 de 141 GB, y no se caracterizo ningun punto intermedio entre 8.427 y 94.827 tokens.
- Fragmentos de prompt mayores de 2.048 tokens no funcionan en MLX CUDA 0.32.5; hay que ajustar el chunking.
- Solo validado en oMLX 0.8.9 con MLX CUDA 0.32.5 y una H200; no hay pruebas en macOS ni en otros aceleradores.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos para esta cuantizacion; al tratarse de un modelo de razonamiento con modo thinking, el consumo de tokens puede aumentar de forma notable si no se desactiva.
- Idiomas: solo ingles y chino estan declarados oficialmente; el coreano aparece en las pruebas de fidelidad, pero no como idioma soportado.
- Licencia: Tencent Hy License, Version 1.0, con condiciones propias distintas de las licencias permisivas habituales; es necesario revisar el archivo LICENSE y el NOTICE antes de un uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado por la plataforma.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Runtime oMLX: https://github.com/jundot/omlx
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Metricas detalladas de cuantizacion: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit/blob/main/accuracy-by-size.csv
