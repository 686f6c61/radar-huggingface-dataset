# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-8bit` es una cuantizacion en 8 bits, convertida al formato MLX, del modelo instructivo `google/gemma-4-12B-it` de Google DeepMind. La variante original forma parte de la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, y en el caso del 12B ofrece entrada multimodal nativa (texto, imagen, audio y video) sin codificadores separados. Esta version de Xylolabs distribuye unicamente los pesos de texto en MLX para su uso con `mlx-lm` en hardware Apple Silicon.

El modelo base resuelve tareas de generacion de texto, razonamiento, codigo y comprension multimodal en entornos locales, con una ventana de contexto de hasta 256K tokens en los modelos medianos de la familia y soporte para mas de 140 idiomas. La cuantizacion a 8 bits reduce el tamano del repositorio a 12,7 GB frente a los pesos BF16 originales, manteniendo una divergencia KL baja respecto a la referencia BF16 segun las metricas publicadas por el autor de la cuantizacion.

Su relevancia actual reside en que permite ejecutar un modelo de 12B con calidad cercana a la version sin cuantizar en equipos con memoria unificada limitada, usando el stack MLX de Apple, que esta optimizado para chips M-series. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4; pesos distribuidos solo de texto en formato MLX (`gemma4_unified`) |
| Parametros totales | 12B (segun el nombre del modelo base; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible (el modelo base 12B es denso; la familia incluye variantes MoE en otros tamanos) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (valor exacto para el 12B no confirmado en la informacion disponible) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica tambien versiones de 6, 4 y 3 bits |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 12,7 GB); no se distribuyen pesos GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La familia se disena como multimodal nativa: procesa texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B) y genera texto. El enfoque "unified" del 12B es encoder-free, es decir, integra la comprension de audio y vision sin codificadores externos, lo que reduce el tamano de despliegue en dispositivos locales. Todos los modelos incorporan modos de pensamiento configurables y soporte nativo de function calling.

Esta variante concreta no ha sido reentrenada: Xylolabs ha convertido los pesos de texto del modelo instructivo a MLX y los ha cuantizado a 8 bits. El autor publica metricas de fidelidad frente a los pesos MLX BF16 del modelo original medidas con `mlx-lm` sobre WikiText-2 sin plantilla de chat, con plantilla de chat y sobre un conjunto held-out. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), que habria que consultar en el informe tecnico de Gemma 4.

## Capacidades

- Generacion de texto conversacional en modo instructivo, con soporte de modos de pensamiento configurables (etiquetas think) segun la model card del modelo base.
- Razonamiento multi-paso y resolucion de problemas, disenado como "highly capable reasoner" en la familia Gemma 4.
- Generacion y asistencia de codigo, con mejoras notables en benchmarks de codigo segun la documentacion de Gemma 4.
- Soporte nativo de function calling y capacidades agenticas.
- Capacidades multilingues en mas de 140 idiomas.
- En el modelo base: comprension de imagen con relacion de aspecto y resolucion variable, video y audio nativo. Esta publicacion MLX distribuye unicamente pesos de texto, por lo que la multimodalidad no esta disponible en esta variante.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con comandos de generacion y chat.

## Casos de uso

- Asistente de codigo local en macOS: integrado con `mlx-lm` en un flujo de trabajo de desarrollo sobre Apple Silicon, el modelo puede autocompletar, explicar y revisar codigo sin enviar datos a la nube, aprovechando el soporte de function calling para invocar herramientas del entorno.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio (hasta 256K tokens en la familia) permiten mantener historial largo y documentacion de producto en la misma ventana.
- Procesamiento de documentos largos en local: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes extensos, con la cuantizacion de 8 bits reduciendo los requisitos de memoria frente a BF16.
- Agentes de automatizacion de tareas: el soporte nativo de function calling y razonamiento multi-paso permite construir agentes que encadenan llamadas a APIs y herramientas en entornos de escritorio.
- Traduccion y atencion multilingue: con mas de 140 idiomas soportados, resulta adecuado para equipos que trabajan con contenido en varios idiomas sin depender de servicios externos.
- Prototipado e investigacion en MLX: como referencia cuantizada con metricas de fidelidad publicadas (KL y top-1 frente a BF16), es util para evaluar el impacto de la cuantizacion en pipelines de investigacion sobre chips Apple.
- Educacion y tutoria: explicacion de conceptos tecnicos y generacion de ejercicios con modo de pensamiento, ejecutandose en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor de la cuantizacion publica metricas de fidelidad respecto a los pesos MLX BF16 del modelo original:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | - |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | - |
| Xylolabs MLX 4-bit | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| Xylolabs MLX 3-bit | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |

Las metricas se midieron con `mlx-lm` frente a los pesos MLX BF16 del modelo, sobre WikiText-2 sin plantilla de chat, con plantilla de chat y sobre un conjunto held-out. El propio autor advierte que, sobre texto sin plantilla, este modelo ajustado por instrucciones produce valores de KL altos, y que las puntuaciones con plantilla de chat son mas representativas.

## Requisitos de hardware

- Memoria: el repositorio ocupa 12,7 GB en disco; para inferencia en 8 bits se necesita memoria unificada o VRAM en el orden del tamano de los pesos mas la cache KV, que crece con la longitud de contexto. No se ha publicado una estimacion oficial de VRAM en la informacion disponible.
- Hardware objetivo: chips Apple Silicon (M-series) por el uso de MLX; el modelo esta pensado para ejecucion local en Mac con memoria unificada suficiente para cargar los 12,7 GB de pesos.
- GPU NVIDIA: MLX no esta disenado para CUDA, por lo que esta variante no es la opcion adecuada en A100, H100 o RTX 4090; para esas GPUs habria que usar el modelo base o una cuantizacion en formato GGUF/safetensors compatible.
- Despliegue: `mlx-lm` version 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente a esta publicacion.
- Latencia y throughput: no disponible; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 12B (no verificado) | hasta 256K (familia) | MLX 8-bit | Apache 2.0 | KL 0,292 en WikiText-2 sin plantilla; top-1 84,32% |
| Xylolabs MLX 6-bit | 12B (no verificado) | hasta 256K (familia) | MLX 6-bit | Apache 2.0 | KL 0,389; top-1 81,03% |
| Xylolabs MLX 4-bit | 12B (no verificado) | hasta 256K (familia) | MLX 4-bit | Apache 2.0 | KL 1,145; top-1 62,83% |
| google/gemma-4-12B-it (BF16) | 12B | hasta 256K (familia) | safetensors BF16 | Apache 2.0 | referencia |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce divergencia respecto a los pesos BF16; el autor reporta un KL de 0,292 en texto sin plantilla y top-1 del 84,32%, lo que implica degradacion medible aunque moderada.
- Las metricas de fidelidad advierten de que, sobre texto sin plantilla de chat, este modelo instructivo produce valores de KL altos; conviene evaluar con la plantilla de chat en produccion.
- Esta publicacion contiene unicamente pesos de texto: las capacidades de imagen, audio y video del modelo base Gemma 4 12B no estan disponibles en esta variante.
- Compatibilidad restringida a MLX (Apple Silicon); no es directamente utilizable con vLLM, TGI, llama.cpp, Ollama o GPUs NVIDIA.
- La longitud de contexto exacta de esta variante cuantizada no se detalla en la informacion disponible; el dato de 256K corresponde a la familia, y conviene verificar el comportamiento con contextos muy largos por el coste en memoria de la cache KV.
- Riesgo de alucinacion y sesgos tipicos de los modelos de lenguaje: no se han publicado evaluaciones especificas de seguridad o sesgo para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos y avisos del modelo base de Google y el fichero NOTICE incluido por el autor de la conversion.
- La lista exacta de idiomas soportados y el recuento de parametros del modelo base no aparecen detallados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
