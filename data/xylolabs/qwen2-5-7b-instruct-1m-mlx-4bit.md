# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-7B-Instruct-1M de Alibaba (Qwen), optimizada para ejecutarse en Apple Silicon mediante la libreria MLX de Apple. Esta publicada por Xylolabs y mantiene la licencia Apache 2.0 del modelo original. El modelo base es un transformer denso de 7.600 millones de parametros entrenado por Qwen con soporte nativo de ventanas de contexto de hasta 1 millon de tokens.

El problema que resuelve es la inferencia local de un modelo instructivo de contexto largo en equipos Apple con memoria unificada limitada (a partir de 16 GB). Al reducir los pesos a 4 bits, el repositorio ocupa 4,4 GB, lo que permite cargar el modelo en un MacBook Air o Mac mini con 16 GB y usar hasta 32K tokens de contexto segun la tabla de hardware del autor. La cuantizacion usa una mezcla 4/6/8 bits con granularidad de grupo 64 y normas, escalas y sesgos en BF16, con una perdida media de KL frente a la referencia BF16 de 0,028371 en WikiText-2 y una coincidencia top-1 del 91,71 %.

Es relevante ahora porque combina tres factores practicos para desarrolladores: es un modelo abierto con licencia permisiva, ofrece una ventana de contexto de 1M en el modelo original y esta empaquetado para ejecutarse sin GPU dedicada en hardware de consumo de Apple mediante `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), segun el modelo base Qwen/Qwen2.5-7B-Instruct-1M |
| Parametros totales | 7B (segun nombre y modelo base; el recuento del hub figura como no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens en el modelo original; la model card limita a 32K en la tabla de hardware publicada |
| Tipos de cuantizacion | 4-bit (afin mixta 4/6/8-bit, g=64, con normas, escalas y sesgos en BF16); variante 8-bit publicada aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B-Instruct-1M: un transformer denso de 7B parametros con decodificacion autoregresiva, ajustado para conversacion (instruct) y con ventana de contexto de hasta 1M tokens. Qwen no publica en esta ficha detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica concretada en esta version es el proceso de cuantizacion de Xylolabs: cuantizacion affine con precision mixta (bloques de 4, 6 y 8 bits) y grupo de cuantizacion de 64 elementos, manteniendo normas, escalas y sesgos en BF16. Segun la tabla de accuracy de la model card, esta configuracion logra un KL medio de 0,028371 y un acuerdo top-1 del 91,71 % frente a la referencia BF16 en WikiText-2, y un KL de 0,021682 y un 93,14 % top-1 en prosa de validacion (held-out). La variante de 8 bits reduce el KL a 0,001334 y llega al 97,58 % top-1 sacrificando tamano (8,09 GB frente a 4,39 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (etiquetas de chat propias de Qwen2.5).
- Razonamiento y resolucion de problemas generales, con procesamiento de prompts extensos gracias al contexto largo del modelo base.
- Generacion y comprension de codigo (capacidad heredada del modelo Qwen2.5 Instruct; sin benchmar den específicos publicados en esta ficha).
- Soporte multilingue: el modelo base esta entrenado para multitud de idiomas, aunque la lista exacta de idiomas no esta disponible en los metadatos de esta version.
- Uso local en Apple Silicon via `mlx_lm` (comando `mlx_lm.generate` y API de la libreria MLX).
- No se indican en la informacion proporcionada capacidades de vision, audio, tool calling, agentes o modo de pensamiento (thinking) especificas de esta cuantizacion.

## Casos de uso

- Inferencia de contexto largo en portatiles Apple: con 1M tokens de contexto en el modelo base y 32K soportados en la tabla de hardware del autor, permite analizar documentos extensos (contratos, informes, libros tecnicos) en un MacBook Air de 16 GB.
- Asistente conversacional local sin nube: el modelo, al ejecutarse en MLX con 4,4 GB de pesos, permite montar un chat privado que no envia datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido para investigadores: al cargar con un unico comando (`mlx_lm.generate`), sirve para evaluar comportamiento instructivo y cuantizacion en pipelines de investigacion sin aprovisionar GPUs.
- Generacion de codigo asistida en local: el modelo base Qwen2.5-7B-Instruct rinde bien en tareas de programacion; este paquete permite integrarlo en editores o scripts locales para autocompletado y refactorizacion.
- Extraccion de informacion de documentos: con ventanas de decenas de miles de tokens, permite resumir o preguntar sobre ficheros largos divididos en contexto extenso en una sola pasada.
- Evaluacion comparativa de cuantizaciones: la model card aporta metricas KL y top-1 contra BF16, lo que permite usar esta variante 4-bit como referencia frente a la 8-bit en experimentos de calidad de cuantizacion.
- Aplicaciones embebidas en macOS/iOS: los ficheros MLX y safetensors encajan en apps basadas en MLX, permitiendo experimentar con un modelo instructivo de 7B en dispositivos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,028371 | 91,71 % | 0,021682 | 93,14 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,001334 | 97,58 % | 0,001089 | 98,08 % |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 4,4 GB; segun la tabla del autor, 16 GB de memoria unificada son suficientes para cargar el modelo y usar 32K tokens de contexto.
- Equipos compatibles segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto maximo recomendado de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; no se publican requisitos para otras GPU.
- Cabe en consumer hardware: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada.
- Despliegue: libreria `mlx` / `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7B (denso) | 1M (32K en la tabla de hardware) | MLX safetensors 4-bit | Apache 2.0 | 4,39 GB, KL 0,028371 en WikiText-2 |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7B (denso) | 1M (32K en la tabla de hardware) | MLX safetensors 8-bit | Apache 2.0 | 8,09 GB, KL 0,001334 en WikiText-2 |
| Qwen/Qwen2.5-7B-Instruct-1M | 7B (denso) | 1M | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct-1M | 7B (denso) | 1M | GGUF | Apache 2.0 | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: el acuerdo top-1 frente a BF16 baja al 91,71 % en WikiText-2 y al 93,14 % en prosa held-out; el KL aumenta unas 21 veces respecto a la variante 8-bit.
- El recuento de parametros del hub figura como no verificado; no se deben inferir tamano de pesos ni VRAM a partir de ese dato.
- La model card limita el contexto recomendado a 32K aunque el modelo base soporte 1M, por lo que el uso a contextos muy largos puede degradar calidad o exceder memoria en equipos de 16 GB.
- No hay datos de idiomas soportados ni de sesgos en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos instructivos de 7B; no se han publicado evaluaciones de fiabilidad (p. ej. HaluEval) para esta cuantizacion.
- Formato especifico de MLX: no es directamente portable a entornos CUDA/vLLM sin conversion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
