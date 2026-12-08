# txgsync/K2-Horizon-MoVA-36B-A4B-MLA-oQ4e

## Resumen

K2-Horizon-MoVA-36B-A4B-MLA-oQ4e es una cuantización experimental de 4 bits del modelo IFM/K2-Horizon-MoVA-36B-A4B, publicada por el usuario txgsync. Se trata de un transformer de tipo mixture-of-experts (MoE) con 37.710.999.252 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (A4B), cuyo rasgo distintivo es la sustitución de la atención grouped-query (GQA) por multi-head latent attention (MLA) en 38 de sus 48 capas, siguiendo el método TransMLA del artículo arXiv:2502.07864.

El objetivo del modelo es reducir drásticamente el tamaño del KV cache para permitir contextos muy largos (hasta 512K tokens) en equipos Apple Silicon con memoria unificada limitada. Frente a los 192 KiB por token del modelo original en BF16, esta variante consume 106,5 KiB por token en BF16, 75,3 KiB con caché q8 y 61,1 KiB con caché rq4, lo que permite sostener 512K tokens con unos 58 GB totales en un Mac de 96 GB o superior.

Es importante subrayar que no es el modelo estándar: la atención ha sido modificada y su salida difiere de la del modelo original (divergencia KL de 0,112 frente a 0,031 de la cuantización oQ4e del modelo GQA original). El autor lo etiqueta explícitamente como research-preview y recomienda usar el modelo original para trabajo de producción, reservando esta variante para experimentar con contextos muy largos en hardware con poca memoria. Los pesos están en formato safetensors con cuantización oQe (imatrix, precisión mixta) y la librería es MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con MLA (38 capas) y GQA (10 capas), conversión TransMLA |
| Parametros totales | 37.710.999.252 |
| Parametros activos | ~4B (denominación A4B) |
| Longitud de contexto | Hasta 512K tokens (máximo del modelo) |
| Tipos de cuantizacion | oQe de ~4 bits por peso (imatrix, precisión mixta); caché KV en BF16, q8 (por defecto) o rq4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con código custom (`k2_mla.py`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 48 capas. La modificación principal afecta a la atención: 38 capas usan MLA, donde cada capa mantiene un vector latente de 768 valores y una clave RoPE de 128 valores por token (896 valores por capa), y la atención calcula las claves y valores de las 32 cabezas de query a partir del latente. Las 10 capas restantes (32, 35, 37, 39, 41, 42, 43, 45, 46 y 47) conservan GQA con 8 cabezas de clave y 8 de valor de 128 valores cada una, porque en ellas MLA altera más la salida. La conversión sigue TransMLA con calibración sobre texto, y después se aplicó destilación desde el modelo original para entrenar las proyecciones MLA (proceso de "healing"). Los expertos enrutados, los expertos de valor, los routers y el resto de pesos son los originales del modelo base, recodificados.

Los datos de entrenamiento declarados son IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data. No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la reducción del KV cache mediante MLA híbrida, junto con dos formatos de caché comprimida: q8 (latente MLA y clave RoPE en 8 bits, divergencia KL +0,0004 frente a BF16) y rq4 (latente MLA en 4 bits tras rotación Walsh-Hadamard con semilla, clave RoPE en 8 bits, divergencia KL +0,004). Las 10 capas GQA mantienen claves y valores en BF16 en todos los formatos, lo que supone 40 KiB de cada token de caché.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline text-generation y etiqueta conversational.
- Procesamiento de contextos extremadamente largos, hasta 512K tokens, gracias a la atención MLA y a los formatos de caché q8 y rq4.
- Razonamiento y generación de código heredados del modelo base MoE (no verificados de forma independiente en esta variante).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documentan en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Ejecución en Apple Silicon mediante MLX (oMLX o mlx-lm) con Trust Remote Code habilitado.

## Casos de uso

- Análisis de documentos muy largos: con 512K tokens de contexto y caché rq4 (unos 58 GB totales en un Mac de 96 GB), el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sin trocear el texto.
- Investigación sobre atención eficiente: sirve como banco de pruebas para estudiar el impacto de TransMLA y de la compresión de caché en la calidad de salida, comparando la divergencia KL frente al modelo GQA original.
- Desarrollo y depuración en equipos Apple Silicon: permite ejecutar un MoE de 36B en memoria unificada de 64-128 GB con MLX, algo inviable con el modelo original en BF16 a contextos largos.
- Resumen y extracción de información sobre corpus extensos: el contexto de 128K-200K tokens con caché q8 (35 GB totales) encaja en Macs de 64 GB para tareas de summarization y question answering sobre grandes volúmenes de texto.
- Evaluación comparativa de cuantizaciones: junto con las variantes oQ8e, oQ6e y NanoSeedLM del mismo autor, permite medir el compromiso entre bits por peso y fidelidad al modelo original.
- Prototipado de asistentes conversacionales con memoria larga: la ventana de contexto permite mantener historiales de conversación muy extensos sin recortes agresivos, aunque limitado al inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta divergencia KL frente al modelo original GQA en BF16, sobre 31 ventanas de texto de 1.024 tokens (31.713 posiciones):

| Repositorio | Pesos | Tamano | Bits por peso | Divergencia KL |
|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-MLA | BF16 | 75,6 GB | 16,0 | 0,105 |
| K2-Horizon-MoVA-36B-A4B-MLA-oQ8e | oQe | 40,5 GB | 8,7 | 0,104 |
| K2-Horizon-MoVA-36B-A4B-MLA-oQ6e | oQe | 31,6 GB | 6,8 | 0,105 |
| K2-Horizon-MoVA-36B-A4B-MLA-oQ4e (este modelo) | oQe | 22,7 GB | 4,9 | 0,112 |
| K2-Horizon-MoVA-36B-A4B-MLA-NanoSeedLM-P4 | SeedLM | 22,2 GB | 4,7 | 0,113 |
| K2-Horizon-MoVA-36B-A4B-MLA-NanoSeedLM-P3 | SeedLM | 20,0 GB | 4,3 | 0,122 |
| K2-Horizon-MoVA-36B-A4B-oQ4e (GQA original, comparación) | oQe | 22,0 GB | 4,8 | 0,031 |

## Requisitos de hardware

- Pesos del modelo: 22,7 GB en oQ4e (4,9 bits por peso).
- VRAM/memoria unificada total estimada: unos 35 GB con 128K tokens en caché q8; unos 58 GB con 512K tokens en caché rq4 (ambos incluyen 2,5 GB para procesamiento de prompt).
- Hardware objetivo: Apple Silicon Macs con memoria unificada de 64, 96, 128 o 192 GB. Con el límite por defecto de macOS (tres cuartos de la memoria), un Mac de 64 GB alcanza 235K tokens con caché BF16, 332K con q8 y 410K con rq4; uno de 96 GB llega a 466K con BF16 y 512K con q8 o rq4; desde 128 GB se alcanza el máximo de 512K en todos los formatos.
- No cabe en GPUs consumer convencionales (RTX 4090 con 24 GB) ni se documenta soporte para CUDA, vLLM, TGI, llama.cpp u Ollama; el despliegue es exclusivamente MLX.
- Opciones de despliegue: oMLX (versión con soporte `mlx_lm.models.k2_horizon`) o mlx-lm aplicando el parche `apply_k2_horizon_patch()`, ambos con Trust Remote Code habilitado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Divergencia KL vs. GQA BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-MLA-oQ4e (este) | 37,7B totales / ~4B activos | 512K | 0,112 | Apache 2.0 | MLX, Apple Silicon |
| K2-Horizon-MoVA-36B-A4B-MLA (BF16) | 37,7B totales / ~4B activos | 512K | 0,105 | Apache 2.0 | MLX, Apple Silicon |
| K2-Horizon-MoVA-36B-A4B-MLA-oQ8e | 37,7B totales / ~4B activos | 512K | 0,104 | Apache 2.0 | MLX, Apple Silicon |
| K2-Horizon-MoVA-36B-A4B-oQ4e (GQA original) | 37,7B totales / ~4B activos | Contexto original (KV cache mayor) | 0,031 | Apache 2.0 | MLX, Apple Silicon |

No se dispone de datos para comparar con modelos de otras familias o de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental (research-preview): la atención está modificada y la salida difiere de la del modelo original; el autor recomienda no usarlo para trabajo normal.
- Divergencia KL de 0,112 frente al modelo GQA original, muy superior a la de la cuantización equivalente del modelo original (0,031); la fidelidad es menor incluso que la de las variantes oQ8e y oQ6e.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la distorsión introducida por la conversión MLA y la cuantización de 4 bits; no hay evaluaciones de fidelidad factual publicadas.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la condición experimental y la falta de benchmarks desaconsejan su uso en producción.
- Dependencia de código custom (`k2_mla.py`) y de Trust Remote Code, lo que implica revisar el código antes de ejecutarlo.
- Soporte limitado a MLX y Apple Silicon; no hay rutas de despliegue en CUDA, vLLM, TGI, llama.cpp ni Ollama.
- La configuración de contexto largo requiere ajustar variables como `NSLM_MAX_CONTEXT` para seleccionar el formato de caché adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA-oQ4e
- Modelo base: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA
- Modelo original: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Variante oQ8e: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA-oQ8e
- Variante oQ6e: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA-oQ6e
- Variante NanoSeedLM-P4: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA-NanoSeedLM-P4
- Variante NanoSeedLM-P3: https://huggingface.co/txgsync/K2-Horizon-MoVA-36B-A4B-MLA-NanoSeedLM-P3
- Cuantización oQ4e del modelo GQA original: https://huggingface.co/mlx-community/K2-Horizon-MoVA-36B-A4B-oQ4e
- Paper TransMLA: https://arxiv.org/abs/2502.07864
- oMLX: https://github.com/jundot/omlx
