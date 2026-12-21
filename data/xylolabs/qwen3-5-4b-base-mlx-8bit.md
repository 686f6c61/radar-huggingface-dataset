# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-Base-MLX-8bit es una cuantizacion de 8 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs en formato MLX y safetensors para su ejecucion en Apple Silicon a traves de la libreria mlx-lm. El modelo original pertenece a la familia Qwen3.5 de Alibaba y tiene 4.000 millones de parametros nominales; esta version cuantizada ocupa 4,61 GB en disco y mantiene una fidelidad muy alta respecto a la referencia en BF16, con una divergencia KL de 0,000775 en WikiText-2 y un 97,77 % de acuerdo top-1.

La relevancia de esta ficha radica en que permite ejecutar un modelo base de 4B con contexto de 32K en portatiles y equipos de escritorio con Apple Silicon, sin GPU dedicada, a cambio de una perdida de precision muy contenida. Incluye ademas un drafter MTP (multi-token prediction) de 140 MB para decodificacion especulativa en oMLX, lo que acelera la generacion en ese entorno concreto.

Se trata de un modelo base, no de un modelo instruido: no incorpora alineamiento conversacional ni plantillas de chat, y su uso previsto es el ajuste fino posterior o la generacion de texto sin formato. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4B (nominal, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (disponible tambien una variante 4-bit de Xylolabs) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4,61 GB), mas drafter MTP `model-mtp.safetensors` de 140 MB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3.5-4B: no se especifica el numero de capas, la dimension oculta, el tipo de atencion ni el esquema de normalizacion. Por la nomenclatura de la familia Qwen3.5 y la etiqueta `qwen3_5` se infiere un transformer denso de 4.000 millones de parametros, pero no hay datos publicados en la informacion disponible sobre el regimen de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Al tratarse de un modelo base, lo habitual es que no haya pasado por alineamiento conversacional, aunque esto no se confirma explicitamente en la ficha.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion a 8 bits en MLX con evaluacion de fidelidad publicada: frente a la referencia BF16, la version 8-bit presenta KL de 0,000775 y 97,77 % de top-1 en WikiText-2, y KL de 0,000784 y 98,19 % de top-1 en un conjunto held-out. La variante 4-bit del mismo autor baja a KL de 0,029900 y 90,35 % de top-1, lo que situa a la 8-bit como la opcion de mayor fidelidad del catalogo. Ademas, desde el 20 de diciembre de 2026 se incluye un drafter MTP de 140 MB con 29 tensores `language_model.mtp.*` para decodificacion especulativa en oMLX 0.8.6rc1 o superior.

## Capacidades

- Generacion de texto autoregresiva en modo base, sin plantilla de chat ni instrucciones.
- Razonamiento y conocimiento general heredados del modelo Qwen3.5-4B-Base; no hay evaluaciones publicadas en esta ficha.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` en los metadatos, aunque la model card describe los pesos como "text-model weights"; la naturaleza exacta del soporte de imagen no esta detallada.
- Contexto de 32.000 tokens segun la tabla de hardware de la model card.
- Decodificacion especulativa mediante el drafter MTP incluido, en oMLX.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; al ser un modelo base, estas capacidades dependen del ajuste posterior.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ajuste fino en Apple Silicon: el modelo sirve como punto de partida para LoRA o ajuste completo en equipos con memoria unificada de 128 GB o superior, gracias a que los pesos en 8-bit ocupan 4,61 GB y dejan margen para el estado del optimizador y los gradientes.
- Generacion de texto en local para prototipos: con `mlx_lm.generate` se puede completar texto tecnico o narrativo sin conexion en un Mac, usando el prompt de ejemplo de la model card ("A heat pump works by") como plantilla de partida.
- Evaluacion comparativa de cuantizaciones: el modelo incluye metricas de KL y top-1 frente a BF16 y frente a la variante 4-bit, lo que permite medir el compromiso entre tamano y fidelidad antes de elegir un checkpoint para produccion.
- Servicio de inferencia con oMLX: levantando `omlx serve --model-dir ./models` se expone el modelo con decodificacion especulativa MTP activada, adecuado para entornos de desarrollo que necesitan baja latencia en un solo equipo Apple.
- Investigacion sobre modelos base: al no estar alineado, es util para estudiar el comportamiento de un modelo de 4B sin sesgo de instrucciones, por ejemplo en tareas de continuacion de texto o analisis de distribuciones de probabilidad.
- Integracion en pipelines de generacion aumentada: el contexto de 32K permite alimentar documentos largos como prefijo en tareas de resumen o extraccion, siempre que se anada una capa de instrucciones o un ajuste posterior que convierta el modelo base en instruido.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,61 GB | 0,000775 | 97,77 % | 0,000784 | 98,19 % |
| Xylolabs MLX 4-bit | 2,51 GB | 0,029900 | 90,35 % | 0,033316 | 90,46 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,61 GB de pesos en 8-bit; con cache KV para 32K de contexto el consumo real es mayor, aunque la model card no cuantifica el overhead.
- Hardware recomendado segun la model card: Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; no hay soporte documentado para CUDA en esta publicacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y oMLX 0.8.6rc1 o superior con `mtp_enabled = true` para decodificacion especulativa. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B | 32K | MLX safetensors 8-bit | Apache-2.0 | Hugging Face, 202 descargas |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B | 32K | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Safetensors BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria. Frente a la referencia BF16, la version 8-bit reduce el tamano a 4,61 GB con una perdida de fidelidad muy baja; frente a la 4-bit, sacrifica 2,1 GB de ahorro a cambio de mejorar el top-1 en WikiText-2 de 90,35 % a 97,77 %.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no responde a instrucciones de forma fiable ni mantiene formato conversacional; requiere ajuste posterior o una capa de prompting adecuada.
- La cuantizacion a 8 bits introduce una divergencia medible frente a BF16 (KL de 0,000775 en WikiText-2), pequena pero no nula; para tareas sensibles a la precision conviene validar con la referencia.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad ni de sesgo en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- El pipeline declarado es `image-text-to-text`, pero la model card describe los pesos como de texto; el soporte multimodal real no esta confirmado y debe verificarse antes de usarlo con imagenes.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; los cambios de la cuantizacion se listan en el archivo NOTICE del repositorio.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon; no hay conversion documentada a GGUF ni a safetensors estandar para CUDA.
- El drafter MTP requiere oMLX 0.8.6rc1 o superior; en versiones anteriores no se aprovecha la decodificacion especulativa.
- El recuento de parametros de 4B procede del nombre del modelo base y no ha sido verificado en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repo: `BENCHMARKS.md`
- CSV de precision por tamano: `accuracy-by-size.csv`
