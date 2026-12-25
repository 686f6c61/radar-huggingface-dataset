# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo base klein-ml/KV1-1.2B, a su vez derivado de LiquidAI/LFM2.5-1.2B-Instruct. Lo publica Xylolabs y está pensado para ejecutarse con la librería mlx-lm (versión 0.32.2 o superior) sobre Apple Silicon y también sobre Linux con CUDA 12. La model card indica que el checkpoint incorpora su propia caché KV de 2 bits, que la implementación estándar de mlx-lm no utiliza.

El modelo tiene una arquitectura de tipo LFM2 (familia de Liquid AI), con alrededor de 1.2B parámetros totales según la nomenclatura del identificador. Su orientación es la generación de texto conversacional, con un tamaño de repositorio de 1.2 GB y soporte declarado de contexto de hasta 32K tokens. La relevancia principal es que ofrece una cuantización MLX de alta fidelidad (KL media de 0.001219 frente al BF16 en WikiText-2, con 98.020% de acuerdo top-1) en un paquete que cabe en 2 GB de memoria.

Está dirigido a desarrolladores que despliegan modelos pequeños de chat y razonamiento en portátiles Mac o GPU modestas, ya que ofrece una alternativa de baja huella de memoria y latencia reducida frente al modelo en precisión completa. La licencia es lfm1.0, con restricción de uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid AI; detalle interno no disponible) |
| Parametros totales | 1.2B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 8-bit MLX (pesos) con KV cache de 2 bits en el checkpoint declarada por el autor |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, Liquid AI, Inc.) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 1.2 GB (checkpoint 8-bit: 1.244 GB segun la tabla de accuracy) |
| Libreria | mlx / mlx-lm >= 0.32.2 |
| Modelo base | klein-ml/KV1-1.2B (derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Pipeline | text-generation |
| Descargas | 273 (en el momento de la consulta) |
| Creado | 2026-12-03 |
| Actualizado | 2026-12-24 |

## Arquitectura y entrenamiento

La ficha del autor no detalla la arquitectura interna más allá de la etiqueta lfm2 y la referencia al modelo base klein-ml/KV1-1.2B, que a su vez procede de LiquidAI/LFM2.5-1.2B-Instruct. No se especifica número de capas, dimensiones de atención, uso de atención lineal o MoE, ni detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se ha publicado información sobre el proceso de cuantización más allá de que se trata de una cuantización a 8 bits en formato MLX.

La innovación técnica destacable que recoge la model card es el uso de una caché KV de 2 bits empaquetada en el checkpoint. Según el autor, la implementación estándar de mlx-lm utiliza su propia caché KV y no la del checkpoint, lo que puede afectar a los resultados reales obtenidos con código no modificado. Se recomienda usar mlx-lm >= 0.32.2. No se proporciona información sobre la metodología de cuantización (GPTQ, AWQ, BFP, etc.) en la model card de KV1-1.2B-MLX-8bit.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Soporte de contexto largo de hasta 32K tokens según la model card.
- Ejecución en Apple Silicon (MLX nativo) y en Linux con CUDA 12 mediante el extra `mlx-lm[cuda12]`.
- Uso desde la CLI de `mlx_lm.generate` y desde código Python con mlx-lm.
- Cuantización de alta fidelidad: KL media de 0.001219 frente al BF16 en WikiText-2, 0.000999 en chat y 0.001056 en texto held-out; acuerdo top-1 del 98.020%, 98.618% y 98.137% respectivamente.
- No se declaran capacidades de visión, audio, tool calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Asistentes de chat en portátiles Mac: el modelo corre en MLX con 1.244 GB de pesos y hasta 32K de contexto, lo que permite mantener conversaciones multi-turno en un Mac con Apple Silicon sin depender de la nube.
- Prototipado rápido de aplicaciones de texto en local: gracias a su tamaño reducido y al valor bajo de KL frente al BF16, sirve como banco de pruebas fiel antes de pasar al modelo completo.
- Despliegue en dispositivos con memoria limitada: cualquier máquina con 2 GB o más de memoria puede ejecutarlo con 32K de contexto, lo que abre casos de uso en portátiles de gama media y entornos sin GPU dedicada.
- Generación de texto offline: el modelo es adecuado para aplicaciones que deben funcionar sin conexión, como notas, resúmenes de documentos o borradores, usando `mlx_lm.generate` desde scripts de línea de comandos.
- Evaluación comparativa de cuantizaciones: los ficheros de accuracy por tamaño del repositorio permiten comparar 8-bit, 4-bit y GGUF y elegir el punto de equilibrio entre tamaño y calidad (por ejemplo, el 4-bit con 0.658 GB baja a KL 0.104739 y top-1 82.402% en WikiText-2).
- Pipelines en Linux con CUDA 12: mediante `mlx-lm[cuda12]` el modelo se integra en flujos de procesamiento de texto en servidores con GPU NVIDIA de 2 GB o más de memoria.
- Automatización de agentes de código: la model card incluye un prompt sugerido para que un agente de programación ejecute el modelo en mlx-lm y lo integre en su entorno.

## Benchmarks y rendimiento

La model card publica divergencia KL media y acuerdo top-1 frente a BF16 sobre fragmentos de 512 tokens de WikiText-2, chat y texto held-out. La tabla siguiente compara las dos cuantizaciones MLX de Xylolabs disponibles:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta ficha) | 1.244 GB | 0.001219 | 98.020% | 0.000999 | 98.618% | 0.001056 | 98.137% |
| Xylolabs MLX 4-bit | 0.658540 GB | 0.104739 | 82.402% | 0.067397 | 88.000% | 0.099935 | 82.941% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparativa adicional con builds GGUF está referenciada a BENCHMARKS.md y accuracy-by-size.csv, no incluida en la ficha aquí.

## Requisitos de hardware

- Memoria recomendada: 2 GB o más según la model card, suficiente para el checkpoint de 1.244 GB y 32K de contexto.
- Apple Silicon: ejecución nativa con mlx-lm (todos los Mac con chip de la serie M).
- Linux con NVIDIA: mediante `pip install "mlx-lm[cuda12]"`; no se detallan GPU concretas (A100, H100, RTX 4090) en la documentación del autor.
- Despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python). También existe un build GGUF de Xylolabs, lo que abre la puerta a llama.cpp aunque la ficha no da detalles de esa ruta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs KV1-1.2B-MLX-8bit | 1.2B (nomenclatura) | 32K | KL 0.001219 en WikiText-2; top-1 98.020% | lfm1.0 (uso comercial con ingresos < 10 M USD) | Hugging Face, 273 descargas |
| Xylolabs KV1-1.2B-MLX-4bit | 1.2B (nomenclatura) | no disponible | KL 0.104739 en WikiText-2; top-1 82.402% | lfm1.0 | Hugging Face |
| klein-ml/KV1-1.2B | 1.2B (nomenclatura) | no disponible | modelo base, sin cuantizar | no disponible | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B (nomenclatura) | no disponible | referencia de precisión completa | no disponible | Hugging Face |

No se dispone de datos comparativos con modelos de otros fabricantes de la misma categoría, como Qwen o Llama en formato MLX; por tanto no se incluyen cifras que no estén respaldadas por la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una divergencia mínima pero no nula frente al BF16 (KL 0.001219 en WikiText-2), y las métricas se evalúan solo en tres dominios de texto.
- La caché KV de 2 bits del checkpoint no la usa mlx-lm estándar, según la propia model card; con código sin modificar los resultados pueden diferir de los esperados y conviene fijar `mlx-lm >= 0.32.2`.
- Licencia lfm1.0 de Liquid AI, Inc.: el uso comercial solo es libre para organizaciones con ingresos anuales inferiores a 10 millones de dólares; para empresas mayores se requiere licencia aparte. Debe revisarse LICENSE y NOTICE antes de producción.
- No se ha declarado la lista de idiomas soportados; no asuma rendimiento equivalente en castellano u otros idiomas sin evaluar.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir VRAM a partir de los pesos.
- No se documentan sesgos conocidos, limitaciones de contexto o riesgos de alucinación específicos; al ser un modelo de 1.2B orientado a chat, caben las precauciones habituales de vigilancia de alucinaciones en tareas factuales.
- El uso en GPU NVIDIA requiere el extra `mlx-lm[cuda12]`, con soporte MLX en Linux CUDA aún menos extendido que en macOS.
- No hay información sobre tool calling, agentes o modo de razonamiento: no se deben asumir esas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original LFM2.5: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Build GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
