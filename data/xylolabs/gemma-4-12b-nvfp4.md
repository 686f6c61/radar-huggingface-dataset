# Xylolabs/gemma-4-12B-NVFP4

## Resumen
Xylolabs/gemma-4-12B-NVFP4 es una cuantizacion NVFP4 (punto flotante de 4 bits de NVIDIA) del modelo multimodal google/gemma-4-12B, publicada por Xylolabs. El modelo base es un transformer denso de 12.000 millones de parametros desarrollado por Google DeepMind dentro de la familia Gemma 4, con arquitectura "unified" sin codificadores separados: procesa texto, imagen, audio y video de forma nativa y genera texto. Su ventana de contexto alcanza los 256.000 tokens y mantiene soporte multilingue en mas de 140 idiomas.

La version NVFP4 reduce el peso del repositorio a 11,71 GB, lo que permite ejecutar el modelo en una unica GPU con soporte para FP4, como una NVIDIA H200 o Blackwell, con una degradacion de calidad medida (KL medio de 0,033 en W4A16 y de 0,085 en W4A4 frente a la referencia BF16). Es relevante porque combina multimodalidad nativa, ventana de contexto muy amplia y modo de razonamiento configurable en un tamano desplegable en estaciones de trabajo y GPUs de consumo de gama alta.

El modelo se distribuye con licencia Apache 2.0, la misma del modelo base, y esta pensado para despliegue local y en servidores con vLLM mediante el backend modelopt_fp4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global), p-RoPE y claves/valores unificados en capas globales; multimodal unificada sin codificadores externos |
| Parametros totales | 12B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), cuantizacion realizada con NVIDIA ModelOpt |
| Idiomas soportados | Mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 11,7 GB) |

## Arquitectura y entrenamiento
El modelo base, google/gemma-4-12B, emplea una arquitectura transformer densa con atencion hibrida que intercala capas de atencion local de ventana deslizante con capas de atencion global, garantizando que la ultima capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La variante "Unified" integra la comprension de texto, imagen, audio y video de forma nativa, sin codificadores separados, lo que reduce el tamano de despliegue.

La cuantizacion NVFP4 la realiza Xylolabs sobre el checkpoint `1a2c772939` de google/gemma-4-12B mediante NVIDIA ModelOpt, generando pesos de 4 bits con dos variantes de activacion (W4A16 y W4A4). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base en la informacion proporcionada. La model card menciona razonamiento con modos de pensamiento configurables y soporte nativo del rol `system` como innovaciones de la familia Gemma 4.

## Capacidades
- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal nativa: texto, imagen con soporte de relacion de aspecto y resolucion variables, video y audio (audio nativo en los modelos E2B, E4B y 12B).
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de programacion.
- Soporte nativo de function calling y capacidades agenticas para flujos autonomos de varios pasos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Salida exclusivamente de texto (pipeline image-text-to-text).

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto largo gracias a su ventana de 256K tokens, y el rol `system` nativo permite fijar politicas y tono de forma controlada.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o capturas mediante la entrada de imagen con resolucion variable, combinada con razonamiento sobre el texto extraido.
- Transcripcion y comprension de audio local: al integrar audio de forma nativa sin codificadores externos, permite resumir reuniones o clasificar llamadas en entornos sin conexion.
- Generacion de codigo en produccion: el soporte de function calling y las mejoras en benchmarks de programacion lo hacen apto para asistentes de codigo integrados en pipelines de CI/CD mediante vLLM.
- Agentes autonomos de varios pasos: el modo de razonamiento configurable y el function calling nativo permiten orquestar tareas con llamadas a herramientas encadenadas.
- Despliegue en estacion de trabajo con una sola GPU: la cuantizacion NVFP4 de 11,71 GB permite servir el modelo en una unica GPU compatible con FP4, con una fidelidad medida de 93,30% de Top-1 en W4A16.
- Analisis de video para vigilancia o revision de contenido: la entrada de video nativa permite describir y clasificar clips sin pipelines adicionales de vision.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 de google/gemma-4-12B, medidas en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 39 fragmentos sinteticos de chat y 40 fragmentos de prosa no vistos, a 512 tokens.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,71 GB | 0,03792 | 0,02317 | 0,03841 | 0,03317 | 93,30% |
| Xylolabs NVFP4 (W4A4) | 11,71 GB | 0,09286 | 0,06175 | 0,10161 | 0,08541 | 89,78% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 11,71 GB en pesos NVFP4; con cache KV y overhead de ejecucion se recomienda al menos 16-24 GB de VRAM para contextos moderados, y mas para aprovechar los 256K tokens de contexto.
- GPU recomendadas: NVIDIA H200 (usada para medir la precision), GPUs Blackwell con soporte nativo FP4, y GPUs Hopper con soporte de la ruta modelopt_fp4 en vLLM.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 u otras GPUs sin soporte FP4; el formato NVFP4 requiere hardware compatible para rendir de forma nativa.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado en la model card); no se documentan otras rutas como llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-NVFP4 | 12B (denso) | 256K | Texto, imagen, audio, video | Apache 2.0 | Hugging Face |
| google/gemma-4-12B (BF16) | 12B (denso) | 256K | Texto, imagen, audio, video | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B | 26B MoE (4B activos) | 256K | Texto e imagen | Apache 2.0 | Hugging Face |
| Gemma 4 31B | 31B (denso) | 256K | Texto e imagen | Apache 2.0 | Hugging Face |

La diferencia principal de la version NVFP4 frente al checkpoint BF16 es el tamano (11,71 GB frente a pesos de mayor precision) a cambio de una perdida de fidelidad cuantificada en KL medio de 0,033 (W4A16) o 0,085 (W4A4). No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce divergencia respecto al modelo BF16: Top-1 de 93,30% en W4A16 y 89,78% en W4A4, con mayor deriva en texto no visto (Held-out KL de 0,038 y 0,102 respectivamente).
- La variante W4A4 degrada notablemente mas que W4A16; para tareas sensibles a la precision conviene preferir W4A16 o el modelo BF16.
- El modelo es de reciente publicacion (diciembre de 2026) y el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El formato NVFP4 depende de hardware y software especificos (vLLM con modelopt_fp4 y GPUs con soporte FP4); no hay rutas alternativas documentadas.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo especifico de alucinacion de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y se recomienda revisar los terminos de la familia Gemma 4.
- La salida es solo de texto; no genera imagenes ni audio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
