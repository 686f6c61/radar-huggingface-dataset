# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantización de los pesos del modelo base Qwen/Qwen3.5-4B-Base preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El paquete redistribuye los tensores del modelo en dos formatos de bloque flotante propios de Tensix, `bfloat4_b` y `bfloat8_b`, cada uno en su propia carpeta (`bfp4-packed/` y `bfp8-packed/`), junto con los tensores restantes en BF16/FP32.

El modelo base Qwen3.5-4B-Base, desarrollado por el equipo Qwen de Alibaba, es un modelo fundacional multimodal de 4.000 millones de parámetros con arquitectura híbrida de Gated Delta Networks combinada con Mixture-of-Experts disperso, entrenado con fusión temprana de tokens multimodales y cobertura de 201 idiomas y dialectos. Es relevante ahora porque ofrece la primera vía práctica de ejecutar un modelo multimodal de Qwen3.5 en hardware Tenstorrent sin GPU, con métricas de rendimiento publicadas para 1, 2 y 4 chips y una divergencia frente a BF16 cuantificada (KL media de 0,03398 para `bfp4-packed` y 0,00072 para `bfp8-packed`).

El repositorio ocupa 9,3 GB y se usa a través de `tensix-runner` (v0.2.0 o superior) o descomprimiendo los tiles empaquetados a BF16 con `tensix_bfp.packed unpack`. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks + Mixture-of-Experts disperso (modelo base Qwen3.5-4B-Base) |
| Parámetros totales | 4B (según nombre del modelo base; recuento en el repo sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Bloque flotante Tensix: `bfloat4_b` y `bfloat8_b` (tensores restantes en BF16/FP32) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base (no disponible lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` |
| Tamaño del repo | 9,3 GB totales (5,476 GB `bfp4-packed`, 7,258 GB `bfp8-packed` según la card) |
| Pipeline | image-text-to-text |
| Librería | transformers (metadatos); ejecución vía tensix-runner |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (una familia de mecanismos de estado lineal) con capas de Mixture-of-Experts disperso. Según la model card upstream, esta combinación busca alta tasa de inferencia con baja latencia y coste. El entrenamiento incluye fusión temprana de tokens multimodales (visión y texto) y un escalado de aprendizaje por refuerzo sobre entornos multimillonarios en número de agentes, además de una expansión de cobertura lingüística hasta 201 idiomas y dialectos. La model card upstream no detalla el volumen total de tokens ni la composición del dataset.

La cuantización de Xylolabs es de tipo post-entrenamiento con block floating point: los tensores de atención, MLP y DeltaNet se almacenan como `bfloat4_b` (ruta `bfp4-packed/`), manteniendo los parámetros `a` y `b` de DeltaNet en `bfloat8_b`; en la ruta `bfp8-packed/` todos los tensores de atención, DeltaNet y MLP se almacenan en `bfloat8_b`. Los tensores restantes permanecen en BF16/FP32. La fidelidad frente a BF16 se mide con KL media sobre 8.188 posiciones de texto plano en inglés y coreano: 0,03398 para `bfp4-packed` y 0,00072 para `bfp8-packed`. En decodificación greedy la coincidencia con Transformers es de 32/32 en TP2/TP4 y 1 chip con `bfp4-packed`, y de 31+1/32 con `bfp8-packed` en 1 chip, con PCC mínima por capa ≥ 0,999962.

## Capacidades

- Generación de texto y comprensión multimodal de imagen y texto (fusión temprana de tokens en el base).
- Razonamiento, código y matemáticas según las capacidades declaradas del base Qwen3.5.
- Soporte multilingüe amplio (201 idiomas y dialectos en el base).
- Ejecución sobre aceleradores Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Paralelización tensorial TP2 y TP4 con `FABRIC_1D_RING` sobre Blackhole.
- Decodificación trazada (traced text decode) en `tensix-runner`; MTP desactivado en las mediciones publicadas.
- Modelo base preentrenado: orientado a fine-tuning, aprendizaje en contexto e investigación, no a interacción directa. Incluye tokens de control (`<|im_start|>`, `<|im_end|>`) para facilitar PEFT tipo LoRA con la plantilla de chat oficial.

## Casos de uso

- Inferencia local sobre Tenstorrent Blackhole (TT-QuietBox 2): el paquete permite servir el modelo en 1, 2 o 4 chips con rendimiento de decodificación medido (hasta 177,85 tok/s en estado estable con `bfp4-packed` en 4 chips), útil para despliegues sin GPU.
- Fine-tuning y ajuste LoRA: al ser un modelo base preentrenado con tokens de control incluidos, es adecuado para experimentos de PEFT sin reentrenar embeddings, y los tiles pueden descomprimirse a BF16 con `tensix_bfp.packed unpack`.
- Investigación en cuantización de bajo bit: la ruta `bfp4-packed` ofrece un punto de comparación reproducible entre `bfloat4_b` y `bfloat8_b` con KL media publicada sobre 8.188 posiciones.
- Prototipado de pipelines image-text-to-text: el pipeline declarado es multimodal, por lo que sirve para tareas de descripción de imágenes y razonamiento visual en entornos de desarrollo.
- Validación de paridad numérica en cadenas de compilación: las mediciones de coincidencia greedy (32/32 y 31+1/32) permiten usar el modelo como test de regresión frente a Transformers.
- Evaluación de eficiencia energética en servidores: las tablas publican vatios y julios por token (0,764 J/tok en 1 chip con `bfp4-packed`), útiles para dimensionar costes operativos en despliegues multichip.
- Procesamiento multilingüe: el modelo base cubre 201 idiomas y dialectos, lo que permite experimentos de adaptación lingüística en inglés, coreano y otras lenguas.

## Benchmarks y rendimiento

Métricas de inferencia publicadas en la model card sobre Tenstorrent Blackhole `p300c` (180 W TDP, reloj de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad y paridad:

| Métrica | `bfp4-packed/` | `bfp8-packed/` |
|---|---|---|
| Tamaño empaquetado (GB) | 5,476 | 7,258 |
| KL media frente a BF16 | 0,03398 | 0,00072 |
| Coincidencia greedy 1 chip | 32/32 | 31+1/32 |
| Coincidencia greedy TP2/TP4 | 32/32 | No disponible |
| PCC mínima por capa | ≥ 0,999962 | ≥ 0,999962 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos de esta cuantización en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, validado en Blackhole `p300c` (TT-QuietBox 2) con 1, 2 y 4 chips en topología `FABRIC_1D_RING`. Wormhole aparece en los tags y en la nota de marcas, pero no hay métricas publicadas para ese chip en la información disponible.
- Memoria: los pesos empaquetados requieren 5,476 GB (`bfp4-packed`) o 7,258 GB (`bfp8-packed`) en disco; la VRAM o memoria de dispositivo necesaria no está indicada explícitamente en la card.
- GPU consumer: no aplica; el formato Tensix no está pensado para tarjetas NVIDIA o AMD. Para ejecutar el modelo en GPU se debe recurrir al modelo base Qwen3.5-4B-Base en BF16 o a cuantizaciones GGUF/AWQ publicadas por terceros (no disponibles en esta ficha).
- Opciones de despliegue: `tensix-runner` ≥ v0.2.0, `tt-metal`, `ttnn` 0.83.0, `tt-forge` y el flujo de descompresión `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. El modelo base upstream es compatible con Hugging Face Transformers, vLLM y SGLang en su formato original.
- Latencia y throughput: medidos en la sección de benchmarks; el consumo energético oscila entre 72,5 W (1 chip, `bfp4-packed`) y 227,9 W (4 chips, `bfp8-packed`), con eficiencia de 0,764 a 1,488 J/tok.
- Comandos de descarga: `hf download Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir Qwen3.5-4B-Base-Tenstorrent-Tensix`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 | 4B (base) | No disponible | KL 0,03398 / 0,00072; 177,85 tok/s estable en 4 chips | Apache 2.0 | Hugging Face (25 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base (BF16 original) | 4B | No disponible | Referencia de fidelidad para esta cuantización | Apache 2.0 | Hugging Face; compatible con vLLM, SGLang y Transformers |
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix | 4B | No disponible | Mismo modelo en otro paquete Tensix (referenciado en la card) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, etc.) | 4B | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base preentrenado, no instruido ni alineado para conversación directa; la propia model card indica que su uso previsto es fine-tuning e investigación, no interacción final de usuario.
- La KL media de `bfp4-packed` (0,03398) es aproximadamente 47 veces mayor que la de `bfp8-packed` (0,00072); en tareas sensibles se debe validar la degradación con datos propios.
- En `bfp8-packed` con 1 chip la coincidencia greedy frente a Transformers fue de 31+1/32, es decir, una discrepancia puntual.
- Los benchmarks publicados corresponden solo a un diseño Blackhole `p300c` con `ttnn` 0.83.0 y MTP desactivado; el rendimiento en Wormhole, otros modelos de chip o versiones de software distintas no está disponible.
- La card no especifica la longitud de contexto, la lista completa de idiomas ni los parámetros activos de la MoE; estos datos deben consultarse en la model card upstream.
- Los metadatos declaran el pipeline `image-text-to-text`, pero la cuantización se evalúa en la card únicamente con texto (KL sobre posiciones de texto y métricas de decodificación de texto); no hay evidencia publicada de rendimiento multimodal de esta cuantización.
- Riesgo de alucinación inherente a un modelo base de 4B sin post-entrenamiento conversacional; en producción requiere ajuste, plantillas de chat y validación humana.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los términos y avisos del modelo base (fichero `LICENSE` y `NOTICE`).
- Proyecto comunitario independiente; no cuenta con el respaldo de Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa compañía.
- El repositorio tiene un uso muy bajo (25 descargas, 0 likes) y actualizaciones recientes; conviene revisar el historial antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README upstream del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Repositorio de ejecución: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del paquete: no disponible como enlace directo (referenciado como BENCHMARKS.md en el repositorio del modelo)
