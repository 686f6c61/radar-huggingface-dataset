# Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix es una exportación cuantizada del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole). El modelo original de NVIDIA combina capas Mamba-2, atención y mezcla de expertos (MoE) con 74.000 millones de parámetros totales y 9.000 millones activos, y está orientado a agentes desplegados en local.

La aportación de esta versión es el formato de pesos `bfloat8_b` empaquetado en bloques (block floating point) y dispuesto en tiles, junto con el runtime `tensix-runner` (v0.5.2 o superior) y los kernels `tensix-kernels`. Según la model card, con cuatro chips Blackhole p300c mantiene un KL medio de 0,0055 y un top-1 del 96,60 % frente al modelo en BF16, con un rendimiento de 59,92 tokens/s en decodificación y 3,39 J/token.

Su relevancia radica en que ofrece una alternativa de inferencia de un MoE de 74B sobre hardware no NVIDIA con precisión reducida pero muy cercana al BF16, en un contexto de 2026 en el que la computación local para agentes de código y razonamiento multi-paso gana peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2, atención y mezcla de expertos (MoE) |
| Parámetros totales | 74.000 millones (74B) |
| Parámetros activos | 9.000 millones (9B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point `bfloat8_b` para matrices de peso; router, normas y proyecciones de estado Mamba en `bf16` |
| Idiomas soportados | No disponible (la model card menciona chats en inglés y Wikipedia en coreano en su evaluación) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `bfp8-packed` (tile-packed `bfloat8_b`); desampacable a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base es una mezcla de capas Mamba-2 (espacio de estado), capas de atención y capas MoE, lo que permite alternar memoria de estado eficiente con atención completa en los bloques donde se requiere recuperación de contexto. Con 74B de parámetros totales y 9B activos por token, el coste de cómputo se reduce notablemente frente a un transformer denso equivalente. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta versión concretamente es una exportación cuantizada mediante el pipeline `tensix-bfp-gptq` de Xylolabs: todas las matrices de peso se almacenan en `bfloat8_b` empaquetado en tiles, mientras que el router, las capas de normalización y las proyecciones de estado de Mamba permanecen en `bf16` para preservar la calidad en las partes sensibles. Los pesos están dispuestos para el runtime `tensix-runner` en chips Blackhole, con soporte de kernels específicos (`tt-metal`, `ttnn`, `tt-forge`).

## Capacidades

- Generación de texto con un modelo de tipo texto (pipeline `text-generation`).
- Razonamiento de agente y ejecución multi-paso: el modelo está descrito por el autor como pensado para agentes locales.
- Mezcla de expertos con 9B parámetros activos, lo que reduce el coste por token a cambio de un mayor footprint de memoria.
- Contexto y estado a través de capas Mamba-2, adecuado para interacciones largas dentro de los límites que marque el runtime.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible formalmente, aunque la evaluación incluyó coreano.
- Capacidades especiales: no disponible (no se mencionan visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Agentes de código locales: el modelo puede operar en entornos de desarrollo sin conexión con 9B parámetros activos, lo que permite iteraciones rápidas y menor huella de memoria que un denso de 74B.
- Asistente de chat en una máquina con Blackhole: con cuatro chips p300c y 59,92 tok/s en decodificación, es viable una experiencia interactiva con un usuario.
- Procesamiento de documentos largos: la combinación de Mamba-2 con atención ofrece un coste lineal en tramos de secuencia larga, útil para resúmenes y extracción sobre documentos extensos.
- Pipelines de razonamiento multi-paso en entornos air-gapped: el despliegue sobre hardware Tenstorrent permite ejecutar agentes en infraestructura sin GPU NVIDIA, con consumo medido de 224,3 W.
- Fine-tuning o investigación sobre cuantización block floating point: el repo incluye herramientas para desampacar a `bf16`, lo que facilita estudiar el efecto de `bfloat8_b` sobre la calidad.
- Evaluación de hardware Tenstorrent: benchmark reproducible de cuatro chips en QuietBox 2 para validar rendimiento y consumo frente a alternativas.

## Benchmarks y rendimiento

Datos publicados en la model card (cuatro chips Blackhole p300c, QuietBox 2, decodificación con traza, un usuario, mediana de tres ejecuciones, `tensix-runner` y `tensix-kernels` v0.5.2):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 4 | 245 | 59,92 | 224,3 | 3,39 |

Calidad de la cuantización frente a `bfloat8_b`:

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | Matrices `bfloat8_b`; router, normas y estado Mamba en `bf16` | 79,265 | 0,0055 | 96,60 |

KL y top-1 se calcularon sobre 24 ventanas de 512 tokens de WikiText-2, chats en inglés y Wikipedia en coreano. El informe completo está en `BENCHMARKS.md`. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/espacio de memoria: el repo `bfp8-packed` ocupa 79,265 GB; requiere cuatro chips Blackhole p300c para ejecutarse.
- GPU recomendadas: no compatible con GPU NVIDIA/AMD en esta exportación; el runtime es específico de Tenstorrent (tensix-runner sobre Blackhole/Wormhole según tags).
- Consumer GPU: no aplica; no hay soporte documentado para tarjetas de consumo.
- Opciones de despliegue: `tensix-runner` v0.5.2 o superior con `tensix-kernels`; desampacado a `bf16` mediante `python -m tensix_bfp.packed unpack` para usar con Transformers.
- Latencia y throughput: carga aproximada de 17 minutos (incluyendo compilación de kernels en la primera ejecución); 245 tok/s en pp512 y 59,92 tok/s en tg128 sobre cuatro chips.
- Consumo y energía: 224,3 W y 3,39 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware/Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B (BF16) | 74B totales / 9B activos | No disponible | OpenMDW 1.1 | BF16, GPU/Transformers | Referencia de calidad original |
| Esta versión Tenstorrent Tensix | 74B totales / 9B activos | No disponible | OpenMDW 1.1 | `bfp8-packed` en 4 chips Blackhole | KL 0,0055 y top-1 96,60 % frente a BF16 |
| Alternativas MoE de ~70-80B | No disponible | No disponible | No disponible | No disponible | No hay comparativas publicadas en la información disponible |

Los modelos comparables a este tamaño (por ejemplo, otros MoE de ~70B) no están documentados en la información proporcionada; solo se dispone del modelo base como referencia directa.

## Limitaciones y advertencias

- Es una cuantización de un modelo base: la precisión `bfloat8_b` introduce una degradación medible (KL 0,0055 y top-1 96,60 % frente a BF16 en la evaluación publicada), no una pérdida nula.
- Hardware restringido: solo se ejecuta de forma nativa en chips Tenstorrent Blackhole con `tensix-runner` v0.5.2 o superior; no hay soporte documentado para GPU NVIDIA o AMD en este repo.
- Carga lenta: aproximadamente 17 minutos de tiempo de carga, más la compilación de kernels en la primera ejecución.
- Idioma y sesgos: la model card no declara oficialmente el conjunto de idiomas soportados ni sesgos conocidos; la evaluación incluyó inglés y coreano únicamente.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos habituales de un modelo de texto sin benchmark de fiabilidad.
- Licencia: OpenMDW 1.1 (licencia "other" en metadatos); es necesario revisar el archivo `LICENSE` y `NOTICE` para los términos completos de uso comercial y las modificaciones de Xylolabs.
- Marcas comerciales: el proyecto es independiente y no está afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Capacidades de agentes y tool calling: el autor describe el modelo como orientado a agentes, pero la información disponible no detalla soporte de function calling, contexto máximo ni modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks (referenciado en la model card): `./BENCHMARKS.md`
- Licencia (referenciada en la model card): `LICENSE`
