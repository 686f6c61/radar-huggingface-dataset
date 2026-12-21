# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo KV1-1.2B, desarrollado por Xylolabs a partir de klein-ml/KV1-1.2B, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. Se trata de un modelo de generacion de texto conversacional de aproximadamente 1.2B parametros, empaquetado en formato MLX con pesos safetensors y cuantizacion de 4 bits, pensado para ejecutarse en Apple Silicon y en GPUs con poca memoria.

El modelo resuelve el problema de desplegar un LLM conversacional de ~1.2B parametros en entornos con recursos limitados: el repositorio ocupa 0.7 GB y, segun la model card, cabe en cualquier Mac con Apple Silicon o GPU con 2 GB o mas de memoria a 32K de contexto. Su relevancia practica reside en que permite inferencia local de bajo coste con la libreria mlx-lm (>= 0.32.2), incluyendo soporte CUDA 12 en Linux.

La arquitectura declarada en las etiquetas es lfm2 (familia Liquid Foundation Models), con pipeline text-generation y naturaleza conversacional. No se dispone de informacion detallada sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (familia Liquid Foundation Models, segun etiquetas del repo) |
| Parametros totales | 1.2B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la model card, a 2 GB+ de memoria) |
| Tipos de cuantizacion | 4-bit MLX (existe tambien una variante 8-bit MLX de Xylolabs y builds GGUF) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, Liquid AI, Inc.) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia lfm2 y lo describe como una cuantizacion MLX 4-bit de klein-ml/KV1-1.2B, derivado de LiquidAI/LFM2.5-1.2B-Instruct. El checkpoint incluye una KV cache de 2 bits propia, aunque la model card advierte de que el `mlx-lm` estandar utiliza su propia KV cache en lugar de la del checkpoint. El repositorio requiere `mlx-lm >= 0.32.2` y usa `custom_code` como etiqueta, lo que implica que la carga depende de codigo personalizado incluido en el repositorio.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otra alineacion. Tampoco se detallan innovaciones tecnicas del modelo base mas alla de la propia cuantizacion 4-bit y el uso de la KV cache de 2 bits.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Matematicas: no confirmado explicitamente en la informacion disponible.
- Vision: no disponible (no se menciona soporte multimodal).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repo no esta poblado.
- Modo thinking: no disponible.
- Inferencia local eficiente en Apple Silicon y GPU con 2 GB+ de memoria gracias a la cuantizacion 4-bit y al contexto de 32K.

## Casos de uso

- Asistente conversacional local en portatiles Apple Silicon: el modelo cabe en cualquier Mac con Apple Silicon y 2 GB+ de memoria, por lo que puede ejecutarse con `mlx-lm` para prototipos de chat sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: al integrarse via `mlx-lm`, puede embeberse en herramientas nativas que necesiten resumenes o respuestas conversacionales con contexto de hasta 32K tokens.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer informacion de documentos extensos en entornos con poca VRAM.
- Evaluacion de cuantizaciones y pipelines de compresion: el repo publica metricas de divergencia KL frente a BF16, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion 4-bit en calidad.
- Despliegue en entornos Linux con CUDA 12: la model card indica que con `mlx-lm[cuda12]` puede ejecutarse en GPUs con 2 GB+ de memoria, util para servidores de bajo coste.
- Chatbots de bajo consumo para pruebas internas: al ser un modelo de 1.2B en 4 bits, es adecuado para entornos de desarrollo y CI donde no se dispone de GPUs de gama alta.
- Comparativa de formatos (MLX vs GGUF): el ecosistema Xylolabs publica builds GGUF y 8-bit, lo que permite usar este modelo como referencia para elegir formato de despliegue.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL media y acuerdo top-1 frente a BF16 sobre fragmentos de 512 tokens de WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0.659 GB | 0.104739 | 82.402% | 0.067397 | 88.000% | 0.099935 | 82.941% |
| Xylolabs MLX 8-bit | 1.243646 GB | 0.001219 | 98.020% | 0.000999 | 98.618% | 0.001056 | 98.137% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2 GB o mas de memoria para inferencia a 32K de contexto, segun la model card.
- Tamano en disco del repo: 0.7 GB (pesos 4-bit de 0.659 GB).
- GPU recomendadas: cualquier GPU con 2 GB+ de memoria; compatible con Apple Silicon via MLX y con Linux mediante CUDA 12 (`mlx-lm[cuda12]`).
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB+ de memoria; no se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comando `mlx_lm.generate`); existen builds GGUF en `Xylolabs/KV1-1.2B-GGUF` para otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-MLX-4bit | 1.2B (no verificado) | 32K | 4-bit MLX | lfm1.0 | Hugging Face (MLX) |
| Xylolabs/KV1-1.2B-MLX-8bit | 1.2B (no verificado) | 32K | 8-bit MLX | lfm1.0 | Hugging Face (MLX) |
| klein-ml/KV1-1.2B | 1.2B (no verificado) | no disponible | BF16 presumiblemente | no disponible | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B (no verificado) | no disponible | BF16 presumiblemente | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: la divergencia KL en WikiText-2 es 0.104739 frente a 0.001219 del 8-bit, con un acuerdo top-1 del 82.402% frente al 98.020%.
- La licencia lfm1.0 (LFM Open License v1.0) restringe el uso comercial: segun la model card, el uso comercial requiere ingresos anuales inferiores a 10 millones de dolares.
- El modelo requiere `mlx-lm >= 0.32.2` y codigo personalizado (`custom_code`), lo que puede complicar la integracion en runtimes distintos de MLX.
- La KV cache de 2 bits del checkpoint no se utiliza con el `mlx-lm` estandar, que emplea su propia KV cache; el comportamiento real puede diferir del diseno original.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base es un instruct de 1.2B; para tareas complejas de razonamiento o codigo su capacidad es limitada frente a modelos de mayor tamano, aunque no se aportan benchmarks que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
