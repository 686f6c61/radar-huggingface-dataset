# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix es un paquete de pesos cuantizados de google/gemma-4-26B-A4B, preparado por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack tensix-runner, tensix-kernels y TT-NN. No es un modelo entrenado desde cero, sino una conversión del modelo multimodal image-text-to-text de Google a formatos de bloque flotante propietarios (bfloat4_b y bfloat8_b) empaquetados para el hardware Tensix.

La relevancia del paquete radica en que demuestra la viabilidad de ejecutar un modelo MoE de 26B parámetros totales (con 4B activos) en una única NPU Blackhole de 32 GB en la variante BFP4, con un coste medido de 0,612 J/token y 89,28 tokens/s en decodificación (tg128) a batch 1. La variante BFP8 requiere al menos dos chips para un contexto de 32K, mientras que BFP4 cabe en uno solo (25,3 GB con caché).

El repositorio ocupa 44,0 GB e incluye dos carpetas empaquetadas: bfp4-packed (17,926 GB) y bfp8-packed (30,168 GB). El modelo base google/gemma-4-26B-A4B no está documentado en la información proporcionada más allá de su identificador, por lo que muchos detalles arquitectónicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A4B y de la referencia a "routed experts" en la model card); detalles de capas y atención no disponibles |
| Parametros totales | 26B (según el identificador gemma-4-26B-A4B) |
| Parametros activos | 4B (según el identificador gemma-4-26B-A4B) |
| Longitud de contexto | 32K (mencionado en el cálculo de caché de 7,4 GB para un contexto de 32K) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas bfp4-packed y bfp8-packed); conversión a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B, un modelo de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos por token, con modalidad image-text-to-text según la etiqueta pipeline_tag. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

La contribución de Xylolabs es la cuantización en bloque flotante (block floating point) y el empaquetado de pesos para el formato Tensix. La cuantización BFP4 aplica bfloat4_b a atención, MLP y expertos enrutados, manteniendo el resto en bf16; la variante BFP8 aplica bfloat8_b a las mismas capas. La fidelidad se mide con KL divergencia sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,04541 para BFP4 y 0,00268 para BFP8. Los kernels se compilan en el primer arranque mediante tensix-kernels (rama v0.4.0) sobre TT-NN 0.83.0.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text), con soporte de flag --image en tensix-runner v0.4.0 o superior.
- Razonamiento y generación autoregresiva con decodificación trazada (plain traced decode, MTP desactivado en las mediciones).
- Coincidencia verificada con transformers: greedy-32 coincide 32/32 en todas las filas medidas, con PCC de capa >= 0,999977.
- Soporte de contexto largo: hasta 32K tokens con caché de 7,4 GB.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, matemáticas, código ni modo thinking.

## Casos de uso

- Inferencia local en NPU Tenstorrent Blackhole: ejecutar el modelo en una única tarjeta de 32 GB con bfp4-packed (25,3 GB con caché de 32K), evitando GPUs de gran formato; el coste energético medido es de 0,612 J/token a 62,4 W.
- Despliegue en TT-QuietBox 2 con paralelismo tensorial: con TP2 en bfp4-packed se alcanzan 103,71 tokens/s en tg128 y 3.098,96 en pp512, adecuado para servir múltiples peticiones concurrentes en un chasis de cuatro chips.
- Evaluación de cuantización BFP: comparar la degradación de calidad entre BFP4 (KL 0,04541) y BFP8 (KL 0,00268) sobre texto multilingüe (inglés y coreano) antes de fijar el formato de producción.
- Aplicaciones de visión-lenguaje: con la entrada de imagen habilitada, el modelo puede procesar consultas sobre imágenes y texto en entornos donde no hay GPU disponible pero sí hardware Tenstorrent.
- Prototipado con agentes de código: la model card incluye un prompt para que un agente de programación descargue y ejecute el modelo con tensix-runner, útil para pruebas automatizadas de integración.
- Conversión y reempaquetado: usar tensix-bfp-gptq para desempaquetar a BF16 y validar los pesos frente al modelo base antes de desplegar en un chip concreto.
- Investigación sobre eficiencia energética: el dato de 0,612 J/token en una Blackhole permite comparar el consumo frente a alternativas en GPU para modelos MoE de 26B.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de placa de 180 W, batch 1, decodificación trazada, MTP desactivado:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| bfp4-packed | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| bfp4-packed | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| bfp8-packed | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Fidelidad de la cuantización (KL divergencia sobre 8.184 posiciones en WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed | bfloat4_b en atención, MLP y expertos enrutados | 17,926 | 0,04541 |
| bfp8-packed | bfloat8_b en atención, MLP y expertos enrutados | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria NPU: bfp8-packed necesita 37,5 GB con caché de 32K, por lo que requiere al menos dos chips Blackhole de 32 GB; bfp4-packed ocupa 25,3 GB con caché y cabe en un solo chip.
- GPU: no aplica; el paquete está destinado a NPU Tenstorrent Wormhole y Blackhole, no a GPU NVIDIA/AMD.
- Consumer GPU: no compatible; no hay soporte documentado para tarjetas de consumo.
- Despliegue: tensix-runner (v0.4.0 o superior para entrada de imagen), tensix-kernels rama v0.4.0, TT-NN 0.83.0; oTensix con el nombre corto gemma4:26b. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 89,28 tokens/s en tg128 con un chip y 103,71 con dos chips (bfp4); 87,51 tokens/s con dos chips en bfp8. El primer arranque compila kernels y es más lento.
- Consumo: 62,4 W con un chip (bfp4), 112,5 W con dos chips (bfp4), 120,4 W con dos chips (bfp8), 199,6 W con cuatro chips (bfp4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (bfp4) | 26B totales, 4B activos | 32K | 89,28 tg128 en 1 Blackhole; KL 0,04541 | Apache 2.0 | Hugging Face, 20 descargas |
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (bfp8) | 26B totales, 4B activos | 32K | 87,51 tg128 en 2 Blackhole; KL 0,00268 | Apache 2.0 | Hugging Face, 20 descargas |
| google/gemma-4-26B-A4B | 26B totales, 4B activos | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en hardware Tenstorrent; no es portable a GPU ni a CPU sin desempaquetar a BF16 mediante tensix-bfp-gptq.
- La cuantización BFP4 introduce una degradación medible (KL 0,04541 frente a 0,00268 en BFP8); para tareas sensibles a la precisión conviene usar BFP8 o BF16.
- BFP8 no cabe en un solo chip Blackhole con contexto de 32K (37,5 GB frente a 32 GB), lo que obliga a dos chips.
- El primer arranque compila kernels y tiene mayor latencia; los tiempos publicados corresponden a ejecuciones posteriores.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe más allá de la evaluación KL en inglés y coreano.
- No hay soporte documentado de tool calling, function calling ni modo thinking en este paquete.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones se realizaron con una versión concreta de tensix-runner (2026-12-15 a 2026-12-18) y TT-NN 0.83.0; versiones distintas pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
