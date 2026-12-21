# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` es una exportación cuantizada del modelo base `google/gemma-4-E2B` realizada por Xylolabs, empaquetada en el formato de bloques (tiles) que consumen las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El repositorio no contiene un modelo entrenado desde cero, sino dos variantes de pesos cuantizados con block floating point (`bfloat4_b` y `bfloat8_b`) pensadas para ejecutarse con el runtime `tensix-runner` de Xylolabs sobre hardware Tenstorrent.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa a GPU: cuantización agresiva a 4 y 8 bits en bloques, empaquetado específico para la unidad de cómputo Tensix y métricas de degradación (KL frente a BF16) y de rendimiento (pp512, tg128, vatios, julios por token) medidas sobre chips Blackhole p300c. El pipeline declarado es `any-to-any`, lo que indica que el modelo base maneja más de una modalidad, aunque la model card no detalla cuáles.

El tamaño del repositorio es de 10,6 GB, repartido entre dos carpetas (`bfp4-packed/` y `bfp8-packed/`). La licencia declarada es Apache 2.0 y el recuento de parámetros no está verificado en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B`; exportación en tiles Tensix con cuantización block floating point) |
| Parametros totales | no disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP) + `bfloat8_b` (atención) en `bfp4-packed/`; `bfloat8_b` (atención y MLP) en `bfp8-packed/`; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO: la model card se centra exclusivamente en el proceso de cuantización y exportación. Lo que sí se documenta es el esquema de cuantización: block floating point con formatos `bfloat4_b` y `bfloat8_b`, aplicado de forma diferenciada por subcomponente. En `bfp4-packed/` la MLP se cuantiza a 4 bits en bloque mientras la atención permanece a 8 bits y el resto en `bf16`; en `bfp8-packed/` tanto atención como MLP van a 8 bits en bloque. Los pesos se empaquetan en tiles compatibles con Tensix y se desempaquetan a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

La innovación técnica destacable es la propia metodología de cuantización y empaquetado: el autor reporta la divergencia KL media frente a BF16 sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con 0,03708 para `bfp4-packed/` y 0,00151 para `bfp8-packed/`. Además, todas las filas de benchmark verifican coincidencia con `transformers` en 32 de 32 tokens greedy y un PCC mínimo por capa de 0,999972 o superior.

## Capacidades

- Generación de texto y decodificación autoregresiva (pipeline declarado `any-to-any`, sin detalle de modalidades en la información disponible).
- Ejecución en NPU Tensix mediante `tensix-runner` (versión `e4361257` o superior) y kernels optimizados (`--kernels`).
- Soporte de paralelismo tensorial TP2 y TP4 con topología `FABRIC_1D_RING` sobre chips Blackhole p300c.
- Desempaquetado a `bf16` para inspección o ejecución fuera del runtime Tensix.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (solo se documenta evaluación en inglés y coreano).

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: el modelo está pensado para ejecutarse en chips Blackhole p300c con 48,6-60,8 W en modo 1 chip, lo que lo hace adecuado para despliegues en borde o en entornos con restricciones energéticas donde se mida el coste por token (0,556-1,08 J/tok según configuración).
- Servicio de decodificación con throughput moderado y latencia estable: en modo 1c con kernels optimizados alcanza 86,74 tok/s en tg128 con contexto 0 y 88,40 tok/s con contexto 4096, útil para asistentes conversacionales de un solo usuario o cargas de baja concurrencia.
- Escalado horizontal mediante TP2/TP4: con TP2 se obtienen 98,48 tok/s en tg128 d0 y 96,24 tok/s en d4096, lo que permite servir cargas mayores repartiendo el modelo entre dos o cuatro chips sin cambiar el código de aplicación.
- Evaluación comparativa de cuantización: las métricas de KL frente a BF16 (0,03708 en 4 bits, 0,00151 en 8 bits) permiten elegir entre la variante más compacta y la más fiel según la tolerancia de calidad del caso de uso.
- Integración en pipelines de investigación sobre formatos block floating point: el repositorio sirve como referencia reproducible para validar esquemas `bfloat4_b`/`bfloat8_b` y su efecto en la perplejidad o divergencia respecto al modelo original.
- Prototipado de aplicaciones any-to-any sobre hardware no GPU: al declararse pipeline `any-to-any`, el modelo base puede emplearse como punto de partida para tareas multimodales, aunque la model card no detalla qué modalidades cubre.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación plana, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 trazado (`--kernels`, `61c7a31`) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 trazado (`--kernels`, `61c7a31`) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 trazado (`--kernels`, `61c7a31`) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 trazado (`--kernels`, `61c7a31`) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c trazado (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c trazado (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Calidad frente a BF16 (KL media sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamaño (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 8,585 | 0,03708 |
| `bfp8-packed/` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c documentado; Wormhole mencionado en las marcas registradas, sin cifras).
- Tamaño en disco: 8,585 GB (`bfp4-packed/`) y 9,364 GB (`bfp8-packed/`); el repositorio completo ocupa 10,6 GB.
- No cabe en GPU consumer: el formato de pesos está empaquetado en tiles Tensix y requiere `tensix-runner` para su ejecución nativa; el desempaquetado a `bf16` está soportado, pero no se documenta VRAM estimada.
- Configuraciones de despliegue: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4 sobre TT-QuietBox 2 con topología `FABRIC_1D_RING`.
- Runtime: `tensix-runner` `e4361257` o superior; `ttnn 0.83.0`; kernels optimizados con commit `fc5416c` (1c) y `61c7a31` (TP2/TP4); modo stock con commit `5fd3503`.
- Latencia y throughput: ver tabla de benchmarks; en 1c con kernels optimizados se obtienen 86,74-88,40 tok/s en generación y 3.572-5.122 tok/s en prefill; en modo stock el prefill sube a 7.747-8.024 tok/s pero la generación cae a 41,4-45,1 tok/s.
- Consumo: 48,6-60,8 W en 1c, 99,6-105,1 W en TP2 y 174,1-186,0 W en TP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` | no disponible | no disponible | Apache 2.0 | Hugging Face (58 descargas, 0 likes) | Exportación cuantizada para NPU Tensix |
| `google/gemma-4-E2B` | no disponible | no disponible | no disponible | Hugging Face | Modelo base original en BF16 |
| Otras exportaciones Tensix de Xylolabs | no disponible | no disponible | no disponible | no disponible | No se detallan en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización a 4 bits en la MLP introduce una divergencia KL media de 0,03708 frente a BF16, aproximadamente 24 veces mayor que la variante de 8 bits (0,00151); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- El modelo está empaquetado en tiles Tensix y depende de `tensix-runner` `e4361257` o superior; no es ejecutable directamente con `transformers`, `vLLM`, `llama.cpp` u `Ollama` sin desempaquetar a `bf16`.
- Las métricas de calidad se han evaluado únicamente sobre texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano); no hay evidencia publicada para otros idiomas ni para tareas de razonamiento, código o multimodalidad.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base deben consultarse en el archivo `NOTICE` del repositorio.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face
