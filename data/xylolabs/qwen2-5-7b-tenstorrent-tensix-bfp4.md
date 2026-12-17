# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen2.5-7B de Alibaba Qwen, empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo mantiene la arquitectura transformer decoder-only del original, pero sustituye los pesos estándar por tiles Tensix empaquetados con precisión de bloque: `bfloat4_b` en las capas MLP, `bfloat8_b` en atención y `bf16` en el resto. El resultado es un artefacto de 6,269 GB (frente a los 9,121 GB de la variante BFP8) con una divergencia media de KL de 0,05152 respecto al BF16 original.

El proyecto está orientado a despliegue en hardware Tenstorrent mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`. Su relevancia reside en que permite ejecutar un modelo de 7B en un único chip Blackhole p300c con un consumo medido de 70,3 W y una eficiencia de 1,206 J/token en decodificación, lo cual es competitivo para inferencia en el borde o en entornos con restricciones energéticas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) |
| Parametros totales | 7B (modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`); BFP8 (atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetable a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only con atención completa y capas MLP estándar. La cuantización aplicada es de tipo block floating point (BFP), una técnica que agrupa bloques de valores y comparte un exponente común, reduciendo el número de bits por peso mientras preserva el rango dinámico. En la variante BFP4, las capas MLP usan `bfloat4_b` (4 bits por peso en formato de bloque), la atención usa `bfloat8_b` (8 bits) y el resto se mantiene en `bf16`. La variante BFP8 usa `bfloat8_b` en atención y MLP, con `bf16` en el resto.

Los pesos están empaquetados como tiles Tensix para su carga directa en los NPU de Tenstorrent. No se proporcionan en la información disponible detalles sobre el proceso de cuantización (si fue GPTQ, calibración, número de muestras, etc.), aunque el repositorio asociado se denomina `tensix-bfp-gptq`, lo que sugiere un enfoque GPTQ. La divergencia medida (KL media de 0,05152 para BFP4 y 0,00133 para BFP8 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano) indica que BFP4 introduce una degradación notable pero controlada, mientras que BFP8 es prácticamente indistinguible del BF16.

## Capacidades

- Generación de texto en inglés (idioma declarado en la model card).
- Razonamiento y respuesta a instrucciones heredadas de Qwen2.5-7B.
- Generación de código y matemáticas (capacidades del modelo base Qwen2.5-7B).
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en la cuantización).
- Capacidades multilingües limitadas al inglés según la model card (el modelo base Qwen2.5-7B soporta más idiomas, pero la ficha declara solo `en`).
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `ttnn`.
- Desempaquetado a BF16 para uso con transformers u otros runtimes.

## Casos de uso

- Inferencia en el borde con Tenstorrent Blackhole: el modelo cabe en un único chip p300c con 70,3 W de consumo y 57,82 tok/s en decodificación, adecuado para despliegues en entornos con presupuesto energético ajustado.
- Servicio de generación de texto en inglés de baja latencia: con 4.296 tok/s en prefill (pp512) y 57,82 tok/s en decode (tg128) en un solo chip, es viable para aplicaciones interactivas de un solo usuario o lotes pequeños.
- Prototipado de pipelines de IA en hardware Tenstorrent: permite validar modelos de 7B en Wormhole o Blackhole antes de escalar a modelos mayores, usando el mismo stack `tt-metal`/`ttnn`.
- Evaluación de cuantización BFP: la disponibilidad de dos variantes (BFP4 y BFP8) con métricas KL publicadas facilita estudios comparativos de precisión frente a rendimiento energético.
- Generación de código en entornos locales: al ser una cuantización de Qwen2.5-7B, conserva capacidades de generación de código, útil en estaciones de trabajo con aceleradores Tenstorrent.
- Investigación en eficiencia energética: los datos de J/token (1,206 para BFP4, 1,686 para BFP8) permiten comparar el coste energético de la inferencia frente a GPU convencionales.
- Despliegue en entornos aislados o sin GPU: al ejecutarse sobre NPU Tenstorrent, ofrece una alternativa a CUDA para inferencia de modelos de 7B en inglés.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decode trazado simple, MTP desactivado):

| Folder | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |

Calidad de cuantización (KL media respecto a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Folder | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 6,269 | 0,05152 |
| BFP8 `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,121 | 0,00133 |

Verificación de corrección: greedy-32 coincide con transformers (32/32, PCC por capa >= 0,999813) según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM; el modelo se ejecuta en NPU Tenstorrent. Tamaño empaquetado: 6,269 GB (BFP4) y 9,121 GB (BFP8).
- Hardware recomendado: Tenstorrent Blackhole (p300c, TT-QuietBox 2) y Wormhole, según la model card.
- No cabe en GPU consumer: el formato de pesos es específico de Tensix; para GPU habría que desempaquetar a BF16 (13,2 GB de repo) y usar el modelo base Qwen2.5-7B.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para usar con transformers u otros runtimes.
- Latencia y throughput: ver tabla de benchmarks (57,82 tok/s decode en BFP4 con un chip Blackhole; 4.296 tok/s prefill).
- Consumo: 70,3 W (BFP4) y 74,2 W (BFP8) en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7B | No disponible | Tiles Tensix BFP4, NPU Tenstorrent | Apache 2.0 | Hugging Face (119 descargas) |
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP8 | 7B | No disponible | Tiles Tensix BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face (mismo repo) |
| Qwen/Qwen2.5-7B (base) | 7B | No disponible en esta ficha | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B | 7B | No disponible | GGUF, AWQ, GPU/CPU | Apache 2.0 | Hugging Face (comunidad) |

La comparativa con cuantizaciones GGUF o AWQ no está respaldada por datos de rendimiento en la información proporcionada; solo se dispone de las métricas de las dos variantes BFP de Xylolabs.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,05152 respecto a BF16, notablemente superior a la de BFP8 (0,00133); puede degradar tareas sensibles a precisión.
- El modelo está declarado solo en inglés; no se garantiza un rendimiento multilingüe adecuado aunque el modelo base lo soporte.
- Los pesos están empaquetados para Tensix; no son directamente utilizables en GPU o CPU sin desempaquetar a BF16.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8G) en la información disponible; el rendimiento en tareas específicas no está verificado.
- La model card no detalla el proceso de cuantización ni el conjunto de calibración, lo que limita la reproducibilidad.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y las modificaciones indicadas en `NOTICE`.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
