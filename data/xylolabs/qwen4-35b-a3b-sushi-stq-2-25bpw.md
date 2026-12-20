# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion de 2,25 bits por peso (bpw) del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base es un transformer MoE hibrido de Qwen con arquitectura que combina atencion lineal y atencion dispersa, ventana de contexto nativa de 1.000.000 de tokens y embeddings de n-gram, orientado a tareas agenticas de largo horizonte. El pack cuantizado incluye el tronco de lenguaje, la torre de vision, un drafter MTP y un shard `ngram-00010`, con un tamano de repo de 15,6 GB y pesos GPU de 12,106 GiB.

La relevancia de esta ficha radica en que se trata de una cuantizacion agresiva (por debajo de 4,5 bpw) pensada para equipos con memoria unificada limitada, en concreto Apple Silicon con 16-24 GB de memoria unificada. Frente al original en BF16, el pack reporta una divergencia KL media de 0,130726 y una tasa de acuerdo top-1 del 83,91% en WikiText-2, lo que supone una perdida medible pero acotada de precision. El modelo se distribuye bajo licencia Apache 2.0 y requiere el runtime `sushi` (beamivalice/sushi) para su ejecucion en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal y atencion dispersa (Qwen4), con torre de vision y drafter MTP |
| Parametros totales | 35B indicados en el nombre; recuento no verificado |
| Parametros activos | A3B indicado en el nombre (aproximadamente 3B activos); no verificado |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun el modelo base Qwen4) |
| Tipos de cuantizacion | STQ (Sushi Token Quantization) a 2,25 bpw; pack disponible tambien en 3 bpw y 4 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `ngram-00000..00009` en formato STQ PAIR1/SPEC1) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita por Qwen como un hibrido de atencion lineal y atencion dispersa disenado para eficiencia en secuencias largas, con una huella de cache drasticamente reducida que habilita la ventana nativa de 1.000.000 de tokens. La arquitectura incorpora embeddings de n-gram para mejorar la calidad sin incrementar el coste de computo ni la memoria del acelerador. El modelo es de tipo MoE (35B totales, aproximadamente 3B activos segun la nomenclatura A3B) y soporta entrada de imagen y texto (`image-text-to-text`), lo que implica una torre de vision integrada.

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible datos de numero de tokens, composicion del dataset ni uso de RLHF o DPO. La cuantizacion STQ de Xylolabs se aplica sobre el checkpoint `e45bb9529f` del modelo base e incluye el tronco de lenguaje, la torre de vision, un drafter MTP (multi-token prediction) y el shard `ngram-00010`, mientras que los shards `ngram-00000..00009` deben descargarse del repositorio upstream de Qwen. El pack esta orientado a memoria unificada de Apple Silicon en el rango de 16-24 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto nativa de hasta 1.000.000 de tokens.
- Razonamiento y tareas agenticas de largo horizonte, con niveles de esfuerzo de pensamiento diferenciados segun la documentacion del modelo base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack cuantizado.
- Generacion de codigo, incluido codigo para entregables visuales y creativos como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen4 (no detallado en la informacion del pack).
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente agentico local en Apple Silicon: el pack cabe en 16-24 GB de memoria unificada y permite ejecutar un modelo MoE de 35B con contexto de hasta 1.000.000 de tokens en un Mac, adecuado para tareas de conocimiento de largo horizonte sin depender de la nube.
- Analisis de documentos extensos: la ventana de 1.000.000 de tokens y la atencion lineal hibrida permiten procesar libros completos, bases de codigo o expedientes largos en una sola pasada con una cache de atencion reducida.
- Desarrollo frontend y prototipado visual: la torre de vision y las capacidades de codigo del modelo base permiten generar interfaces a partir de capturas o descripciones, y el drafter MTP acelera la generacion en local.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con despliegue en equipos de sobremesa sin GPU dedicada.
- Procesamiento de imagenes con preguntas en lenguaje natural: el pipeline `image-text-to-text` admite tareas de descripcion, extraccion de informacion y razonamiento sobre imagenes en entornos con memoria limitada.
- Evaluacion e investigacion de cuantizacion: el pack incluye metricas KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out, lo que lo convierte en un caso de estudio reproducible para comparar tecnicas STQ a 2,25, 3 y 4 bpw.
- Despliegue de agentes con herramientas en entornos aislados: al ejecutarse con `sushi serve` en local, permite probar flujos agenticos con function calling sin exponer datos a servicios externos.

## Benchmarks y rendimiento

Metricas de precision del pack frente al modelo base en BF16, segun la model card:

| Pack | Pesos GPU (GiB) | Shards enrutados (GB) | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 | 16,263 | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 | 12,235 | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| **Xylolabs 2.25bpw** | **12,106** | **9,215** | **0,130726** | **0,161252 / 83,91%** | **0,084552 / 87,54%** | **0,146374 / 80,66%** |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este pack ni para el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 12,106 GiB en pesos GPU y 9,215 GB en shards enrutados; el objetivo declarado es Apple Silicon con 16-24 GB de memoria unificada.
- GPU recomendadas: el runtime requerido (`sushi`, Qwen4 STQ PAIR1/SPEC1) esta orientado a Apple Silicon; no se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) en Apple Silicon, con descarga previa de los shards `ngram-00000..00009` del repositorio upstream de Qwen y verificacion con `shasum -a 256 -c ngram-upstream.sha256`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este pack cuantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B MoE (aprox. 3B activos) | 1.000.000 tokens | 2,25 bpw STQ, KL media 0,130726 | Apache 2.0 | Hugging Face, 230 descargas |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B MoE (aprox. 3B activos) | 1.000.000 tokens | 3 bpw STQ, KL media 0,072025 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B MoE (aprox. 3B activos) | 1.000.000 tokens | 4 bpw STQ, KL media 0,044292 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (aprox. 3B activos) | 1.000.000 tokens | BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw degrada la precision de forma apreciable: la tasa de acuerdo top-1 baja al 83,91% en WikiText-2 y al 80,66% en texto held-out, frente al 90,27% y 88,80% del pack de 4 bpw.
- El autor clasifica los packs por debajo de 4,5 bpw como destinados a entornos con memoria limitada, no como sustitutos del modelo en BF16.
- El pack requiere el runtime `sushi` en Apple Silicon y la descarga adicional de los shards `ngram-00000..00009` del repositorio upstream; no es un checkpoint autonomo ni compatible directamente con Transformers, vLLM o SGLang.
- Las capacidades multilingues, los sesgos conocidos y el riesgo de alucinacion no estan documentados en la informacion disponible.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los shards upstream deben verificarse por separado antes de desplegar en produccion.
- El pack incluye un drafter MTP y un shard de n-gram cuyo comportamiento en produccion no esta documentado en la informacion disponible.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-2.25bpw/
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Pack de 4 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Pack de 3 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Vision general de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
