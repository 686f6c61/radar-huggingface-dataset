# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una cuantización de precisión ultrabaja del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura híbrida `bailing_hybrid`, que en su versión original (FP8) ronda los 572.000 millones de parámetros totales. Esta build concreta reduce las proyecciones de los expertos enrutados a FP4 (formato NVFP4, E2M1 con escalas FP8 E4M3 por bloque de 16 elementos), manteniendo en BF16 las capas densas, la atención, los expertos compartidos, los routers, los embeddings y la cabeza de salida.

El interés de esta ficha está en la técnica de cuantización: Xylolabs aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque, shrinkage empírico bayesiano ponderado por aciertos para expertos con pocas activaciones y refit Gauss-Seidel de escalas, además de descenso por coordenadas E2M1. Según la model card, esto reduce el error Hessiano-MSE un 57,15 % frente a RTN (63,00 % en la capa MTP 72) y mantiene una KL media de 0,0269 en W4A16 frente a 0,0313 de RTN.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con un peso de 345,53 GB en 72 shards, sin renunciar a una calidad cercana al checkpoint FP8 original. Es relevante porque demuestra que la cuantización NVFP4 con calibración Hessiana es viable en modelos MoE de escala industrial y con licencia MIT, aunque su huella de memoria sigue exigiendo hardware de gama alta (H200, H100, A100 de 80 GB en configuraciones multi-GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`bailing_hybrid`), con capa MTP nativa (capa 72) |
| Parametros totales | 572.120.680.768 (572,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupo de 16 con escalas FP8 E4M3 y escalas globales FP32; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors` `nvfp4-pack-quantized`), 72 shards, 345,53 GB; tambien disponible en GGUF |
| Numero de expertos | 512 expertos enrutados por capa, en capas 4 a 71 mas capa MTP 72 |
| Proyecciones cuantizadas | 105.984 proyecciones de experto (`gate_proj`, `up_proj`, `down_proj`) |
| Tensores en BF16 | 1.409 tensores no-experto (capas densas 0-3, atencion, expertos compartidos, routers, RMSNorm, embeddings, `lm_head`) |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repo | 345,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE híbrido identificado como `bailing_hybrid`, con 512 expertos enrutados por capa en las capas 4 a 71 y una capa MTP (multi-token prediction) nativa en la posición 72. Las capas 0 a 3 son densas. El checkpoint original de inclusionAI se distribuye en FP8, y esta versión de Xylolabs lo reconvierte: 648 pesos no-experto en FP8 se dequantizan sin pérdida a BF16 y 761 tensores nativos BF16 se copian bit a bit.

El proceso de cuantización es el elemento técnico diferencial. Se calibran las 105.984 proyecciones de experto con Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, shrinkage empírico bayesiano ponderado por aciertos para expertos con pocas activaciones, refit Gauss-Seidel de escalas FP8 E4M3 y descenso por coordenadas E2M1. La calibración usa 128 x 1024 tokens limpios sin solapamiento de 48 caracteres con los textos de evaluación BAR. Se unifican las escalas globales por experto (`w1_weight_global_scale == w3_weight_global_scale`) para compatibilidad con FusedMoE de vLLM, y se generan tensores `input_global_scale` calibrados por proyección para ejecución W4A16 y W4A4. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base LingSante-3.1-flash.
- Razonamiento multi-paso y decodificación con capa MTP nativa (multi-token prediction), que puede acelerar la generación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o thinking mode: no disponible en la información proporcionada.
- Ejecución en dos modos de cuantización de activaciones: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 emuladas en software sobre Hopper SM90).

## Casos de uso

- Despliegue de un MoE de gran escala con licencia MIT: el modelo permite servir un LLM de 572.000 millones de parámetros en entornos con GPUs de 80 GB o más, usando la build NVFP4 para reducir el peso a 345,53 GB y repartirlo en 72 shards con streaming desde RAM de host.
- Investigación en cuantización: sirve como referencia reproducible para comparar Full-Hessian Block-OBS frente a RTN en modelos MoE, ya que la model card publica métricas de KL y top-1 sobre WikiText-2, Chat y Held-out.
- Evaluación de calidad post-cuantización en pipelines de MLOps: el checkpoint incluye checksums SHA-256 de los 72 shards en MANIFEST, lo que facilita la verificación de integridad en despliegues automatizados.
- Generación de texto conversacional en producción con W4A16: la KL media de 0,0269 y el top-1 del 95,02 % en WikiText-2 lo hacen adecuado para tareas donde se prioriza fidelidad al modelo original sobre velocidad.
- Experimentación con decodificación especulativa: la capa MTP 72 nativa, cuantizada con calibración específica (63,00 % de reducción Hessiano-MSE), puede aprovecharse para acelerar la generación en frameworks que soporten multi-token prediction.
- Benchmarking de hardware Hopper: la build W4A4 emula la cuantización de activaciones en software sobre SM90, lo que permite validar el comportamiento numérico antes de invertir en kernels nativos FP4.
- Fine-tuning o adaptación sobre base cuantizada: al mantener en BF16 las capas densas, atención, routers y `lm_head`, es posible aplicar técnicas de adaptación ligera sin tocar los expertos FP4.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al checkpoint FP8 original (dequantizado a BF16), medidas en una única NVIDIA H200 de 141 GB con PyTorch y transformers, sobre tres textos de evaluación BAR (WikiText-2, Chat, Held-out) en posiciones 256-510.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02 % | 0,017114 | 95,78 % | 0,024458 | 94,26 % | 0,026936 | 40/40 |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91 % | 0,028101 | 94,25 % | 0,045484 | 91,88 % | 0,049677 | 39/40 |
| RTN NVFP4 mismo tamano (W4A16) | 345,53 GB | 0,042818 | 94,69 % | 0,021231 | 95,15 % | 0,029897 | 93,49 % | 0,031315 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 345,53 GB | 0,078658 | 92,51 % | 0,032126 | 94,05 % | 0,051130 | 91,66 % | 0,053971 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso completo en NVFP4 ocupa 345,53 GB, por lo que no cabe en una sola GPU de consumo. Se necesita una H200 de 141 GB con streaming de shards desde RAM de host (configuración usada por el autor) o un despliegue multi-GPU con al menos 4-5 GPUs de 80 GB (A100/H100) para alojar el checkpoint completo.
- GPU recomendadas: NVIDIA H200 (141 GB) para la configuración de referencia; H100 SXM 80 GB y A100 80 GB en configuraciones multi-GPU; la emulación W4A4 solo está validada sobre Hopper SM90.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con el checkpoint completo. La versión GGUF publicada por el mismo autor podría permitir despliegues con offloading parcial, pero no se dispone de datos de VRAM para esa build.
- Opciones de despliegue: PyTorch + transformers con `trust_remote_code=True` (método validado por el autor); el formato `compressed-tensors` `nvfp4-pack-quantized` está pensado para compatibilidad con vLLM FusedMoE, aunque la model card indica que no se incluye una ejecución multi-GPU de `vllm serve` por exceder la memoria de una sola GPU. También hay una build GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible. No se publican cifras de tokens por segundo ni de latencia en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs LingSante-3.1-flash-NVFP4 | 572,12 mil M | no disponible | NVFP4 W4A16/W4A4 (345,53 GB) | MIT | Hugging Face |
| inclusionAI LingSante-3.1-flash (base) | 572,12 mil M | no disponible | FP8 original | MIT | Hugging Face |
| Xylolabs LingSante-3.1-flash-GGUF | 572,12 mil M | no disponible | GGUF | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~570.000 millones con cuantización FP4) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación medible: la KL media sube de 0 (control FP8) a 0,0269 en W4A16 y a 0,0497 en W4A4, con caída de top-1 de hasta 3,14 puntos porcentuales en Held-out para W4A4.
- W4A4 se emula en software sobre Hopper SM90; no hay kernels nativos validados, por lo que el rendimiento real en producción puede diferir del medido en el benchmark.
- El checkpoint completo (345,53 GB) excede la memoria de una sola GPU, lo que obliga a streaming desde RAM de host o despliegue multi-GPU; no se incluye una receta de `vllm serve` validada.
- Sesgos conocidos: no disponible en la información proporcionada; deben evaluarse los del modelo base inclusionAI/LingSante-3.1-flash.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la cuantización puede amplificar errores en tareas de razonamiento largo.
- Idiomas soportados: no disponible; no se confirma cobertura multilingüe ni calidad por idioma.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en ventanas largas tras la cuantización.
- Restricciones de licencia: MIT permite uso comercial, pero debe revisarse el NOTICE y la licencia del modelo base para obligaciones de atribución.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del checkpoint; conviene auditar el código antes de desplegar en producción.
- La calibración se hizo con 128 x 1024 tokens sin solapamiento con los textos de evaluación, pero el rendimiento fuera de ese dominio no está medido.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revision upstream: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Build GGUF del mismo autor: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md (en el repositorio del modelo)
- CSV de precisión por tamaño: accuracy-by-size.csv (en el repositorio del modelo)
- Manifiesto de checksums: MANIFEST (en el repositorio del modelo)
