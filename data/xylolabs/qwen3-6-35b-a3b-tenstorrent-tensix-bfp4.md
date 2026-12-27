# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4` es una exportación cuantizada del modelo multimodal `Qwen/Qwen3.6-35B-A3B` de Qwen (Alibaba), preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Wormhole/Blackhole) mediante el runtime `tensix-runner`. El modelo base es un transformer disperso de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, y capacidades de imagen y texto (`image-text-to-text`).

La versión publicada aplica cuantización de coma flotante en bloques (`bfloat4_b`) a las proyecciones de atención, a las capas DeltaNet y a los expertos enrutados y compartidos, mientras que el resto de pesos permanece en `bf16`. El resultado ocupa 23,586 GB en el repositorio y se distribuye en mosaicos (tiles) nativos de Tensix dentro de la carpeta `bfp4-packed/`, lista para ejecutarse con `tensix-runner` v0.2.0 o superior.

Su relevancia actual radica en que demuestra la viabilidad de servir un modelo MoE multimodal de 35B en hardware no-GPU (NPU de Tenstorrent) con un impacto medido de calidad cuantificable: una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia coreana), con un throughput de decodificación de hasta 116,97 tok/s en 4 chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capas de atención, DeltaNet y expertos enrutados/compartidos; modelo base multimodal imagen-texto |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B; recuento sin verificar en el export) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Coma flotante en bloques `bfloat4_b` (4 bits con exponente compartido por bloque) en atención, DeltaNet y expertos enrutados y compartidos; resto de pesos en `bf16`; empaquetado en mosaicos Tensix |
| Idiomas soportados | no disponible (el cálculo de KL emplea texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en `bfp4-packed/`; descompresión a `bf16` para Transformers mediante `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La exportación parte de `Qwen/Qwen3.6-35B-A3B`, un modelo MoE multimodal con 35B parámetros totales y 3B activos. La model card identifica explícitamente capas de atención, capas DeltaNet (mecanismo de estado recurrente de la familia Qwen) y expertos tanto enrutados como compartidos. Sobre ese modelo base se ha aplicado un proceso de cuantización post-entrenamiento a coma flotante en bloques de 4 bits (`bfloat4_b`), orientado a la unidad de cálculo Tensix de Tenstorrent, con un empaquetado en mosaicos que permite al runtime `tt-metal`/`ttnn` consumir los pesos directamente sin transformaciones en tiempo de ejecución. Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están incluidos en la información proporcionada.

La innovación técnica diferencial no está en el entrenamiento, sino en el formato de despliegue: un export con precisión heterogénea (4 bits en las capas de mayor coste computacional, `bf16` en el resto) que combina un impacto de calidad medido y documentado (KL media de 0,05013) con kernels optimizados (`--kernels`, trazado con `--trace`) para los chips Blackhole p300c. El modelo admite paralelismo tensorial (TP) en configuraciones de 1, 2 y 4 chips, y la ejecución con entrada de imagen (`--image`) requiere `tensix-runner` v0.2.0 o posterior.

## Capacidades

- Generación de texto y razonamiento de propósito general sobre el modelo base Qwen3.6-35B-A3B.
- Comprensión multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y la ejecución con `--image` está soportada en Blackhole.
- Capacidad de código y matemáticas heredadas del modelo base (no se documentan cifras específicas en la información disponible).
- Ejecución en NPU Tenstorrent Tensix mediante `tensix-runner` v0.2.0 o superior, con kernels específicos y trazado de rendimiento (`--trace --kernels`).
- Descompresión a `bf16` para su uso en `transformers` con la herramienta `tensix_bfp.packed unpack`.
- Soporte de tool calling, function calling y uso agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la evaluación de cuantización cubre inglés y coreano, que es solo evidencia indirecta de cobertura idiomática.

## Casos de uso

- Inferencia de un MoE de 35B en hardware Tenstorrent: el export `bfp4-packed/` permite ejecutar el modelo en 1, 2 o 4 chips Blackhole p300c con 23,586 GB de pesos, evitando la necesidad de GPUs NVIDIA de alta gama.
- Servicio de chat multimodal en producción: con pipeline `image-text-to-text`, el modelo puede atender consultas que combinen una imagen con instrucciones textuales en entornos donde ya se dispone de NPUs Tenstorrent (por ejemplo, TT-QuietBox 2 con cuatro p300c).
- Prototipado y evaluación de cuantización: la carpeta `bfp4-packed/` va acompañada de `BENCHMARKS.md`, que permite reproducir la KL media de 0,05013 y comparar la pérdida de calidad frente al modelo base en `bf16`.
- Despliegue de bajo consumo energético: en 2 chips TP2 el modelo alcanza 108,28 tok/s steady con 103,1 W y 0,952 J/tok; en 1 chip, 90,53 tok/s steady con 54,8 W y 0,606 J/tok, cifras útiles para escenarios de inferencia con presupuesto de potencia restringido.
- Flujos con latencia de prefill tolerable: con pp512 de 1.958 a 2.906 tok/s según el número de chips, es apto para consultas con prompts largos pero no agresivos en prefill.
- Integración en pipelines experimentales de investigación: la descompresión a `bf16` permite cargar los pesos en `transformers` para depuración, comparación o reutilización de capas fuera del runtime de Tenstorrent.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Métricas de calidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL media (`bfp4-packed/`) | 0,05013 |
| Alcance de la medición de KL | 8.188 posiciones de texto plano en inglés y coreano (WikiText-2, Wikipedia coreana) |
| Coincidencia de tokens en 1c, 2c y 4c frente a ejecución eager | 32/32 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este export ni para el modelo base.

## Requisitos de hardware

- No está pensado para GPU: el runtime `tensix-runner` v0.2.0 o superior tiene como destino NPUs Tenstorrent Tensix (Wormhole/Blackhole). No se documenta una ruta de ejecución tensor-based tradicional más allá de descomprimir a `bf16` para `transformers`.
- Tamaño de pesos: 23,586 GB en `bfp4-packed/`; el total del repositorio es de 23,6 GB. El requisito real es memoria del NPU o del host que cargue los mosaicos Tensix, configuración que no se detalla en la información disponible.
- Configuraciones de chips documentadas: 1, 2 (TP2) y 4 (TP4) chips Blackhole p300c. Con 4 chips se obtiene el mayor rendimiento (116,97 tok/s steady), a costa de 183,9 W y 1,573 J/tok.
- GPU de consumo (RTX 4090, etc.): no disponible; el modelo no se distribuye en formatos GGUF ni cuantizaciones estándar para GPU.
- Opciones de despliegue: `tensix-runner` sobre `tt-metal`/`ttnn`, con soporte de kernels específicos y trazado; la ruta `llama.cpp`, Ollama, vLLM o TGI no está documentada.
- Latencia y throughput: ver la tabla de benchmarks; en 4 chips TP4, `tg128 d0` es de 104,99 tok/s y la decodificación estable de 116,97 tok/s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de versión `bf16` no cuantizada de Qwen3.6-35B-A3B ni de otros exports cuantizados para Tensix que permitan una comparación numérica fiable. La única referencia directa es el propio modelo base `Qwen/Qwen3.6-35B-A3B` sin cuantizar, cuyo rendimiento no se detalla aquí.

| Modelo | Parametros | Contexto | Licencia | Plataforma | Datos de rendimiento en esta ficha |
|---|---|---|---|---|---|
| `Qwen/Qwen3.6-35B-A3B` (base) | 35B totales / 3B activos | no disponible | no disponible | GPU/host con `transformers` | no disponible |
| `Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4` | 35B totales / 3B activos, `bfloat4_b` + `bf16` | no disponible | Apache 2.0 | Tenstorrent Blackhole p300c (1-4 chips) | pp512 1.958-2.906 tok/s; 90,53-116,97 tok/s steady; KL 0,05013 |

## Limitaciones y advertencias

- Dependencia de plataforma: el export está empaquetado en mosaicos Tensix y requiere `tensix-runner` v0.2.0 o superior y hardware Tenstorrent; no es un checkpoint utilizable directamente en GPUs de consumo ni en runtimes habituales sin descompresión previa a `bf16`.
- Calidad de cuantización: la KL media de 0,05013 se midió solo sobre 8.188 posiciones de texto plano en inglés y coreano; no hay evidencia publicada sobre el impacto en tareas de razonamiento, código, matemáticas o visión.
- Idiomas soportados no declarados: no consta una lista oficial de idiomas del export ni del modelo base en la información disponible.
- Sesgos y riesgo de alucinación: no se documentan evaluaciones de sesgo, seguridad o fiabilidad del modelo base en la información proporcionada; en una cuantización de 4 bits el riesgo de degradación en dominios sensibles existe a priori, pero sin datos concretos.
- Licencia: Apache 2.0, igual que el modelo base; se recomienda revisar los archivos `LICENSE` y `NOTICE` del repositorio, que documentan los cambios realizados respecto al modelo original.
- Atribución de marcas: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Rendimiento medido en condiciones específicas: batch 1, decodificación simple, `ttnn 0.83.0` y una instantánea concreta del código de `tensix-runner` y `tensix-kernels`; no se ofrecen garantías de rendimiento con otro software.
- El recuento de parámetros del repo aparece marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y descompresión `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` y `NOTICE` en el repositorio del modelo
- Otro enlace de export alternativo mencionado en la tarjeta: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
