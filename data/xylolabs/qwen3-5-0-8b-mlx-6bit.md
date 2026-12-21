# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Qwen3.5-0.8B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs y distribuida en formato MLX para ejecucion en hardware de Apple (chips de la serie M). El modelo base es un modelo de 0,8B parametros con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida.

La relevancia de esta publicacion radica en que ofrece una version cuantizada con metodos OBS/GPTQ que preserva el tower de vision en BF16, manteniendo una divergencia KL muy baja respecto a la referencia BF16 (0,004391 en WikiText-2, con un 96,00% de acuerdo top-1). El repositorio ocupa 0,9 GB e incluye un drafter MTP de 8 bits para decodificacion especulativa en oMLX.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. Esta orientado a desarrolladores que quieran ejecutar un modelo multimodal pequeno localmente en Macs con Apple Silicon, con un equilibrio entre tamano (0,84 GB) y fidelidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B, multimodal image-text-to-text) |
| Parametros totales | no disponible (el identificador indica 0,8B en el modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ), con tower de vision en BF16; el repositorio incluye tambien variantes 4-bit y 8-bit publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 24 MB para decodificacion especulativa |
| Tamano del repositorio | 0,9 GB (pesos 6-bit: 0,84 GB) |
| Libreria | mlx (ml-explore/mlx-lm) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B en la informacion proporcionada (tipo de transformer, numero de capas, atencion, datos de entrenamiento, uso de RLHF/DPO, etc.). El identificador y los tags indican que es un modelo multimodal de la familia Qwen3.5 con capacidad de entrada imagen-texto.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se aplican metodos OBS/GPTQ para comprimir los pesos a 6 bits mientras se preserva el tower de vision en BF16, lo que mantiene la calidad de las capacidades visuales. Ademas, el repositorio incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*` extraidos del checkpoint `2fc0636471`, que habilita decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`): el modelo acepta imagenes como entrada y genera texto.
- Capacidades multimodales preservadas gracias al tower de vision en BF16.
- Decodificacion especulativa mediante el drafter MTP incluido (requiere oMLX >= 0.8.6rc1 con `mtp_enabled = true`).
- Ejecucion local en Apple Silicon mediante MLX.
- No se dispone de informacion sobre soporte de tool calling, agentes, modo de razonamiento extendido ni capacidades multilingues especificas.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede generar descripciones textuales de imagenes en un Mac con Apple Silicon, aprovechando el tower de vision en BF16 y el reducido tamano de 0,84 GB.
- Asistente conversacional ligero en escritorio: integrado via `mlx_lm.generate` o `omlx serve`, puede gestionar conversaciones multi-turno en aplicaciones de escritorio sin depender de la nube.
- Prototipado de pipelines multimodal en investigación: permite experimentar con entrada imagen-texto en un portatil Apple sin GPU dedicada, con fidelidad numerica cercana al modelo BF16 (96,00% de acuerdo top-1 en WikiText-2).
- Clasificacion y extraccion de informacion de documentos escaneados: al aceptar imagenes, puede extraer texto o datos estructurados de capturas y documentos en un flujo local.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL frente a BF16 para las variantes 4, 6 y 8 bits, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion en modelos multimodales pequenos.
- Servicio local con decodificacion especulativa: usando `omlx serve` con el drafter MTP activado, se puede desplegar un endpoint local con menor latencia para tareas de generacion corta.
- Aplicaciones de accesibilidad: generacion de descripciones de imagenes en tiempo real en dispositivos Apple, con huella de memoria reducida.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos 6-bit ocupan 0,84 GB; con overhead de ejecucion y cache KV, se estima un uso de memoria en torno a 1,5-2 GB, aunque no se proporciona una cifra oficial.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX.
- No esta disenado para GPUs NVIDIA/AMD; para esas plataformas habria que usar el modelo base en otro formato.
- Cabe en cualquier Mac con Apple Silicon, incluso modelos base con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx-lm` (libreria Python), `omlx serve` (servidor local con soporte MTP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | no disponible (base 0,8B) | no disponible | MLX safetensors 6-bit | Apache 2.0 | 0,84 GB, tower vision BF16, drafter MTP incluido |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | no disponible (base 0,8B) | no disponible | MLX safetensors 4-bit | Apache 2.0 | 0,65 GB, mayor perdida de fidelidad (KL 0,063) |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | no disponible (base 0,8B) | no disponible | MLX safetensors 8-bit | Apache 2.0 | 1,02 GB, fidelidad casi BF16 (KL 0,0011) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (segun identificador) | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria fuera de la familia Qwen3.5.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 0,8B proviene del identificador del modelo base y no debe inferirse de los pesos.
- La cuantizacion a 6 bits introduce una divergencia numerica respecto a BF16 (KL 0,004391 en WikiText-2), aceptable pero no nula; para tareas sensibles a la precision podria ser preferible la variante 8-bit.
- El modelo esta restringido al ecosistema MLX/Apple Silicon; no es directamente ejecutable en GPUs NVIDIA o AMD sin conversion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- El modelo base tiene solo 0,8B parametros, por lo que su capacidad de razonamiento complejo y conocimiento factual sera limitada en comparacion con modelos de mayor tamano.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores el drafter incluido no se utilizara.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda revisar la model card del modelo base Qwen/Qwen3.5-0.8B por si existen condiciones adicionales.
- El repositorio tiene muy pocas descargas (143) y 0 likes, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit/blob/main/BENCHMARKS.md
