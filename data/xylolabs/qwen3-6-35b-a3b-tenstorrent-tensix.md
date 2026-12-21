# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs, preparada específicamente para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, y la exportación mantiene la capacidad image-text-to-text del original. La cuantización emplea el formato de bloque `bfloat4_b` (block-floating-point de 4 bits) empaquetado en tiles Tensix, con una pérdida media de KL de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de 35B en hardware de inferencia no-GPU (Tenstorrent Blackhole p300c), con el repositorio ocupando 23,6 GB y un consumo energético medido de entre 54,8 W (1 chip) y 183,9 W (4 chips). No es un modelo utilizable directamente con Transformers sin desempaquetar: requiere el runtime `tensix-runner` en su versión `2b70968` o posterior, o bien el desempaquetado a `bf16` mediante `tensix_bfp.packed unpack`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas DeltaNet; exportación cuantizada en tiles Tensix |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point de 4 bits) en atención, DeltaNet, expertos enrutados y compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, e incluye capas DeltaNet en su arquitectura. La exportación de Xylolabs no entrena el modelo, sino que cuantiza a `bfloat4_b` las capas de atención, DeltaNet, expertos enrutados y expertos compartidos, manteniendo el resto de pesos en `bf16` y empaquetando todos los tensores en tiles compatibles con las NPU Tensix. La pérdida de calidad se mide con una KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La exportación cuantizada no incluye información sobre técnicas adicionales como decodificación especulativa o atención lineal más allá de las capas DeltaNet heredadas del modelo base.

## Capacidades

- Generación de texto y razonamiento multilingüe (capacidad heredada del modelo base Qwen3.6-35B-A3B).
- Procesamiento image-text-to-text: el pipeline declarado es `image-text-to-text` y se documentan ejecuciones con flag `--image` en Blackhole.
- Ejecución sobre NPU Tensix (Blackhole p300c) con `tensix-runner`, incluyendo modos `eager`, `traced` y `--kernels`.
- Soporte de paralelismo tensorial TP2 y TP4 entre 2 y 4 chips Tenstorrent.
- Capacidad de tool calling / function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia de bajo consumo energético en entornos edge: con 1 chip Blackhole p300c el modelo consume 54,8 W y alcanza 90,53 tok/s en régimen estable, lo que permite desplegar un MoE de 35B en un nodo con presupuesto térmico y eléctrico reducido.
- Servidores de inferencia con NPU Tenstorrent: el formato tile-packed `bfloat4_b` está pensado para ejecutarse directamente sobre Tensix mediante `tensix-runner`, evitando la conversión a GPU y aprovechando las unidades de matriz nativas del chip.
- Aplicaciones multimodales imagen-texto: el pipeline `image-text-to-text` y las ejecuciones `--image` documentadas permiten usar el modelo en tareas de descripción de imágenes, VQA y generación condicionada por imagen.
- Escalado horizontal con TP2/TP4: en configuraciones de 2 y 4 chips se obtienen 108,28 y 116,97 tok/s en régimen estable, adecuado para servir cargas de batch 1 con baja latencia en clústeres de NPU Tenstorrent.
- Investigación en cuantización de bloque: la métrica de KL y las tablas de benchmarks publicadas hacen de este repositorio una referencia para estudiar el impacto de `bfloat4_b` en modelos MoE de gran tamaño.
- Integración en pipelines de CI con Transformers: desempaquetando a `bf16` con `tensix_bfp.packed unpack`, el modelo puede cargarse en Transformers para validación, evaluación o generación de datos sintéticos fuera del hardware Tensix.
- Prototipado de agentes multimodales en hardware no-GPU: la combinación de MoE con 3B activos y soporte image-text permite experimentar con agentes que procesan imágenes y texto sin depender de CUDA.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, `ttnn 0.83.0`, `--kernels` trazado):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energía (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Métricas de calidad de la cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL media |
| --- | --- | ---: | ---: |
| `bfp4-packed/` | Atención, DeltaNet, expertos enrutados y compartidos en `bfloat4_b`; resto `bf16` | 23,586 | 0,05013 |

La KL media se calcula sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, validado en Blackhole p300c (TT-QuietBox 2, 180 W TDP).
- VRAM: no aplica (no es GPU); el repositorio ocupa 23,6 GB en disco para la carpeta `bfp4-packed/`.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- GPU consumer: no aplica; el formato tile-packed requiere `tensix-runner` o desempaquetado a `bf16` para Transformers.
- Despliegue: `tensix-runner` (versión `2b70968` o posterior), con `tensix-kernels` `2dae43e` para TP4 con `FABRIC_1D_RING`. Las ejecuciones con imagen requieren `tensix-runner` `75a66da` o posterior.
- Latencia y throughput: 90,53 tok/s en régimen estable con 1 chip; 108,28 tok/s con 2 chips; 116,97 tok/s con 4 chips. Prefill pp512 entre 1.958 y 2.906 tok/s según número de chips.
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips), 183,9 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- |
| Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, requiere `tensix-runner` |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, Transformers |
| Qwen3-30B-A3B (familia previa) | 30B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, Transformers |
| Qwen3-235B-A22B (familia previa) | 235B totales / 22B activos | no disponible | apache-2.0 | Hugging Face, Transformers |

La comparativa se limita a la familia Qwen3 por ser el linaje directo del modelo base; no se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una pérdida de calidad medible (KL media de 0,05013), que puede afectar a tareas sensibles a la precisión numérica.
- El formato tile-packed no es directamente compatible con Transformers ni con runtimes GPU estándar; requiere `tensix-runner` o desempaquetado previo a `bf16`.
- La evaluación de calidad de la cuantización solo cubre texto en inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta exportación concreta.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje de gran escala; la cuantización puede amplificarlos.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La longitud de contexto del modelo base no está documentada en la información disponible, lo que impide garantizar el comportamiento en ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso de cambios: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/NOTICE
