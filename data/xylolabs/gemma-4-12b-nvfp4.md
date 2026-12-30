# Xylolabs/gemma-4-12B-NVFP4

## Resumen

Gemma 4 12B NVFP4 es una cuantizacion en NVFP4 de los pesos de google/gemma-4-12B, publicada por Xylolabs. El modelo base es el Gemma 4 12B Unified de Google DeepMind, un modelo multimodal de arquitectura "unificada" (sin encoders externos separados) que procesa texto, imagen, video y audio y devuelve texto. Es la variante intermedia de la familia Gemma 4, que incluye los tamanos E2B, E4B, 12B, 26B A4B y 31B.

La cuantizacion de Xylolabs aplica NVFP4 (4 bits) solo a los pesos feed-forward del modelo de lenguaje (esquema W4A16); atencion, embeddings, vision, audio y todas las activaciones permanecen en BF16. El resultado son 11,71 GB de pesos con una divergencia KL media de 0,02921 respecto a BF16 y un 93,87 % de acuerdo top-1, aproximadamente la mitad de la degradacion de una cuantizacion RTN de referencia.

Su relevancia practica es que empaqueta un modelo multimodal de 12B en unos 12 GB de pesos, lo que permite ejecutarlo en GPU de 24 GB (por ejemplo, una RTX 4090 o una DGX Spark) mediante vLLM con el backend `modelopt_fp4`, con una ventana de contexto de hasta 32.768 tokens en la configuracion documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (modelo base: gemma4_unified); segun la documentacion del modelo base, la familia Gemma 4 incluye variantes Dense y Mixture-of-Experts |
| Parametros totales | 12B (tamano nominal del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (el autor de la cuantizacion no documenta si esta variante es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada de vLLM; el modelo base Gemma 4 admite hasta 256K segun la documentacion de Google |
| Tipos de cuantizacion | NVFP4, esquema W4A16: pesos feed-forward en 4 bits; atencion, embeddings, vision, audio y activaciones en BF16; cuantizacion realizada con modelopt |
| Idiomas soportados | No disponible en la informacion del repo; la documentacion del modelo base indica soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 (coincide con google/gemma-4-12B) |
| Formato de pesos | safetensors (3 archivos de pesos, 11,7 GB en total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 Unified en configuracion de 12B. Segun la documentacion de Google, el modelo es multimodal nativo y sin encoders separados: procesa texto, imagen con soporte de relacion de aspecto y resolucion variables, video y audio, y genera texto. La familia Gemma 4 contempla variantes Dense y MoE; la tarjeta de esta cuantizacion no especifica a que variante corresponde el 12B.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible; solo se cita el informe tecnico en arXiv (2607.02770). En cuanto al proceso propio de la cuantizacion, Xylolabs aplica NVFP4 solo a los pesos feed-forward del modelo de lenguaje, manteniendo atencion, embeddings, componentes de vision y audio y activaciones en BF16. La evaluacion de calidad compara contra BF16 sobre 80 bloques de WikiText-2, 39 bloques de chat y 40 bloques reservados de 512 tokens, y frente a una linea base RTN W4A16 del mismo tamano.

## Capacidades

- Generacion de texto y razonamiento, con modos de pensamiento configurables (el modelo base usa etiquetas think internamente).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de video y de audio de forma nativa (sin encoders externos), segun la documentacion del modelo base.
- Generacion de codigo y matematicas (capacidades declaradas para la familia Gemma 4; sin evaluacion especifica en esta cuantizacion).
- Salida exclusivamente de texto; el pipeline declarado es image-text-to-text.
- Razonamiento multilenguaje: el modelo base soporta mas de 140 idiomas; los idiomas concretos de esta cuantizacion no estan verificados.
- Compatible con endpoints estandar de transformers y con el backend `modelopt_fp4` de vLLM.
- Soporte de tool calling y agentes: no documentado de forma especifica en la informacion disponible.

## Casos de uso

- Asistente multimodal en escritorio: ejecutar el modelo en una GPU de 24 GB (RTX 4090 o DGX Spark) para responder preguntas sobre imagenes y audio locales con una ventana de 32K tokens, sin depender de la nube.
- Analisis de documentos con tablas y figuras: combinar entrada de imagen y texto para extraer datos estructurados de capturas y graficos en un pipeline `image-text-to-text` gestionado por vLLM.
- Transcripcion y resumen de audio: aprovechar la entrada de audio nativa del modelo base para resumir grabaciones o generar actas, ya que audio sigue en BF16 y conserva la precision original.
- Atencion al cliente multi-turno: conversaciones largas de hasta 32.768 tokens con el perfil de chat evaluado (KL de 0,01694 frente a BF16), el mas favorable de los tres dominios medidos.
- Despliegue con ahorro de VRAM: servir un modelo de 12B con solo 11,7 GB de pesos y 2,0 GB de cache para 32K de contexto, reduciendo el coste de inferencia frente a una version BF16.
- Evaluacion e investigacion en cuantizacion: usar los scripts y los resultados publicados (BENCHMARKS.md, accuracy-by-size.csv) como referencia reproducible de calibracion NVFP4 frente a RTN.
- Procesamiento local de video: analizar fotogramas con la entrada de video del modelo base en entornos con hardware de gama de consumo alto.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente a BF16, medida en PyTorch sobre una NVIDIA DGX Spark, con bloques de 512 tokens:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservados | KL media | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,71 GB | 0,03382 | 0,01694 | 0,03688 | 0,02921 | 93,87 % |
| RTN-baseline (W4A16) | 11,71 GB | 0,06466 | 0,04149 | 0,06658 | 0,05758 | 91,27 % |

Perplejidad en vLLM 0.34.0 sobre NVIDIA DGX Spark:

| Configuracion | Perplejidad WikiText-2 | Perplejidad reservados |
|---|---:|---:|
| Xylolabs NVFP4 | 9,6 | 9,7 |
| BF16 | 9,4 | 9,6 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Las cifras anteriores miden solo fidelidad de la cuantizacion respecto al modelo base.

## Requisitos de hardware

- VRAM: 11,7 GB de pesos mas 2,0 GB de cache para un contexto de 32K; con los buffers de vLLM el autor recomienda planificar una GPU de 24 GB.
- GPUs recomendadas: NVIDIA DGX Spark (probada por el autor con vLLM 0.34.0 y `--gpu-memory-utilization 0.2`); cualquier GPU NVIDIA con soporte de vLLM y al menos 24 GB de VRAM.
- GPU de consumo: cabe en una RTX 4090 de 24 GB; las GPU de consumo con 16 GB no dejarian margen para cache y buffers con 32K de contexto.
- Despliegue: vLLM es la opcion documentada (`--quantization modelopt_fp4`); tambien es compatible con transformers. No se mencionan conversion a GGUF ni soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-NVFP4 | 12B | 32K configurado (hasta 256K en el base) | NVFP4 + safetensors | Apache 2.0 | KL media de 0,02921 frente a BF16 |
| google/gemma-4-12B (BF16) | 12B | Hasta 256K | safetensors BF16 | Apache 2.0 | Referencia de precision; mayor uso de VRAM que la version NVFP4 |
| RTN-baseline W4A16 (mismo base) | 12B | No disponible | safetensors 4 bits | Apache 2.0 | Mismo tamano (11,71 GB) con peor KL (0,05758) y 91,27 % top-1 |
| Gemma 4 26B A4B / 31B | 26B MoE / 31B | Hasta 256K | safetensors | Apache 2.0 | Otras variantes de la familia; fuera del presupuesto de 24 GB |

## Limitaciones y advertencias

- La cuantizacion W4A16 degrada ligeramente la salida: KL media de 0,02921 y acuerdo top-1 del 93,87 % frente a BF16; no es intercambiable sin perdidas en tareas sensibles.
- Solo los pesos feed-forward estan en 4 bits; el resto permanece en BF16, por lo que el ahorro de VRAM no es el de una cuantizacion completa a 4 bits.
- El repositorio se reemplazo el 2026-12-29 con pesos, indice, `config.json` y `hf_quant_config.json` mas precisos; descargas anteriores estan desactualizadas.
- La cuantizacion requiere backend `modelopt_fp4` en vLLM; otros entornos (llama.cpp, GGUF) no estan soportados en la documentacion.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar del modelo base Gemma 4, pueden presentar sesgos propios de dicho entrenamiento.
- Riesgo de alucinacion: no evaluado de forma especifica para esta cuantizacion.
- Idiomas: aunque el modelo base cubre mas de 140 idiomas, el autor no publica evaluacion multilingue de la version cuantizada.
- La etiqueta apache-2.0 coincide con la del modelo base; conviene revisar la licencia de Gemma 4 publicada por Google para usos comerciales concretos.

## Enlaces

- Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados brutos: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/blob/main/accuracy-by-size.csv
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Organizacion en GitHub: https://github.com/google-gemma
