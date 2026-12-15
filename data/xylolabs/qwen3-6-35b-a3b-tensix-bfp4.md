# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, adaptada específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole) mediante el runtime tensix-runner. La cuantización emplea formato de coma flotante por bloques `bfloat4_b` (4 bits) con empaquetado en tiles Tensix, aplicada a atención, DeltaNet y expertos enrutados y compartidos, manteniendo el resto de capas en `bf16`.

El modelo resuelve el problema de desplegar un modelo de 35B parámetros totales (con arquitectura MoE, por el sufijo A3B) en hardware de inferencia no-GPU con memoria limitada, reduciendo el repositorio a 23,6 GB y consiguiendo 80-98 tokens/s en decodificación sobre una o cuatro chips Blackhole p300c con un consumo de 55-167 W. Es relevante porque demuestra una ruta de cuantización de 4 bits funcional y verificada (KL media de 0,05013 sobre 8.188 posiciones) para NPUs Tenstorrent, un ecosistema emergente frente a CUDA.

La ficha se basa únicamente en la información pública del repositorio; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y DeltaNet; cuantización por bloques Tensix |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atención, DeltaNet y expertos; `bf16` en el resto |
| Idiomas soportados | no disponible (los benchmarks KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |
| Tamano del repositorio | 23,6 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole); requiere tensix-runner `e4361257` o posterior |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer multimodal con mezcla de expertos (MoE) que incorpora capas DeltaNet (atención lineal recurrente) junto a atención estándar. La exportación de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento en formato `bfloat4_b` con empaquetado de tiles Tensix sobre las capas de atención, DeltaNet y expertos enrutados y compartidos, dejando el resto en `bf16`. El proceso de cuantización está implementado en el repositorio tensix-bfp-gptq, que también permite desempaquetar a `bf16` para su uso en Transformers.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada. La innovación técnica destacable es el formato `bfloat4_b` empaquetado en tiles nativos de Tensix, que permite ejecutar un MoE de 35B en una o cuatro NPUs con pérdida de calidad medida (KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano).

## Capacidades

- Generación de texto y razonamiento en el modelo base (Qwen3.6-35B-A3B).
- Capacidad multimodal de entrada image-text-to-text declarada en el pipeline, aunque la torre de visión no se ejecuta todavía en dispositivo según la model card.
- Mezcla de expertos con aproximadamente 3B parámetros activos, lo que reduce el coste computacional por token.
- Capas DeltaNet para atención lineal, orientadas a eficiencia en secuencias largas.
- Ejecución en NPUs Tenstorrent mediante tensix-runner, con soporte de paralelismo tensor (TP4) en cuatro chips.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni otros idiomas más allá de los evaluados en KL.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores con NPUs Tenstorrent: el modelo se ejecuta en una chip Blackhole p300c con 54,8 W y 80,31 tok/s en decodificación, adecuado para despliegues donde el consumo energético es crítico (0,606 J/tok).
- Servicio de chat multiusuario con paralelismo tensor: en configuración TP4 sobre cuatro chips se alcanzan 97,86 tok/s con 2.947 tok/s de prefill (pp512), suficiente para cargas interactivas de texto.
- Evaluación de modelos MoE cuantizados a 4 bits: el repositorio sirve como referencia reproducible para investigar el impacto de `bfloat4_b` en calidad (KL 0,05013) y rendimiento frente a `bf16`.
- Prototipado de pipelines image-text-to-text: aunque la torre de visión no corre en dispositivo, el modelo puede usarse en Transformers tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- Investigación en atención lineal y DeltaNet: el modelo permite medir el comportamiento de capas DeltaNet cuantizadas en hardware Tensix con kernels trazados.
- Benchmarking de hardware Tenstorrent: los datos de pp512, tg128 y energía por token permiten comparar Blackhole p300c en configuraciones de 1 y 4 chips frente a GPUs.
- Despliegue en entornos sin CUDA: organizaciones con infraestructura Tenstorrent pueden servir un modelo de 35B sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, ttnn 0.83.0; prompts solo de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización: KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). La configuración de 1 chip coincide con la ejecución eager en 32 de 32 casos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole); no está diseñado para GPUs.
- Memoria: el repositorio ocupa 23,6 GB en `bfp4-packed/`; el requisito exacto de memoria por chip no está disponible.
- Configuraciones validadas: 1 chip Blackhole p300c (80,31 tok/s en tg128 d0) y 4 chips en TP4 (97,86 tok/s).
- Consumo: 54,8 W en 1 chip y 167,2 W en 4 chips, con 0,606 y 1,712 J/tok respectivamente.
- Runtime: tensix-runner `e4361257` o posterior; ttnn 0.83.0 para los benchmarks.
- Despliegue alternativo: desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` (tensix-bfp-gptq) para ejecución en Transformers; los requisitos de VRAM en ese modo no están disponibles.
- No cabe en GPUs de consumo en formato nativo Tensix; la versión desempaquetada a `bf16` requeriría hardware con memoria suficiente para 35B parámetros, no especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales, ~3B activos | no disponible | Apache 2.0 | Tenstorrent Tensix | 80-98 tok/s tg128 en Blackhole p300c |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GPU/CPU | no disponible en esta ficha |
| Otras cuantizaciones de Qwen3.6-35B-A3B (GGUF, AWQ, etc.) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GPU/CPU | no disponible en esta ficha |

La comparativa se limita al modelo base y a cuantizaciones alternativas del mismo; no se dispone de datos de rendimiento de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo; los benchmarks son solo con prompts de texto pese a la etiqueta image-text-to-text.
- La cuantización `bfloat4_b` introduce pérdida medible (KL media 0,05013); puede degradar tareas sensibles a precisión.
- El formato está empaquetado en tiles Tensix y requiere desempaquetado a `bf16` para usar en Transformers, lo que aumenta el tamaño y los requisitos de memoria.
- Requiere tensix-runner `e4361257` o posterior; versiones anteriores no son compatibles.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- Licencia Apache 2.0 permite uso comercial; los cambios respecto al modelo base se listan en `NOTICE`.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks se midieron con batch 1 y decodificación simple; el rendimiento en cargas concurrentes no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
