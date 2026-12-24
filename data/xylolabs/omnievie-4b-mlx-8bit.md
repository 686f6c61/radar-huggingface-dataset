# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B es un modelo de retrieval multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab, construido sobre Qwen3.5 con capas de atencion bidireccional completa. Su proposito es unificar la recuperacion de texto, imagenes, documentos y video en un unico checkpoint, resolviendo el problema de tener que mantener modelos separados para cada modalidad y granularidad de busqueda. Segun la model card, ocupa el puesto numero 1 en el MMEB-Leaderboard (excluyendo audio) en 190 tareas.

La version reseñada aqui, Xylolabs/OmniEVIE-4B-MLX-8bit, es una conversion a formato MLX con cuantizacion de 8 bits de tencent/OmniEVIE-4B, orientada a ejecucion en Apple Silicon. El repositorio ocupa 5,2 GB y la model card indica que cabe en cualquier Mac con 16 GB de memoria unificada a un contexto de 8K tokens. La relevancia actual radica en que permite ejecutar localmente un modelo de retrieval multimodal de alto rendimiento sin GPU dedicada.

El modelo expone dos modos de recuperacion: un modo Full con tokens de 2048 dimensiones sin comprimir, y un modo Compressed que destila cada documento en como maximo 128 vectores de 64 dimensiones en int8 (menos de 9.472 bytes por registro), manteniendo puntuaciones cercanas al modo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atencion bidireccional completa; modelo de embeddings multi-vector con late interaction (MaxSim) |
| Parametros totales | 4,5B (segun la model card del modelo base; el recuento del repo MLX no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens de contexto operativo segun la model card (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | 8 bits (esta version); tambien existe una version de 4 bits de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

OmniEVIE-4B se construye sobre Qwen3.5 con capas de atencion bidireccional completa, lo que permite representaciones de contexto completo en lugar de la atencion causal tipica de los modelos generativos. Incorpora una innovacion denominada Prefix-MRL (proyeccion Matryoshka) que permite truncar las dimensiones de los vectores a 64, 128 hasta 1024 sin reentrenar, y un mecanismo de clustering espacio-temporal llamado ST-HAC (spatio-temporal Ward clustering). Ademas, incluye una puerta de saliencia de consulta aprendida (query_gate.safetensors) que pondera terminos de la consulta.

El modelo opera con late interaction al estilo ColBERT: codifica consultas y documentos como multi-vectores y calcula la similitud mediante MaxSim. Para el modo comprimido, destila cada documento en hasta 128 vectores de 64 dimensiones en int8. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion a MLX y la cuantizacion de 8 bits han sido realizadas por Xylolabs; la model card indica unicamente que convirtieron los pesos a MLX y los cuantizaron.

## Capacidades

- Recuperacion de texto, imagenes, documentos y video en un unico modelo (retrieval multimodal).
- Embeddings multi-vector con late interaction mediante la funcion maxsim.
- Vectores Matryoshka truncables a 64, 128, 256, 512 o 1024 dimensiones.
- Modo Full con tokens de 2048 dimensiones sin comprimir y modo Compressed con hasta 128 vectores de 64D en int8.
- Puerta de saliencia de consulta aprendida para ponderar terminos relevantes de la query.
- Trazabilidad de cada resultado de busqueda hasta la region de pagina o al segundo del video.
- Procesado de imagenes y paginas de documentos (el ejemplo de la model card usa imagenes de paginas y consultas en texto).
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de feature-extraction).
- Capacidad multilingue: no disponible (idiomas no especificados).

## Casos de uso

- Busqueda documental sobre PDFs y paginas escaneadas: el modelo codifica paginas como imagenes y consultas como texto, y la model card demuestra su uso en ViDoRe V3 con 1.360 paginas y 1.290 consultas. Es adecuado porque permite recuperar paginas sin OCR previo.
- Busqueda en videotecas: el mecanismo de trazabilidad devuelve el segundo exacto del video donde aparece una respuesta, util para archivos de dos minutos o mas segun la descripcion del modelo.
- Recuperacion visual en produccion local en macOS: al ejecutarse en MLX sobre Apple Silicon, permite desplegar busqueda de imagenes o documentos en un Mac de 16 GB sin servidor GPU.
- Lotes de recuperacion a escala de millones de registros: con el modo comprimido (8,82 GiB por 1 millon de registros y barrido de un millon en 54,2 ms sobre un hilo de CPU segun la model card), es adecuado para indices de gran tamano en memoria.
- Sistemas RAG multimodales: puede usarse como retriever para pipelines de generacion aumentada, indexando paginas, imagenes y texto con un solo encoder y devolviendo multiples pasajes candidatos.
- Busqueda de imagenes por descripcion textual: el benchmark MSCOCO_t2i hit@1 de 80,2 con 2048 dimensiones MaxSim indica rendimiento directo en recuperacion texto-a-imagen.
- Busqueda de preguntas factuales en bases de conocimiento: Wiki-SS-NQ hit@1 de 85,6 con el formato 8-bit, aplicable a motores de问答 sobre Wikipedia o corpora similares.

## Benchmarks y rendimiento

Datos publicados en la model card para el formato MLX 8-bit, con vectores de 2048 dimensiones completas y MaxSim:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| ViDoRe V3 CS nDCG@10 (1.360 paginas, 1.290 consultas) | 80,10 | 79,89 |
| MSCOCO_t2i hit@1 (1.000 consultas) | 80,2 | 80,6 |
| Wiki-SS-NQ hit@1 (1.000 consultas) | 85,6 | 85,4 |
| Similitud coseno de tokens de query con Tencent fp32 | 0,9948 | 0,9356 |
| Similitud coseno de tokens de pagina con Tencent fp32 | 0,9526 | 0,8860 |
| Tamano del repositorio | 5,15 GB | 3,36 GB |

Puntuaciones del modelo original OmniEVIE-4B citadas en la model card; las tareas del MMEB-Leaderboard no estan desglosadas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 5,15 GB de pesos en MLX 8-bit; la model card indica que cabe en cualquier Mac con 16 GB de memoria unificada a 8K tokens de contexto.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (Mac); GPU NVIDIA no son compatibles con el formato MLX, por lo que para esas plataformas habria que usar el modelo base en safetensors de PyTorch.
- Cabe en GPU consumer: si, en Macs con al menos 16 GB de memoria unificada; el modelo base de 4,5B en fp32 no cabe en tarjetas consumer de 8-12 GB sin cuantizar.
- Opciones de despliegue: mlx-vlm con el cliente omnievie-mlx (version v0.1.2 indicada en la model card); para el modelo base, la libreria y CLI del repositorio Tencent/OmniEVIE. vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible para el formato MLX 8-bit; la model card cita 54,2 ms para barrer un millon de registros en modo comprimido sobre un hilo de CPU, y 8,82 GiB de ocupacion por millon de registros en ese modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B-MLX-8bit | 4,5B | 8K | ViDoRe V3 CS nDCG@10 80,10; MSCOCO t2i 80,2; Wiki-SS-NQ 85,6 | Apache 2.0 | MLX safetensors 8-bit |
| Xylolabs OmniEVIE-4B-MLX-4bit | 4,5B | 8K | ViDoRe V3 CS nDCG@10 79,89; MSCOCO t2i 80,6; Wiki-SS-NQ 85,4 | Apache 2.0 | MLX safetensors 4-bit |
| tencent/OmniEVIE-4B (fp32 original) | 4,5B | no disponible | Top 1 MMEB (no audio); puntuaciones Full 60,68 y Compressed 60,06 | Apache 2.0 | safetensors PyTorch |

Otras alternativas de retrieval multimodal de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo devuelve embeddings y puntuaciones de similitud.
- El contexto practico indicado por la model card es de 8K tokens en Mac de 16 GB; no se detalla el contexto nativo maximо.
- Los idiomas soportados no estan especificados; no se puede asumir cobertura multilingue.
- La cuantizacion de 8 bits introduce una divergencia frente al fp32 original (coseno de pagina 0,9526), ligeramente superior a la deseable para tareas de recuperacion muy sensible.
- Licencia Apache 2.0 con NOTICE de Tencent: requiere conservar el aviso de copyright; favorable para uso comercial.
- El recuento de parametros del repositorio MLX no esta verificado; los 4,5B provienen de la model card del modelo base.
- Riesgo de alucinacion: no aplica como tal al ser un modelo de embeddings, pero los resultados de busqueda dependen de la calidad del indice y pueden devolver pasajes erroneos con alta puntuacion.
- Compatibilidad limitada al ecosistema MLX/Apple Silicon; no se han publicado resultados de benchmarks para el formato 8-bit en hardware NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Version 4-bit: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-8bit/
- Repositorio omnievie-mlx: https://github.com/XylolabsInc/omnievie-mlx
- Repositorio Tencent/OmniEVIE: https://github.com/Tencent/OmniEVIE
- Technical report arXiv: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
