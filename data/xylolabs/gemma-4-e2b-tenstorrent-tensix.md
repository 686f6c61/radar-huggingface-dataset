# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix` es una exportación cuantizada de `google/gemma-4-E2B` preparada específicamente para los NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El autor, Xylolabs, publica dos variantes en formato de bloques empaquetados para tiles de Tensix: `bfp4-packed` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) y `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en `bf16`). El objetivo es ejecutar el modelo base sobre aceleradores Tenstorrent con `tt-metal`/`ttnn` y el runner del autor, en lugar de sobre GPU convencionales.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de inferencia sobre hardware no-GPU (Blackhole p300c) con métricas de rendimiento y consumo energético publicadas; por otro, sirve como referencia de cómo se empaquetan pesos en block floating point para NPU. El repositorio ocupa 10,6 GB e incluye los dos conjuntos de pesos empaquetados.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base `google/gemma-4-E2B` en la información proporcionada; esta ficha se centra en lo que sí está documentado: el formato de cuantización, el procedimiento de ejecución y los benchmarks medidos en Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-E2B`; el repo no documenta la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks evalúan decodificación con contexto de 4096 tokens, `tg128 d4096`) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` en tiles de Tensix, con capas residuales en `bf16` |
| Idiomas soportados | no disponible en la model card; los benchmarks de KL cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles de Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una conversión de pesos de `google/gemma-4-E2B` a formatos de block floating point compatibles con los NPU Tensix de Tenstorrent. El pipeline declarado en los tags es `any-to-any`, heredado del modelo base. La cuantización se aplica de forma selectiva por tipo de capa: en `bfp4-packed` las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto se mantiene en `bf16`; en `bfp8-packed` tanto atención como MLP usan `bfloat8_b` y el resto queda en `bf16`. Los pesos se almacenan en tiles propios de Tensix, lo que explica que el repositorio no sea directamente cargable por `transformers` sin pasar por el runner del autor.

La ejecución requiere `tensix-runner` v0.4.0 o superior y, para el modo trazado con kernels, el repositorio `tensix-kernels` en la rama `v0.4.0`. La primera ejecución compila los kernels y tarda más. El autor documenta que todas las filas de benchmark coinciden con `transformers` en 32 de 32 tokens greedy, lo que sirve como verificación de corrección numérica de la conversión. La métrica de fidelidad publicada es la divergencia KL media frente a `bf16` sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03708 para `bfp4-packed` y 0,00151 para `bfp8-packed`.

## Capacidades

- Generación de texto autoregresiva en el modelo base; la model card no detalla capacidades adicionales del modelo `gemma-4-E2B`.
- Pipeline declarado `any-to-any`, lo que sugiere soporte multimodal en el modelo base, aunque la model card de esta conversión no lo describe.
- Ejecución sobre NPU Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn` y `tensix-runner`.
- Modo de ejecución trazado (`--trace`) con kernels precompilados para reducir overhead de lanzamiento.
- Soporte de tensor paralelismo (TP2 y TP4) con topología `FABRIC_1D_RING` para escalar a 2 y 4 chips.
- Desempaquetado a `bf16` para inspección o ejecución fuera del NPU mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, agentes, modo thinking ni otras capacidades específicas en esta model card.

## Casos de uso

- Inferencia de bajo consumo en edge o servidor con NPU Tenstorrent: el modelo está empaquetado para ejecutarse en Blackhole p300c con 55,6-60,8 W en un solo chip (`bfp8-packed` y `bfp4-packed` respectivamente), lo que lo hace adecuado para despliegues donde la eficiencia energética por token es crítica (0,556 J/tok en `bfp8-packed` 1c).
- Servicio de generación de texto en un solo chip Blackhole: con `bfp8-packed` en modo 1c trazado se obtienen 5.122 tok/s de prefill (pp512) y 85,16 tok/s de decodificación (tg128 d0), suficiente para cargas interactivas de un solo usuario o baja concurrencia.
- Escalado horizontal con tensor paralelismo: en configuraciones TP2 (2 chips) se alcanzan 97,95 tok/s de decodificación con `bfp8-packed`, y en TP4 (4 chips) 101,80 tok/s, útil cuando se necesita mayor throughput manteniendo el mismo modelo.
- Evaluación de cuantización en block floating point: los dos directorios permiten comparar el compromiso entre tamaño (8,585 GB en `bfp4` frente a 9,364 GB en `bfp8`), velocidad (2-8 % más rápido en `bfp4` en un chip) y fidelidad (KL 0,0371 frente a 0,0015), lo que resulta útil para investigar técnicas de cuantización para NPU.
- Integración en pipelines de agentes de código: la model card incluye un prompt listo para que un agente de programación descargue y ejecute el modelo con `tensix-runner`, lo que facilita la automatización de pruebas de despliegue.
- Validación de correctitud numérica frente a `transformers`: el autor reporta coincidencia en 32/32 tokens greedy, por lo que el modelo sirve como caso de prueba para verificar que una implementación en Tensix reproduce fielmente el comportamiento del modelo base.
- Investigación en eficiencia energética de inferencia: las métricas de potencia (W) y energía por token (J/tok) publicadas por configuración permiten comparar el coste energético de distintas estrategias de paralelismo y cuantización.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden a Blackhole p300c, batch 1, decodificación plana, modo trazado, `ttnn 0.83.0`, con `tensix-runner` en versiones del 15 al 18 de diciembre de 2026 para TP2/TP4 con `FABRIC_1D_RING`. Todas las filas coinciden con `transformers` en 32/32 tokens greedy.

| Folder | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 trazado | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 trazado | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c trazado | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 trazado | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 trazado | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |

Fidelidad frente a `bf16` (KL media sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano):

| Folder | Tamaño (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 8,585 | 0,03708 |
| `bfp8-packed/` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole). Los benchmarks se han medido en Blackhole p300c.
- Configuraciones validadas: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4 (`FABRIC_1D_RING`).
- No se documenta ejecución en GPU convencional (A100, H100, RTX 4090) ni en CPU; el formato de pesos en tiles de Tensix no es directamente compatible con esos backends.
- Tamaño de pesos: 8,585 GB (`bfp4-packed`) y 9,364 GB (`bfp8-packed`); el repositorio completo ocupa 10,6 GB.
- Software necesario: `tensix-runner` v0.4.0 o superior, `tt-metal`/`ttnn` 0.83.0 para los benchmarks publicados, y `tensix-kernels` rama `v0.4.0` para el modo trazado con kernels.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el único runner documentado es `tensix-runner`.
- Latencia y throughput: ver la tabla de benchmarks; en 1 chip se obtienen entre 85 y 88 tok/s de decodificación y entre 3.572 y 5.122 tok/s de prefill según la variante.
- Consumo: 55,6-60,8 W en 1 chip, 99,6-105,1 W en TP2 y 174,1-186,0 W en TP4.
- La primera ejecución compila los kernels y tarda más que las posteriores.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La comparación más directa posible es entre las dos variantes publicadas por el propio autor:

| Variante | Tamaño (GB) | KL a BF16 | tg128 d0 1c (tok/s) | Energía 1c (J/tok) |
|---|---:|---:|---:|---:|
| `bfp4-packed` | 8,585 | 0,03708 | 86,74 | 0,566 |
| `bfp8-packed` | 9,364 | 0,00151 | 85,16 | 0,556 |

`bfp4-packed` ahorra 0,8 GB y decodifica entre un 2 y un 8 % más rápido en un chip, a costa de una KL 24 veces mayor. No se han encontrado en la información disponible comparativas con modelos de otros autores.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; al ser una conversión de `google/gemma-4-E2B`, hereda las limitaciones de este, que no se detallan aquí.
- La cuantización introduce degradación numérica medible: KL de 0,03708 en `bfp4-packed` frente a 0,00151 en `bfp8-packed`. Para aplicaciones sensibles a la fidelidad conviene usar `bfp8-packed`.
- El formato de pesos está empaquetado en tiles de Tensix y requiere `tensix-runner` v0.4.0 o superior; no es cargable directamente con `transformers`, vLLM, llama.cpp ni Ollama.
- La ejecución está restringida a hardware Tenstorrent; no hay soporte documentado para GPU o CPU.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE`; conviene revisar ese archivo y la licencia del modelo base `google/gemma-4-E2B` antes de un despliegue comercial.
- Los benchmarks publicados son de batch 1 y decodificación plana; no hay datos de concurrencia, batch mayor ni cargas de producción.
- El repositorio tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se dispone de información sobre la longitud de contexto real del modelo base; los benchmarks solo cubren hasta 4.096 tokens de contexto en decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` dentro del repositorio del modelo
