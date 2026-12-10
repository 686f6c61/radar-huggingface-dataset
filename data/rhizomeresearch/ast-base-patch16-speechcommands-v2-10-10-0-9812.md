# RhizomeResearch/ast-base-patch16-speechcommands-v2-10-10-0-9812

## Resumen

El modelo `ast-base-patch16-speechcommands-v2-10-10-0-9812` es una conversion al ecosistema JAX/Equinox (mediante la libreria Meristax) de los pesos de `MIT/ast-finetuned-speech-commands-v2`, un Audio Spectrogram Transformer (AST) afinado para clasificacion de palabras clave en audio. Lo desarrolla RhizomeResearch como parte de su libreria Meristax de modelos multimodales, y el trabajo original del AST corresponde a Yuan Gong, Yu-An Chung y James Glass (MIT CSAIL), publicado en Interspeech 2021.

AST es el primer clasificador de audio puramente basado en atencion, sin convoluciones: divide un espectrograma log-Mel de 128 bins en parches solapados de 16x16 y los procesa con una arquitectura Vision Transformer inicializada con pesos de ImageNet. Este checkpoint concreto parte del modelo afinado sobre Speech Commands V2 (35 palabras clave) y cuenta con 85.395.491 parametros (unos 85 millones), un tamano contenido que lo hace apto para inferencia en CPU y GPUs de consumo.

La relevancia de esta publicacion es fundamentalmente de infraestructura: ofrece los pesos del AST en formato safetensors con layout de parametros nativo de JAX/Equinox, con verificacion SHA-256 de cada fichero, lo que facilita su uso en pipelines de JAX sin necesidad de conversion manual desde PyTorch. No obstante, se trata de una conversion independiente, no de un lanzamiento oficial de los autores originales, y el modelo esta especializado exclusivamente en clasificacion de audio, no en generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), ViT base patch16, sin convoluciones |
| Parametros totales | 85.395.491 (aproximadamente 85,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no generativo; entrada: espectrograma log-Mel de 128 bins) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cargar con `dtype=` en Meristax) |
| Idiomas soportados | no disponible (clasificacion de audio, no texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamano del checkpoint | 341,6 MB |
| Libreria | meristax (JAX/Equinox) |
| Pipeline | audio-classification |
| Modelo base | MIT/ast-finetuned-speech-commands-v2 |

## Arquitectura y entrenamiento

El AST es un transformer puro de tipo Vision Transformer adaptado a audio. La entrada es un espectrograma log-Mel de 128 bins que se trocea en parches de 16x16 con solapamiento (stride 10 en ambas dimensiones, de ahi la nomenclatura `10-10` del identificador), generando una secuencia de tokens que se procesa con atencion multi-cabeza. La inicializacion de los pesos del transformer parte de un ViT preentrenado en ImageNet, lo que acelera la convergencia y mejora el rendimiento frente a un entrenamiento desde cero. El modelo base `MIT/ast-finetuned-speech-commands-v2` fue afinado sobre Speech Commands V2, un dataset de 35 palabras clave pronunciadas por multiples hablantes.

Los detalles concretos del entrenamiento original (numero de tokens de audio, composicion exacta del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Al tratarse de un clasificador, no aplican tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la conversion de los pesos al layout de parametros de JAX/Equinox y su almacenamiento en safetensors, con carga que evita la asignacion previa de pesos aleatorios y verifica la integridad de cada fichero mediante SHA-256. El modelo procesa un ejemplo no batcheado por llamada; para lotes se usa `jax.vmap`.

## Capacidades

- Clasificacion de audio en 35 clases de palabras clave (Speech Commands V2).
- Procesamiento de espectrogramas log-Mel de 128 bins como entrada.
- Arquitectura sin convoluciones, basada exclusivamente en atencion.
- Carga directa en precision alternativa o en acelerador mediante los argumentos `dtype=` y `device=`.
- Compatibilidad con batching mediante `jax.vmap`.
- Verificacion de integridad de pesos por SHA-256 en la carga.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (opera sobre audio, no sobre texto).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Deteccion de palabras clave en dispositivos embebidos: con unos 85 M de parametros y un checkpoint de 341,6 MB, el modelo cabe en hardware con recursos limitados para activacion por voz ("si", "no", "stop", etc.) en asistentes domesticos o wearables.
- Preprocesado de pipelines de voz: clasificar segmentos de audio en categorias de palabra clave antes de enviarlos a un ASR completo, reduciendo coste computacional en sistemas de transcripcion.
- Moderacion de audio en tiempo real: identificar palabras clave concretas en streams de audio para disparar alertas o filtros en plataformas de contenido.
- Investigacion en representaciones de audio: servir como baseline reproducible en JAX para comparar tecnicas de clasificacion de audio sin depender de PyTorch.
- Prototipado rapido en JAX: integrar el modelo en flujos de experimentacion con JIT y vmap propios del ecosistema JAX, aprovechando la carga verificada de pesos.
- Educacion y docencia: ejemplo compacto de transformer aplicado a audio para cursos de deep learning, con pesos ligeros y licencia permisiva.
- Benchmarking de infraestructura: validar pipelines de despliegue JAX/Equinox con un modelo pequeno y de comportamiento conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (85 M de parametros, aproximadamente 342 MB de pesos); en fp16/bf16 aproximadamente 171 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU y aceleradores tipo Apple Silicon o TPU.
- Opciones de despliegue: libreria Meristax (JAX/Equinox) como via principal; al ser una conversion de pesos, tambien es posible usar los pesos originales de `MIT/ast-finetuned-speech-commands-v2` en PyTorch/Transformers si se prefiere ese ecosistema.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ast-base-patch16-speechcommands-v2-10-10-0-9812 (este) | 85,4 M | espectrograma log-Mel 128 bins | Clasificacion de 35 palabras clave | BSD 3-Clause | Hugging Face (Meristax, JAX) |
| MIT/ast-finetuned-speech-commands-v2 | no disponible | espectrograma log-Mel 128 bins | Clasificacion de 35 palabras clave | BSD 3-Clause | Hugging Face (PyTorch/Transformers) |
| MIT/ast-finetuned-audioset-10-10-0.4593 | no disponible | espectrograma log-Mel 128 bins | Clasificacion de 527 clases de AudioSet | BSD 3-Clause | Hugging Face (PyTorch/Transformers) |

La comparativa se limita a variantes del mismo AST porque no se dispone de datos de rendimiento de otros clasificadores de audio en la informacion proporcionada. La diferencia principal entre este checkpoint y el de MIT es el ecosistema (JAX/Equinox frente a PyTorch) y el formato de pesos, no la arquitectura ni el dataset de afinado.

## Limitaciones y advertencias

- Sesgos conocidos: al estar afinado sobre Speech Commands V2, el modelo puede rendir peor con acentos, idiomas o condiciones acusticas poco representadas en ese dataset.
- Riesgo de clasificacion erronea: es un clasificador de 35 clases cerradas; cualquier audio fuera de ese vocabulario se asignara a una de las clases disponibles, sin opcion de rechazo explicita.
- Limitacion de idioma: el vocabulario de palabras clave esta en ingles (Speech Commands V2); no es un modelo multilingue.
- Restricciones de licencia: BSD 3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de no endoso; el modelo es una conversion independiente y no cuenta con el respaldo de los autores originales.
- Caveat de produccion: es una conversion no oficial; conviene validar la equivalencia numerica frente al checkpoint original de MIT antes de desplegar en produccion.
- Sin benchmarks publicados: no hay datos de rendimiento verificables en la informacion disponible para este checkpoint concreto.
- No apto para tareas generativas: no genera texto, no hace tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/ast-base-patch16-speechcommands-v2-10-10-0-9812
- Modelo base: https://huggingface.co/MIT/ast-finetuned-speech-commands-v2
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio original AST: https://github.com/YuanGongND/ast
- Paper AST (arXiv): https://arxiv.org/abs/2104.01778
- DOI Interspeech 2021: https://doi.org/10.21437/Interspeech.2021-698
- Licencia upstream: https://github.com/YuanGongND/ast/blob/master/LICENSE
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
