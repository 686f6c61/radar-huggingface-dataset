# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una cuantización del modelo Mistral-7B-v0.3 de Mistral AI realizada por Xylolabs para aceleradores Tenstorrent Tensix. El modelo empaqueta los pesos en tiles nativos de Tensix usando formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), de modo que puedan ejecutarse directamente sobre hardware Blackhole/Wormhole mediante el runtime `ttnn` y la herramienta `tensix-runner`.

La relevancia de esta ficha radica en que no es una cuantización genérica para GPU, sino un artefacto específico para la pila de software de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`). Se publican dos variantes: una en 4 bits (`bfp4-packed`, 4,466 GB empaquetados) con una KL media de 0,01882 frente a BF16, y otra en 8 bits (`bfp8-packed`, 7,956 GB) con una KL media de 0,00040. El modelo base tiene 7.000 millones de parámetros y una ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-v0.3) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | `bfloat4_b` (4 bits en bloque) y `bfloat8_b` (8 bits en bloque), con tensores restantes en BF16 |
| Idiomas soportados | No disponible (la evaluacion de KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, almacenados como tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento (PTQ) del modelo Mistral-7B-v0.3, un transformer decoder-only con atención de ventana deslizante y ventana de contexto de 32.768 tokens. Xylolabs aplica una cuantización de bloque en coma flotante (block floating point) sobre las capas de atención y MLP, dejando el resto de tensores en BF16. Los pesos resultantes se almacenan como tiles Tensix nativos, lo que permite su carga directa en el hardware sin conversión en tiempo de ejecución.

No se proporcionan detalles sobre el proceso de calibración, el número de tokens de entrenamiento del modelo base ni si se empleó RLHF o DPO en la construcción original de Mistral-7B-v0.3. La innovación técnica destacable es el empaquetado en tiles Tensix con formatos `bfloat4_b`/`bfloat8_b`, que reduce el tamaño de 11,9 GB (repo completo) a 4,466 GB en la variante de 4 bits y 7,956 GB en la de 8 bits, manteniendo una divergencia KL baja respecto a BF16 (0,01882 y 0,00040 respectivamente, sobre 8.184 posiciones de texto plano en inglés y coreano).

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (según la evaluación de KL publicada).
- Razonamiento y comprensión de lenguaje natural heredados del modelo base Mistral-7B-v0.3.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas específicamente en esta cuantización).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (solo se documenta evaluación en inglés y coreano).
- Modo de pensamiento (thinking mode): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole: el modelo está diseñado para ejecutarse en TT-QuietBox 2 con `tensix-runner`, aprovechando los tiles nativos para obtener 80-134 tok/s en decodificación según el número de chips.
- Despliegue en entornos con restricciones energéticas: la variante `bfp4-packed` en un solo chip consume 86,4 W y 0,969 J/token, adecuada para inferencia de bajo consumo.
- Servicio de generación de texto en produccion sobre hardware Tenstorrent: con 32.768 tokens de contexto, puede gestionar conversaciones multi-turno y documentos largos.
- Evaluación de cuantizaciones en la pila `ttnn`: sirve como referencia para medir el impacto de `bfloat4_b` frente a `bfloat8_b` en calidad (KL 0,01882 vs 0,00040) y rendimiento.
- Investigación en formatos de bloque en coma flotante: el artefacto permite estudiar la degradación de calidad de BFP4/BFP8 en un transformer de 7B.
- Integración en pipelines de CI/CD para validar kernels de `tt-metal`: los benchmarks publicados (pp512, tg128, potencia, energía) sirven como tests de regresión de rendimiento.
- Prototipado de aplicaciones de texto en inglés y coreano sobre hardware Tenstorrent, aprovechando la evaluación de KL en ambos idiomas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |

Calidad: KL media frente a BF16 de 0,01882 (`bfp4-packed`) y 0,00040 (`bfp8-packed`) sobre 8.184 posiciones de texto plano en inglés y coreano. Las capas 0, 16 y 31 alcanzan PCC >= 0,999990 y la decodificación greedy coincide con Transformers en 32/32 filas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 4,466 GB empaquetados para `bfp4-packed` y 7,956 GB para `bfp8-packed` (el repo completo ocupa 11,9 GB).
- Hardware objetivo: aceleradores Tenstorrent Blackhole `p300c` (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips documentadas.
- GPU consumer: no aplica; los pesos están en formato de tiles Tensix, no en formato estándar para GPU.
- Opciones de despliegue: `tensix-runner` (`ce67aea` o posterior) para carga directa; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para desempaquetar a BF16.
- Latencia y throughput: ver tabla de benchmarks (hasta 134,58 tok/s en decode sostenido con 4 chips en `bfp4-packed`).
- No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 | 7B | 32.768 | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| mistralai/Mistral-7B-v0.3 | 7B | 32.768 | safetensors BF16 | Apache 2.0 | GPU/CPU genéricos |
| Mistral-7B-v0.3 cuantizado a GPTQ/AWQ (genérico) | 7B | 32.768 | safetensors 4/8 bits | Apache 2.0 | GPU NVIDIA/AMD |

La diferencia clave frente a cuantizaciones genéricas es el formato de tiles Tensix y la pila de ejecución `ttnn`/`tensix-runner`, que no son portables a GPU. No se dispone de datos de benchmarks comparativos con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado al hardware Tenstorrent Tensix; no puede ejecutarse en GPU o CPU sin desempaquetar a BF16, lo que elimina la ventaja de compresión.
- La cuantización BFP4 introduce una divergencia KL de 0,01882 frente a BF16, mayor que la de BFP8 (0,00040); en tareas sensibles a la precisión puede ser insuficiente.
- La evaluación de calidad solo cubre inglés y coreano; el rendimiento en otros idiomas no está verificado.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento; no deben asumirse.
- Riesgo de alucinación heredado del modelo base Mistral-7B-v0.3, no mitigado por la cuantización.
- La licencia Apache 2.0 del modelo base se mantiene, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 96 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4/blob/main/BENCHMARKS.md
