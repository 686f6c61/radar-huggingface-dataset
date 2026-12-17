# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización específica para hardware Tenstorrent Tensix del modelo base Qwen/Qwen3.5-9B, publicada por Xylolabs. No se trata de un modelo nuevo, sino de una conversión de los pesos originales a formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como tiles nativos de Tensix, con el objetivo de ejecutar inferencia eficiente sobre aceleradores Blackhole y Wormhole mediante el stack `tt-metal`, `ttnn` y `tt-forge`.

El repositorio ofrece dos carpetas empaquetadas: `bfp4-packed/` (9,374 GB) y `bfp8-packed/` (12,833 GB), cada una con su propio nivel de fidelidad respecto al modelo en BF16 (KL media de 0,03473 y 0,00074 respectivamente sobre 16.312 posiciones en inglés y coreano). La relevancia actual radica en que permite desplegar un modelo de 9B parámetros con pipeline `image-text-to-text` en hardware Tenstorrent, un ecosistema alternativo a GPU que está ganando tracción en inferencia de bajo consumo energético.

El modelo conserva la licencia Apache 2.0 del modelo base y está pensado para usuarios con acceso a placas Tenstorrent (TT-QuietBox 2 con Blackhole p300c), no para despliegue estándar en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Attention, DeltaNet y MLP (según la model card); detalles completos de la arquitectura base no disponibles |
| Parametros totales | 9B (según el nombre del modelo base Qwen/Qwen3.5-9B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ, según el repositorio `tensix-bfp-gptq`) del modelo base Qwen/Qwen3.5-9B. Las capas de Attention, DeltaNet y MLP se convierten a formatos de bloque en coma flotante `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanecen en BF16/FP32. Los pesos se almacenan como tiles nativos de Tensix, lo que permite su carga directa en el stack `ttnn`/`tt-metal` sin conversión en tiempo de ejecución.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada. La innovación técnica destacable de esta publicación es el propio esquema de cuantización por bloques con empaquetado en tiles Tensix y la validación numérica frente a BF16: la KL media es de 0,03473 para BFP4 y 0,00074 para BFP8, medida sobre 16.312 posiciones en inglés y coreano (plantilla plana y de chat). En pruebas de decodificación greedy sobre Blackhole p300c, la coincidencia con Transformers es de 32/32 tokens en 1 chip, 2 chips (TP2) y 4 chips (TP4), con PCC ≥ 0,999993 en las capas 0, 16 y 31.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-9B (capacidades específicas del base no detalladas en la información disponible).
- Pipeline declarado `image-text-to-text`, lo que indica soporte de entrada multimodal imagen-texto heredado del modelo base.
- Soporte de plantilla de chat (la evaluación KL incluye posiciones con plantilla de chat).
- Capacidades multilingües: la evaluación cubre inglés y coreano; el conjunto completo de idiomas del modelo base no está disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c) con decodificación trazada y tensor parallelism (TP2, TP4).

## Casos de uso

- Inferencia de bajo consumo en placas Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole p300c) con 74,3 W medidos en 1 chip y 61,19 tok/s sostenidos en BFP4, adecuado para entornos donde la eficiencia energética (1,214 J/tok) es prioritaria frente al rendimiento bruto.
- Servicio de chat multimodal en hardware Tenstorrent: el pipeline `image-text-to-text` permite atender consultas con entrada de imagen y texto usando la plantilla de chat del modelo base, con la ventaja de ejecutarse sobre el stack `ttnn` sin GPU NVIDIA.
- Evaluación de cuantización BFP4 frente a BFP8: los dos formatos empaquetados permiten comparar fidelidad (KL 0,03473 vs 0,00074) y rendimiento (60,48 vs 41,37 tok/s en tg128 d=0) para elegir el compromiso adecuado en producción.
- Escalado horizontal con tensor parallelism: en configuraciones de 2 y 4 chips (TP2/TP4) el modelo alcanza 91,82 y 118,53 tok/s sostenidos respectivamente, útil para servir cargas concurrentes en clústeres Tenstorrent.
- Investigación en formatos de bloque en coma flotante: el repositorio `tensix-bfp-gptq` y las herramientas de desempaquetado a BF16 permiten estudiar el impacto de BFP4/BFP8 en la calidad del modelo sobre posiciones inglesas y coreanas.
- Integración en pipelines de inferencia con `tensix-runner`: la carga directa de tiles empaquetados y la coincidencia 32/32 con Transformers en decodificación greedy facilitan la validación y el despliegue reproducible en CI.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP/chip, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |

Fidelidad numérica frente a BF16 (KL media sobre 16.312 posiciones en inglés y coreano):

| Carpeta | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2). No está diseñado para GPU CUDA.
- VRAM/espacio de pesos: 9,374 GB empaquetados en BFP4 y 12,833 GB en BFP8; el repositorio completo ocupa 16,7 GB.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Potencia medida: 74,3 W (1 chip BFP4), 131,5 W (TP2) y 202,3 W (TP4).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16; stack `tt-metal`/`ttnn` 0.83.0 y `tt-forge`.
- Latencia y throughput: ver tabla de benchmarks (61,19 tok/s sostenidos en 1 chip BFP4; 118,53 tok/s en TP4).
- No cabe en GPU de consumo: el formato de pesos es específico de Tensix y requiere el stack `ttnn`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9B | no disponible | Tiles Tensix BFP4/BFP8, hardware Tenstorrent | Apache 2.0 | Hugging Face (95 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16/FP16, GPU/CPU estándar | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen3.5-9B | 9B | no disponible | GGUF, AWQ, GPTQ para CUDA/CPU | Apache 2.0 (heredada) | Hugging Face / comunidades |

La comparativa con modelos de la misma categoría (cuantizaciones de Qwen3.5-9B para GPU) no está disponible con datos numéricos en la información proporcionada. La diferencia clave de esta publicación es el backend Tenstorrent Tensix frente a los formatos habituales para CUDA.

## Limitaciones y advertencias

- Hardware restringido: los pesos están empaquetados como tiles Tensix y no son cargables directamente en GPU CUDA ni en `llama.cpp`; requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix-bfp-gptq`.
- Pérdida de fidelidad en BFP4: la KL media de 0,03473 frente a BF16 es sensiblemente mayor que la de BFP8 (0,00074); en tareas sensibles a precisión conviene validar con BFP8 o comparar contra el base.
- Evaluación de fidelidad limitada a inglés y coreano (16.312 posiciones); el comportamiento en otros idiomas no está verificado.
- No se dispone de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de datos de contexto, tool calling o modo thinking en la información proporcionada.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; se debe citar Qwen/Qwen3.5-9B y respetar el `NOTICE` con los cambios.
- El recuento de parámetros (9B) proviene del nombre del modelo base y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible; aplican los del modelo Qwen3.5-9B original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
