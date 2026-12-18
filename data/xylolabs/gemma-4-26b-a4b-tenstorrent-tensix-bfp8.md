# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8` es un paquete de pesos cuantizados en formato block floating point (BFP) del modelo base `google/gemma-4-26B-A4B`, preparado por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). No es un modelo nuevo: es una redistribución optimizada del modelo multimodal image-text-to-text de Google, con los tensores de atención, MLP y expertos enrutados almacenados en `bfloat8_b` y el resto en `bf16`.

La ficha se centra en la carpeta `bfp8-packed/`, que ocupa 30,168 GB empaquetados y presenta una divergencia media de KL de 0,00268 frente al modelo original, medida sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. El modelo base es un Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, según la nomenclatura A4B.

Su relevancia radica en que permite desplegar un modelo MoE multimodal de gran tamaño sobre hardware no-GPU de Tenstorrent, con decodificación trazada y soporte de imagen y texto. El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text; inferencia sobre núcleos Tensix (tt-metal/ttnn) |
| Parametros totales | 26B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | ~4B (según sufijo A4B del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (atención, MLP y expertos enrutados) y `bf16` para el resto; también existe variante `bfloat4_b` en `bfp4-packed/` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix (`bfp8-packed/`, `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` es un transformer Mixture-of-Experts con capacidades multimodales de entrada (imagen y texto). La versión publicada por Xylolabs no reentrena ni ajusta el modelo: aplica una cuantización de tipo block floating point con GPTQ (`tensix-bfp-gptq`) y empaqueta los pesos en un layout específico para los núcleos Tensix de Tenstorrent, de modo que puedan consumirse mediante `ttnn` y `tt-metal` sin conversión en tiempo de ejecución.

La cuantización se aplica de forma selectiva: las capas de atención, las MLP y los expertos enrutados se almacenan en `bfloat8_b` (o `bfloat4_b` en la variante BFP4), mientras que el resto de tensores permanece en `bf16`. La calidad se evalúa con divergencia KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano (texto plano): 0,00268 para BFP8 y 0,04541 para BFP4. Los pesos pueden desempaquetarse a BF16 con la herramienta `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma 4.
- Procesamiento multimodal image-text-to-text: acepta imagen y texto como entrada (soportado en Blackhole con `tensix-runner` a partir del commit `75a66da`).
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Paralelismo de tensor (TP2 y TP4) para escalar a varias chips Blackhole (TT-QuietBox 2).
- Decodificación trazada (traced decode) con coincidencia greedy verificada frente a transformers: 32/32 en 1 chip, TP2 y TP4, con PCC por capa ≥ 0,999977.
- Soporte de decodificación especulativa MTP en el stack (desactivada en las mediciones publicadas).
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo MoE de 26B con entrada de imagen y texto sobre Blackhole p300c o TT-QuietBox 2, aprovechando el formato empaquetado para evitar conversiones en tiempo de ejecución.
- Servicio de preguntas y respuestas sobre imágenes en entornos de borde o centros de datos con NPU: el modelo acepta `--image` en `tensix-runner` y mantiene coherencia numérica con transformers (PCC ≥ 0,999979), lo que permite sustituir GPUs por NPUs en pipelines existentes.
- Evaluación de eficiencia energética: las mediciones publicadas (62,4 W y 0,612 J/tok en 1 chip Blackhole para BFP4) permiten usar este paquete para estudios de consumo por token en cargas de batch 1.
- Prototipado de modelos MoE grandes en entornos con memoria limitada: la variante BFP8 reduce el peso empaquetado a 30,168 GB (frente a los 44 GB del repositorio completo), facilitando el ajuste en nodos con memoria restringida.
- Investigación en cuantización block floating point: el paquete incluye métricas KL sobre dos corpus (inglés y coreano) y permite comparar BFP4 frente a BFP8 con la misma tubería de evaluación.
- Integración en stacks de inferencia basados en tt-metal/ttnn: los pesos empaquetados se consumen directamente por `tensix-runner` con `tensix-kernels`, útil para equipos que desarrollan kernels o runners sobre Tensix.
- Desempaquetado a BF16 para fine-tuning o evaluación en GPU: la herramienta `tensix-bfp-gptq` permite recuperar los pesos en BF16 y reutilizarlos en transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |

Calidad de cuantización (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atención, MLP y expertos; resto `bf16` | 17,926 | 0,04541 |
| `bfp8-packed/` | `bfloat8_b` en atención, MLP y expertos; resto `bf16` | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras de rendimiento publicadas corresponden únicamente a la variante BFP4; no hay mediciones de throughput para BFP8 en la model card.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para NPUs Tenstorrent (Wormhole y Blackhole), no para GPU.
- Memoria de pesos: 30,168 GB empaquetados en BFP8; 17,926 GB en BFP4. El repositorio completo ocupa 44,0 GB.
- GPU recomendadas: no disponible; el formato Tensix no es directamente consumible por GPUs. Para GPU habría que desempaquetar a BF16 con `tensix-bfp-gptq`.
- Cabe en consumer GPU: no disponible para el formato empaquetado; en BF16 el modelo base de 26B supera la memoria de GPUs de consumo habituales.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado con `tensix-bfp-gptq`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: en Blackhole p300c con BFP4, pp512 de 2.519,67 tok/s y tg128 de 89,28 tok/s con 1 chip; 3.098,96 y 103,71 con TP2; 3.338,33 y 105,24 con TP4. Consumo de 62,4 W (1 chip), 112,5 W (TP2) y 199,6 W (TP4); 0,612, 0,921 y 1,620 J/tok respectivamente. Para BFP8 no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8` | 26B totales, ~4B activos (sin verificar) | no disponible | Tensix BFP8 empaquetado, NPU Tenstorrent | apache-2.0 | Hugging Face, 172 descargas, 1 like |
| `google/gemma-4-26B-A4B` (modelo base) | 26B totales, ~4B activos (sin verificar) | no disponible | Pesos originales para transformers | apache-2.0 (según esta ficha) | Hugging Face (modelo base referenciado) |
| `Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix` (variante BFP4) | 26B totales, ~4B activos (sin verificar) | no disponible | Tensix BFP4 empaquetado, NPU Tenstorrent | apache-2.0 | Mismo repositorio, carpeta `bfp4-packed/` |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal cuantizado para NPU) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está acoplado al stack de Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner`, `tensix-kernels`): no se puede cargar directamente en transformers ni en runners de GPU sin desempaquetar a BF16.
- La cuantización introduce pérdida de calidad medible: KL media de 0,00268 en BFP8 y 0,04541 en BFP4 sobre el corpus evaluado. La evaluación cubre solo texto plano en inglés y coreano; no hay métricas de calidad para entradas de imagen.
- El recuento de parámetros (26B totales, ~4B activos) proviene del nombre del modelo base y está marcado como no verificado; no debe inferirse el tamaño de los pesos ni los requisitos de memoria a partir de él.
- Las mediciones de rendimiento publicadas son únicamente para BFP4, con batch 1, decodificación trazada y MTP desactivado; no representan cargas de producción con batch alto ni con decodificación especulativa.
- La coincidencia con transformers se verificó solo en decodificación greedy de 32 tokens; no hay validación publicada para muestreo, contextos largos o entradas multimodales más allá de la ejecución básica con `--image`.
- No se han publicado datos de sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 se declara en el repositorio y en la model card, pero la información sobre la licencia del modelo base no se detalla más allá de esa afirmación.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
- Licencia: `LICENSE` dentro del repositorio del modelo
- Modificaciones: `NOTICE` dentro del repositorio del modelo
