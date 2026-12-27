# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX y `mlx-lm`. El modelo base es un modelo multimodal de Qwen con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version cuantizada ocupa 4,6 GB en disco y conserva una fidelidad muy alta respecto a la referencia BF16.

La ficha es relevante para desarrolladores que trabajan en macOS con chips Apple: permite ejecutar en local un modelo de 4.000 millones de parametros con capacidades conversacionales y multimodales sin salir del ecosistema MLX. El repositorio incluye ademas un drafter MTP (multi-token prediction) de 140 MB para decodificacion especulativa en `oMLX`, lo que acelera la generacion en hardware Apple.

La licencia es Apache 2.0, heredada del modelo base, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion. La model card documenta metricas de fidelidad de cuantizacion frente a BF16 (KL y top-1) y enlaces a variantes de 3, 4 y 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de Qwen3.5 no disponibles en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (esta version); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-mtp.safetensors` de 140 MB para decodificacion especulativa |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo base Qwen3.5-4B: la model card de esta cuantizacion se centra en el proceso de cuantizacion y en las instrucciones de ejecucion. Se sabe que el pipeline es image-text-to-text, por lo que el modelo base incorpora un componente de vision junto con el decodificador de lenguaje. El modelo cuenta con un modo de razonamiento activado por defecto (etiquetas think en la plantilla de chat), que puede desactivarse con `enable_thinking: false` en la configuracion de la plantilla.

El entrenamiento del modelo base no esta documentado en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion a 8 bits se evalua frente a BF16 con dos metricas: divergencia KL y acuerdo top-1 sobre WikiText-2 y sobre un conjunto held-out. El autor documenta que la cuantizacion a 8 bits practicamente no degrada el modelo, y que las variantes de 3 y 4 bits muestran perdidas apreciables. El repositorio incluye tambien un drafter MTP de 140 MB con 29 tensores `language_model.mtp.*` para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generacion de texto conversacional multirrol, con plantilla de chat compatible con `mlx-lm`.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento activado por defecto, desactivable mediante `enable_thinking: false`.
- Decodificacion especulativa con el drafter MTP incluido en el repositorio, en `oMLX >= 0.8.6rc1`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni uso como agente; conviene verificar la documentacion del modelo base.

## Casos de uso

- Asistente local en macOS: ejecucion en Apple Silicon con `mlx_lm.chat` para conversaciones multi-turno con hasta 32K tokens de contexto, sin depender de la nube.
- Analisis de imagenes y documentos en escritorio: al ser image-text-to-text, puede describir imagenes, extraer texto (OCR) y responder preguntas sobre capturas o fotografias en una aplicacion nativa de Apple.
- Copiloto de codigo en local: generacion y explicacion de fragmentos de codigo en un editor o CLI, aprovechando el modo de razonamiento para tareas que requieren pasos intermedios.
- Prototipado de aplicaciones MLX: base para experimentar con `mlx-lm` y enrutar peticiones a traves de `oMLX`, con la variante de 8 bits como punto de partida que casi no pierde fidelidad respecto a BF16.
- Clasificacion y extraccion estructurada sobre imagenes y texto: por ejemplo, catalogar capturas de pantalla o etiquetar imagenes con salida textual controlada.
- Generacion acelerada en produccion de escritorio: con el drafter MTP activado en `oMLX >= 0.8.6rc1`, reduce la latencia de decodificacion para respuestas largas o razonamiento extendido.
- Evaluacion y benchmarking: el repositorio incluye CSV y graficas de KL y top-1, utiles para comparar variantes de cuantizacion antes de elegir un compromiso tamano/fidelidad.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (este) | 4,61 GB | 0,001834 | 97,71 % | 0,000964 | 98,19 % |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22 % | 0,002062 | 97,76 % |
| Xylolabs MLX 4-bit | 2,556 GB | 0,036317 | 89,99 % | 0,041188 | 90,05 % |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72 % | 0,097673 | 85,25 % |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 4,6 GB en disco; la model card recomienda ejecucion en Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB, aunque esas cifras reflejan las maquinas probadas, no un minimo. No se ha publicado una estimacion de memoria total en inferencia (KV cache incluido) para este repositorio.
- GPU: pensado para Apple Silicon (memoria unificada del chip). No aplica a GPU NVIDIA/AMD; para esas plataformas habria que buscar otra cuantizacion (p. ej. GGUF o AWQ del modelo base).
- Consumer GPU: no cabe en GPUs NVIDIA de consumo con esta cuantizacion concreta, porque el formato MLX es especifico de Apple Silicon. En un Mac con 16 GB o mas de memoria unificada deberia ser posible ejecutarlo, aunque el autor solo lista equipos de 128 GB o mas.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-8bit (este) | 4B | 32K | Apache 2.0 | MLX / Apple Silicon | 4,61 GB, fidelidad 97,71 % top-1 en WikiText-2 |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 32K | Apache 2.0 | MLX / Apple Silicon | 3,718 GB, 97,22 % top-1 |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 32K | Apache 2.0 | MLX / Apple Silicon | 2,556 GB, 89,99 % top-1 |
| Qwen/Qwen3.5-4B (BF16) | 4B | 32K | Apache 2.0 | Hugging Face / varios motores | Referencia sin cuantizar |

No se dispone en la informacion proporcionada de modelos de otros desarrolladores con los que comparar directamente.

## Limitaciones y advertencias

- Sesgos: no se documentan en la informacion proporcionada; al tratarse de un modelo base de Qwen, cabe esperar los sesgos habituales de los LLM entrenados con datos web.
- Alucinacion: no hay datos especificos para esta cuantizacion; el modelo de 4B con cuantizacion a 8 bits deberia presentar un comportamiento casi identico al BF16, pero los modelos pequenos alucinan con mas facilidad que los grandes.
- Contexto e idioma: la ventana es de 32K segun la model card; no se especifican los idiomas soportados. El castellano no aparece explicitamente confirmado.
- Licencia: Apache 2.0, permite uso comercial con obligaciones de atribucion; los cambios respecto al modelo base se listan en `NOTICE`.
- Formato: solo MLX; no es ejecutable con `llama.cpp`, vLLM, TGI ni Ollama. Si se necesita otro entorno hay que elegir una cuantizacion compatible o el modelo base.
- Memoria: la model card solo recomienda equipos Apple Silicon de 128 GB o mas, no documenta el minimo real; conviene medir en un Mac de 16-32 GB antes de asumir que entra holgadamente.
- Especificidad de la cuantizacion: la cuantizacion a 8 bits degrada menos que la de 4 o 3 bits, pero no es una copia exacta de BF16; el drafter MTP solo funciona en `oMLX >= 0.8.6rc1` y con `mtp_enabled = true`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Cuantizacion MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
