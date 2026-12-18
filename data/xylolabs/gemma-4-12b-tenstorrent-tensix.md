# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix` es una cuantización empaquetada de `google/gemma-4-12B` preparada específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix (chips Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`. El autor, Xylolabs, publica dos variantes en block floating point: `bfp4-packed` (atención y MLP en `bfloat4_b`, resto en BF16) y `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en BF16), con el objetivo de reducir el peso en memoria y encajar el modelo de 12 000 millones de parámetros en uno, dos o cuatro chips Tensix.

El interés de esta ficha radica en que no es un checkpoint genérico para GPU: es un artefacto de despliegue orientado a hardware alternativo a NVIDIA/AMD, con métricas de fidelidad (KL frente al modelo original) y de rendimiento (pp512, tg128, vatios por token) medidas sobre Blackhole p300c. Para desarrolladores que evalúan inferencia local fuera del ecosistema CUDA, este repositorio muestra el estado real de la cuantización block floating point en Tensix y sus compromisos entre precisión, throughput y consumo.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es `any-to-any`, lo que indica que el modelo subyacente maneja entradas multimodales (texto e imagen).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`; el repo solo documenta la cuantización BFP) |
| Parámetros totales | 12B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP); resto de capas en BF16 |
| Idiomas soportados | no disponible (la evaluación KL cubre texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en block floating point (`bfp4-packed/`, `bfp8-packed/`) |
| Tamaño del repositorio | 21,9 GB |
| Tamaño empaquetado | 10,297 GB (`bfp4-packed`) / 15,746 GB (`bfp8-packed`) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |
| Software requerido | `tensix-runner` >= ce67aea, `ttnn 0.83.0`, `tt-metal`, `tt-forge` |
| Descargas / likes | 88 / 1 |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza `google/gemma-4-12B` mediante una técnica de block floating point con GPTQ (según el nombre del proyecto `tensix-bfp-gptq`). Las capas de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, formatos nativos de los núcleos Tensix que comparten exponente por bloque y mantienen la mantisa en un ancho reducido; el resto de parámetros permanece en BF16. Los pesos se empaquetan en ficheros safetensors y se desempaquetan a BF16 con la herramienta `tensix_bfp.packed unpack` cuando se necesita inspección o conversión.

La fidelidad de la cuantización se mide con divergencia KL sobre 8 184 posiciones de texto plano en inglés y coreano: 0,07334 para `bfp4-packed` y 0,00201 para `bfp8-packed`. En la validación de capas concretas (0, 24 y 47) se alcanza un PCC >= 0,999984 y la decodificación greedy coincide con Transformers en 32 de 32 tokens en todas las configuraciones medidas. El soporte multimodal (imagen + texto mediante `--image`) está disponible en Blackhole a partir de `tensix-runner` 75a66da.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy verificada frente a Transformers (32/32 tokens coincidentes).
- Procesamiento multimodal imagen + texto (`--image`) en Blackhole con versiones recientes de `tensix-runner`.
- Ejecución trazada (traced text decode) sobre Tensix con `ttnn 0.83.0`.
- Soporte multi-chip: escalado a 2 y 4 chips Blackhole p300c.
- Evaluación multilingüe limitada a inglés y coreano en la métrica KL publicada.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: despliegue de un modelo de 12B en uno o varios chips Blackhole p300c sin depender de GPU NVIDIA, usando `tensix-runner run` con el directorio `bfp4-packed` o `bfp8-packed`.
- Servicio de bajo consumo energético: la variante `bfp4-packed` en un chip consume 81,9 W con 1,687 J/token en régimen estable, adecuada para entornos con presupuesto térmico o eléctrico ajustado.
- Evaluación de cuantización block floating point: uso del par `bfp4`/`bfp8` como banco de pruebas para medir el impacto de la precisión en KL (0,073 frente a 0,002) antes de adoptar BFP en producción.
- Prototipado multimodal en hardware Tensix: ejecución de consultas imagen + texto con `--image` para validar pipelines any-to-any sobre Blackhole.
- Investigación en escalado multi-chip: comparación de throughput entre 1, 2 y 4 chips (pp512 de 2 475,90 a 4 836,00; tg128 estable de 48,56 a 79,56) para estudiar particionado de modelos en mallas Tensix.
- Integración en pipelines de CI para validación de kernels: el runner y los pesos empaquetados permiten comprobar regresiones de kernels (`--kernels` en commits concretos) con métricas de PCC y coincidencia greedy reproducibles.
- Conversión y auditoría de pesos: desempaquetado a BF16 con `tensix_bfp.packed unpack` para inspeccionar tensores o reempaquetar con distintos formatos BFP.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2 475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3 402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4 836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1 764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |

Fidelidad de cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria Tensix. El peso empaquetado ocupa 10,297 GB (`bfp4-packed`) o 15,746 GB (`bfp8-packed`).
- GPU recomendadas: no aplica; el artefacto está pensado para Tenstorrent Blackhole p300c (TT-QuietBox 2) y, según las etiquetas, también Wormhole. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; no se ha validado en ese hardware.
- Despliegue: `tensix-runner` (>= ce67aea) sobre `tt-metal`/`ttnn 0.83.0`; el soporte multimodal requiere `tensix-runner` 75a66da o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,30 tok/s en tg128 con un chip `bfp4` (48,56 en régimen estable) y 31,26 tok/s con un chip `bfp8`; con 4 chips `bfp4` se alcanzan 79,56 tok/s estables. Prefill pp512 de 2 475,90 (1 chip `bfp4`) a 4 836,00 (4 chips `bfp4`).
- Consumo: 81,9 W (1 chip `bfp4`), 145,0 W (2 chips), 235,2 W (4 chips); 1,687 J/token en el caso más eficiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix` | 12B (cuantizado BFP4/BFP8) | no disponible | Tenstorrent Tensix (Blackhole, Wormhole) | Apache 2.0 | Hugging Face, 88 descargas |
| `google/gemma-4-12B` | 12B | no disponible | GPU/TPU genéricos | Apache 2.0 (según el repo) | Hugging Face |
| Otras cuantizaciones de Gemma 4 12B (GGUF, AWQ, GPTQ) | 12B | no disponible | GPU NVIDIA/AMD, CPU | dependiente del autor | no disponible en la información proporcionada |

La diferencia principal frente al modelo base y frente a cuantizaciones convencionales es el formato block floating point nativo de Tensix y la validación específica en chips Blackhole; no se dispone de comparativas de rendimiento con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado al stack de Tenstorrent (`ttnn 0.83.0`, `tensix-runner` >= ce67aea); no es portable a GPU sin desempaquetar y reconvertir.
- La variante `bfp4-packed` introduce una divergencia KL de 0,07334, notablemente superior a la de `bfp8-packed` (0,00201); para tareas sensibles a la precisión conviene evaluar `bfp8` o el modelo base.
- La métrica KL solo cubre 8 184 posiciones de texto en inglés y coreano; no hay evaluación publicada en otros idiomas ni en dominios especializados.
- El soporte multimodal requiere una versión concreta de `tensix-runner` (75a66da+) y solo se ha verificado en Blackhole.
- El escalado a 4 chips reduce el throughput por token en tg128 d4096 (58,81 frente a 65,35 con 2 chips) y empeora la eficiencia energética (2,957 J/token frente a 1,687 con 1 chip).
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos específicos, riesgos de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 declarada.
- El repositorio tiene muy poca tracción (88 descargas, 1 like) y no se ha validado de forma independiente en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` dentro del repositorio de Hugging Face
