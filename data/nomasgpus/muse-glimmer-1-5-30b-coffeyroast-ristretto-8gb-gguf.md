# noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-Ristretto-8GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CoffeyRoast-Ristretto-8GB-GGUF es una cuantización GGUF de 2 bits del modelo multimodal denso Muse-Glimmer-1.5-30B (desarrollado por meta-models), publicada por el usuario noMasGPUs. El objetivo es comprimir un modelo de 30.000 millones de parámetros y 52 capas hasta aproximadamente 7,5-8,0 GiB para que quepa en una GPU de 8 GB reales con contexto de 16K y soporte de visión, manteniendo una calidad utilizable.

La técnica principal es la denominada Super-Block Scale Baking (SBSB): en lugar de añadir adaptadores LoRA o podar capas, se entrenan los vectores de ganancia RMSNorm y multiplicadores factorizados por fila y super-bloque, y se "hornean" directamente en los bytes FP16 de escala (`ggml_half d`) ya existentes en el GGUF. El resultado son cero bytes adicionales, cero VRAM extra y cero sobrecoste de latencia en llama.cpp, Ollama y LM Studio sin modificar.

Es relevante porque demuestra que un modelo multimodal de 30B puede ejecutarse en hardware de consumo de gama media-alta (RTX 5080 de 16 GB, o GPUs de 8 GB con contexto reducido) con una degradación de perplejidad controlada (3,876-3,990 frente a 2,780 del Q8_0 de referencia) y sin dependencias de runtime propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, con 13 capas de atención Global NoPE y capas SWA), según la model card del cuantizador |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K verificado en 8 GB (7.974 MiB totales); variante Max8GB hasta 32K (8.686 MiB); el modelo base soporta más según referencias del autor (hasta 64K en la variante Espresso) |
| Tipos de cuantizacion | GGUF híbrido: IQ2_XXS / IQ2_XS en la mayoría de tensores, NVFP4 (Blackwell) o Q4_K/Q8_0 (Universal) en capas críticas (atención Global NoPE, proyecciones K/V, `ffn_down` con outliers), Q3_K en `token_embd` (en RAM de host), escalas FP16 horneadas vía SBSB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 30B parámetros y 52 capas, con 13 capas de atención Global NoPE y capas SWA (sliding window attention). El cuantizador identificó que la cuantización estándar a 2 bits (`IQ2_XXS`, 7,55 GiB) degrada gravemente el modelo (PPL 4,912, 6/12 en tests de código), que el LoRA de recuperación añade ~184 MiB de VRAM y ~30% de latencia, y que la poda estructural (capas SWA o neuronas SwiGLU) falla catastróficamente (PPL 5,97-64,72 incluso en Q8_0).

La solución SBSB combina tres elementos: (1) arquitectura mixta sin tensores de 1 bit, con protección en NVFP4/Q4_K/Q8_0 de las capas con mayores ratios de outliers (hasta 10.586× en `ffn_down` de `blk.0` y `blk.48`) y corrección exacta de normas `bf16(w+1)`; (2) destilación end-to-end por Forward-KL esparsa Top-64 a través de las 52 capas congeladas, con backpropagation manual y checkpointing de activaciones sobre una única RTX 5080 de 16 GB, usando hasta 245.760 tokens disjuntos (chat, razonamiento, tool calling, 36 módulos de la stdlib de Python y 4 ficheros C++); y (3) horneado de escalas por super-bloque de 256 pesos, entrenando 313 vectores de ganancia RMSNorm F32 (1,4M parámetros) junto con multiplicadores factorizados por fila y super-bloque (3,0M-15,2M parámetros en 271-312 matrices cuantizadas), con error relativo L2 verificado inferior al 0,021% frente a `ggml-base.dll`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 16K tokens en configuración de 8 GB (hasta 32K en la variante Max8GB).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), con evaluación de visión 4/4 en el conjunto de pruebas del autor.
- Generación de código: 12/12 en tests ejecutables de algoritmos Python en la variante Max8GB (temperatura 0,0) y 10/12 en la variante True8GB Blackwell.
- Razonamiento con modo de pensamiento y tool calling, presentes en los datos de destilación según la model card.
- Recuperación de información en contexto largo (NIAH) con 100% de acierto hasta 15,6K tokens (20K en Max8GB).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de 8 GB: el modelo puede procesar imágenes y texto con 16K de contexto en 7.974 MiB de VRAM totales, adecuado para entornos donde no hay GPUs de datacenter.
- Generación de código en local para desarrolladores: los 10/12-12/12 en tests ejecutables de Python permiten integrarlo en flujos de autocompletado o generación de scripts en máquinas con RTX 5080 o GPUs de 8-16 GB.
- Análisis de documentos técnicos largos: la recuperación NIAH del 100% hasta 15,6K tokens permite resumir y responder preguntas sobre informes o código de hasta ese tamaño.
- Agentes con tool calling en producción ligera: el soporte de function calling y razonamiento multi-paso permite orquestar tareas con APIs externas sin depender de servicios en la nube.
- Prototipado de aplicaciones de visión por computador: la modalidad imagen-texto con 4/4 en el conjunto de pruebas permite clasificación y descripción de imágenes en local.
- Inferencia en portátiles o equipos con GPU de consumo: la compatibilidad con Ollama y LM Studio sin modificaciones facilita el despliegue en entornos de desarrollo sin infraestructura dedicada.
- Evaluación comparativa de técnicas de cuantización: el modelo sirve como referencia reproducible para estudiar el impacto de SBSB frente a IQ2_XXS estándar en tareas de código y perplejidad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre un conjunto de evaluación disjunto de 20 fragmentos técnicos/de código, con PPL y KLD frente al Q8_0 de referencia (PPL 2,7804):

| Modelo | Tamano disco | VRAM total (16K) | PPL disjunta | KLD medio | Top-1 Match | Codigo Python (12 tareas) | NIAH | Vision 4 cuadrantes | Velocidad decode (RTX 5080) |
|---|---|---|---|---|---|---|---|---|---|
| Q8_0 referencia | 27,57 GiB | — | 2,780 | 0,0000 | 100,0% | 12/12 (100%) | 100% | 4/4 | — |
| Espresso NVFP4 (16 GB) | 13,21 GiB | 15,38 GiB (64K) | 3,215 | 0,1835 | 87,9% | 12/12 (100%) | 100% (41K) | 4/4 | 259,5 t/s |
| IQ2_XXS estándar | 7,55 GiB | 8.139 MiB | 4,912 | 0,6919 | 74,16% | 6/12 (50,0%) | — | — | 88,9 t/s |
| Ristretto-Blackwell-True8GB | 7,49 GiB | 7.974 MiB | 3,933 | 0,4436 (-35,9%) | 80,51% | 10/12 (83,3%) | 100% (15,6K) | 4/4 | 88,4 t/s |
| Ristretto-Universal-True8GB | 7,49 GiB | 7.976 MiB | 3,990 | 0,4569 (-34,0%) | 80,29% | 8/12 (66,7%) | 100% (15,6K) | 4/4 | 88,4 t/s |
| Ristretto-Blackwell-Max8GB | 8,02 GiB | 8.686 MiB (32K) | 3,876 | 0,4150 (-40,0%) | 80,73% | 12/12 (100%) | 100% (20K) | 4/4 | no disponible |

## Requisitos de hardware

- VRAM estimada: 7.974 MiB totales en la variante True8GB con 16K de contexto y visión; 8.686 MiB en la variante Max8GB con 32K de contexto. El peso en GPU es de 6,95 GiB (True8GB) o 7,48 GiB (Max8GB); `token_embd` se mantiene en RAM de host.
- GPU recomendadas: RTX 5080 (16 GB) para entrenamiento y pruebas; el modelo está pensado para GPUs de 8 GB reales. La variante Blackwell usa NVFP4 y requiere arquitectura Blackwell; la variante Universal usa Q4_K/Q8_0 y funciona en cualquier GPU compatible con llama.cpp.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB con contexto de 16K y visión (con `--no-mmproj-offload` para descargar el multimodal a CPU).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio sin modificaciones. El autor indica compatibilidad 100% con estos runtimes.
- Latencia y throughput: 88,4 t/s de decode en RTX 5080 para las variantes Ristretto True8GB; 88,9 t/s para IQ2_XXS estándar (sin sobrecoste de latencia). La variante Espresso NVFP4 alcanza 259,5 t/s con 64K de contexto.
- Caché KV: híbrida `q4_0` Global / `f16` SWA en las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL disjunta | Codigo Python | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Q8_0 (referencia) | 30B denso | no disponible | 2,780 | 12/12 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B Espresso NVFP4 | 30B denso | 64K | 3,215 | 12/12 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B IQ2_XXS estándar | 30B denso | 16K | 4,912 | 6/12 | Apache 2.0 | Hugging Face |
| Ristretto-True8GB (este modelo) | 30B denso | 16K | 3,933-3,990 | 10/12 (Blackwell) / 8/12 (Universal) | Apache 2.0 | Hugging Face |
| Ristretto-Max8GB | 30B denso | 32K | 3,876 | 12/12 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits implica pérdida de calidad medible: la PPL disjunta sube de 2,780 (Q8_0) a 3,876-3,990, y el Top-1 Match baja al 80,3-80,7%. No es equivalente al modelo original en tareas sensibles a precisión.
- La variante Universal obtiene 8/12 en código Python frente a 10/12 de la Blackwell True8GB y 12/12 de la Max8GB; la elección de variante afecta al rendimiento en tareas de programación.
- La variante Blackwell requiere GPUs con soporte NVFP4 (arquitectura Blackwell); en GPUs anteriores debe usarse la variante Universal.
- El multimodal (visión) se ejecuta en CPU con `--no-mmproj-offload` en las mediciones del autor; el rendimiento de visión dependerá de la CPU del sistema.
- Los datos de benchmarks proceden únicamente del autor del cuantizador y no han sido replicados de forma independiente en la información disponible.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento en dominios fuera de los evaluados (código, chat, razonamiento, tool calling, visión).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus términos deben verificarse en el repositorio original de meta-models.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-Ristretto-8GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release hermano CoffeyRoast GGUF: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Release Uncensored CoffeyRoast GGUF: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-Uncensored-CoffeyRoast-GGUF
