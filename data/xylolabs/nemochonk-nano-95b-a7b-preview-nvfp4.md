# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen
NemoChonk-Nano-95B-A7B-Preview-NVFP4 es la version cuantizada en formato NVFP4 del modelo Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos, desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. Esta variante ha sido generada por Xylolabs y utiliza el formato `nvfp4-pack-quantized` de `compressed-tensors`, lo que reduce los pesos a 65,62 GB repartidos en cuatro shards de safetensors.

El modelo original esta disenado para cargas de trabajo de alto volumen en un unico GPU, con una ventana de contexto de 1M de tokens y entrada multimodal (texto e imagen). Esta cuantizacion NVFP4 busca mantener la fidelidad del modelo original (KL medio de 0,002984 en W4A16 y 0,025992 en W4A4) mientras permite servir el modelo en una H200, B200 o DGX Spark de 128 GB, con ahorros de memoria y latencia respecto al checkpoint nativo MXFP4 + BF16.

Es relevante ahora porque el ecosistema de cuantizacion de precision 4 bits para modelos MoE de gran tamano en produccion (vLLM con backend `humming`) esta madurando, y porque la licencia Mistral 5 Ecosystem Open-Weight permite uso comercial con condiciones, algo critico para despliegues empresariales. No obstante, la model card advierte que el modelo no debe usarse para diagnostico medico, asesoria legal u otras decisiones de alto riesgo sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano Preview), con torre de vision |
| Parametros totales | 95,2B (base); 65,62 GB en NVFP4 |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`, `group_size=16`); pesos FP4 E2M1, escalas FP8 E4M3 por bloque de 16, escalas globales calibradas; capas no-expert en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (requiere atribucion, ver NOTICE) |
| Formato de pesos | safetensors (`compressed-tensors`), 4 shards; existen GGUF, MLX-4bit, MLX-3bit, MLX-2bit y Strata |

## Arquitectura y entrenamiento
El checkpoint base es un modelo MoE de la familia Mistral 5 Preview, entrenado conjuntamente por Mistral y NVIDIA. Segun la model card, el modelo usa 28 capas MoE en el tronco principal con 512 expertos por capa, mas una capa MTP (multi-token prediction) y 4 bloques densos de FFN. La cuantizacion de Xylolabs aplica FP4 E2M1 a todos los expertos MoE enrutados (incluidos los de la capa MTP y los bloques densos de FFN), mientras que la torre de vision, los embeddings de tokens, la cabeza de salida, los bloques de atencion (GDP y DSA), los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no-expert de MTP permanecen en BF16.

No se dispone en la informacion proporcionada del numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card destaca como innovaciones tecnicas el razonamiento con esfuerzo configurable (low, high, max), una ventana de 1M tokens, la arquitectura MoE con 512 expertos por capa, el uso de bloques de atencion GDP y DSA, y el tokenizador n4-v6 con ~262k de vocabulario. La cuantizacion NVFP4 usa escalas de bloque-16 en FP8 E4M3 calibradas globalmente en pesos y activaciones.

## Capacidades
- Generacion de texto con entrada multimodal (texto e imagen, salida de solo texto).
- Razonamiento ajustable mediante el parametro de esfuerzo (`low`, `high`, `max`; por defecto `high`).
- Capacidades de codigo y generacion de codigo en produccion (tarea mencionada en la model card base).
- Traduccion y procesamiento multilingue en aproximadamente 50 idiomas.
- Procesamiento de documentos largos y sesiones agenticas extendidas gracias a 1M de tokens de contexto.
- Atencion a imagenes como entrada (pipeline `image-text-to-text`).
- Capacidad de fine-tuning local segun la model card base (dirigida a investigadores).
- No se menciona explicitamente soporte de tool calling, function calling ni modo thinking en la informacion disponible; no confirmado.

## Casos de uso
- **Chat y copilotos en produccion de alto volumen**: el modelo ofrece inteligencia de clase frontera con solo 6,7B parametros activos, lo que recomienda la model card para cargas de chat y asistentes con coste de inferencia contenido.
- **Generacion de codigo con asistencia de repositorio**: con 1M tokens de contexto puede ingerir ficheros y documentacion completos para generar codigo contextualizado, aunque el soporte de tool calling no esta confirmado.
- **Procesamiento de documentos muy largos**: resumen, extraccion de datos y analisis de contratos o informes de hasta 1M tokens, gracias a la ventana extendida.
- **Traduccion multilingue**: aproximadamente 50 idiomas soportados permiten traduccion de textos tecnicos y de producto sin cambiar de modelo.
- **Flujos agenticos de multiples pasos**: las sesiones agenticas extendidas son un caso de uso destacado en la model card base, aprovechando la ventana de 1M tokens.
- **Analisis de imagenes y documentos escaneados**: la entrada multimodal permite procesar capturas, diagramas o paginas escaneadas y devolver texto o analisis.
- **Ajuste de razonamiento por peticion**: usar `low` para consultas simples y `max` para tareas analiticas dificiles reduce coste y latencia en entornos mixtos.
- **Fine-tuning e investigacion**: al ser un checkpoint abierto con licencia de pesos abiertos, los investigadores pueden adaptarlo localmente.

## Benchmarks y rendimiento
La model card del checkpoint cuantizado incluye una evaluacion mediana en NVIDIA H200 contra el checkpoint upstream nativo MXFP4 + BF16, sobre WikiText-2, Mistral v15 chat y texto ingles/coreano retenido (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 65,62 GB | 0,003309 | 0,002268 | 0,003373 | 0,002984 | 97,20% | 97,66% | 7/7 |
| Xylolabs W4A4_NVFP4 | 65,62 GB | 0,026479 | 0,017560 | 0,033938 | 0,025992 | 92,34% | 92,86% | 6/7 |

Las cifras indican que la variante W4A16 mantiene mejor la distribucion del modelo original (Mean KL ~0,003) mientras que W4A4 degrada algo mas (Mean KL ~0,026) pero aun obtiene Top-1 superior al 92%. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware
- **VRAM estimada**: el checkpoint ocupa 65,62 GB en disco; con overhead de KV cache y activaciones se recomienda ~80 GB de VRAM para contexto largo, aunque la model card de Mistral indica 1x H100 o 1x H200 (FP8) como hardware minimo para el modelo base.
- **GPU recomendadas**: NVIDIA H200, B200 o DGX Spark (128 GB) segun las instrucciones de despliegue del checkpoint; H100 tambien soportado por el modelo base.
- **Consumer GPU**: no cabe en consumer GPU de 24-48 GB; 65,62 GB de pesos NVFP4 excede ampliamente GDDR de RTX 4090. Existen variantes GGUF, MLX-2bit/3bit/4bit y Strata que podrian habilitar despliegues en Mac o GPUs de gama alta, pero no se dispone de cifras de VRAM para esas variantes.
- **Opciones de despliegue**: vLLM con el fork [Mistral5-NemoChonk-Preview](https://github.com/mistral/Mistral5-NemoChonk-Preview) (commit `16916ca8`), usando `--tokenizer-mode mistral --gpu-memory-utilization 0.8 --moe-backend humming`. Los metadatos de cuantizacion estan en `params.json` nativo, por lo que no se requiere `--quantization`. Estan disponibles otros formatos: GGUF, MLX-4bit, MLX-3bit, MLX-2bit y Strata.
- **Latencia y throughput**: no se proporcionan cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (NVFP4) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MXFP4 + BF16) |
| Xylolabs variante GGUF | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs variante MLX-4bit/3bit/2bit | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se dispone de resultados comparativos con modelos de otras familias (por ejemplo, alternativas MoE de similar tamano de terceros) en la informacion proporcionada.

## Limitaciones y advertencias
- La model card base indica explicitamente que el modelo no esta disenado para diagnostico medico, asesoria legal u otras decisiones de alto riesgo sin revision humana.
- La cuantizacion W4A4 degrada mas la fidelidad (Mean KL ~0,026 frente a ~0,003 en W4A16), y el modelo cuantizado puede alucinar o perder precision en tareas sensibles en comparacion con el checkpoint nativo.
- El checkpoint NVFP4 requiere hardware NVIDIA compatible y el fork de vLLM indicado; no es portable a GPUs no soportadas sin conversion previa a GGUF o MLX.
- La licencia Mistral 5 Ecosystem Open-Weight License impone obligaciones de atribucion (ver NOTICE) y condiciones de uso comercial que deben revisarse antes de produccion.
- No se proporciona informacion sobre sesgos conocidos ni sobre comportamiento en idiomas distintos de los ~50 declarados.
- La model card indica que el modelo es una Preview, por lo que puede cambiar en versiones posteriores.
- El soporte de tool calling, function calling y modo thinking no esta confirmado en la informacion disponible.

## Enlaces
- [Checkpoint NVFP4 en Hugging Face](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4)
- [Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Variante GGUF](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF)
- [Variante MLX-4bit](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit)
- [Variante MLX-3bit](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit)
- [Variante MLX-2bit](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit)
- [Variante Strata](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model)
- [Repositorio Mistral5-NemoChonk-Preview (vLLM)](https://github.com/mistral/Mistral5-NemoChonk-Preview)
- [Licencia Mistral 5 Ecosystem Open-Weight License](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/LICENSE.md)
- [NOTICE de atribucion](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/NOTICE)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/accuracy-by-size.csv)
