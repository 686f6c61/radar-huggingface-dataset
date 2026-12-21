# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-SafeRL de Qwen, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el formato de tiles block-floating-point (BFP) que emplea tt-metal y ttnn. El modelo base es una variante de Qwen3-4B alineada en seguridad mediante aprendizaje por refuerzo con una recompensa hibrida (maximizacion de seguridad, maximizacion de utilidad y minimizacion de rechazos), evaluada con Qwen3Guard-Gen-4B y WorldPM-Helpsteer2.

La relevancia de esta publicacion radica en que ofrece pesos listos para hardware no-GPU, con dos formatos empaquetados (`bfloat4_b` y `bfloat8_b`) que reducen el tamano del repositorio a 3,6 GB y 5,4 GB respectivamente, frente a los 7,5 GB del repo completo. Incluye mediciones de divergencia KL respecto a BF16 y cifras de rendimiento (prefill, decode, consumo y J/token) sobre TT-QuietBox 2 con chips Blackhole p300c, lo que permite evaluar el compromiso entre precision y eficiencia energetica en despliegues de inferencia en borde o en centros de datos con aceleradores Tenstorrent.

El modelo conserva las capacidades de generacion de texto del Qwen3-4B original, con soporte para modo think y modo no-think, y esta etiquetado para ingles y coreano. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B base), pesos almacenados como tiles Tensix en block-floating-point |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B-SafeRL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (decoder) y `bfloat8_b` (decoder); resto de tensores en BF16; empaquetado en tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer decoder-only de 4.000 millones de parametros, derivado de Qwen3-4B y alineado mediante RL con una funcion de recompensa hibrida que combina tres objetivos: penalizacion de contenido inseguro detectado por Qwen3Guard-Gen-4B, recompensa de utilidad evaluada por WorldPM-HelpSteer2 y penalizacion moderada de rechazos innecesarios. Este esquema busca evitar el comportamiento de rechazo por defecto sin sacrificar garantias de seguridad.

La contribucion de Xylolabs es la cuantizacion a formatos block-floating-point nativos de Tenstorrent Tensix. Los tensores del decoder se convierten a `bfloat4_b` o `bfloat8_b` y se almacenan como tiles Tensix; el resto de tensores permanecen en BF16. Segun la model card, la divergencia KL media frente a BF16 es de 0,067216 para `bfp4-packed` y 0,001148 para `bfp8-packed`, medida sobre 16.240 posiciones en ingles y coreano (plantilla plana y de chat). En decodificacion greedy, `bfp8-packed` coincide con Transformers en 32/32 casos (1, 2 y 4 chips, PCC minimo por capa >= 0,999975) y `bfp4-packed` en 31+1/32.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento con modo think y modo no-think (heredado de Qwen3).
- Alineacion de seguridad reforzada frente a prompts adversarios o daninos, con menor tasa de rechazos que el Qwen3-4B original.
- Capacidades de codigo y matematicas (evaluadas en AIME25, LCB-v6 y GPQA en el modelo base).
- Soporte de plantilla de chat (mencionada en la evaluacion KL sobre plantilla plana y de chat).
- Inferencia sobre aceleradores Tenstorrent Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips y modo TP con `FABRIC_1D_RING`.
- No se menciona soporte de tool calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado en tiles Tensix y se carga directamente con `tensix-runner`, lo que permite ejecutar un LLM de 4B en TT-QuietBox 2 sin GPU, con consumo medido de 74,5 W en 1 chip para `bfp4-packed`.
- Inferencia energetica en borde: con 0,622 J/token en `bfp4-packed` a 1 chip y 114,62 tokens/s en tg128, es adecuado para entornos con restricciones de potencia donde la eficiencia energetica por token es critica.
- Asistentes conversacionales con filtro de seguridad: la alineacion SafeRL reduce respuestas daninas (tasa de seguridad 86,5 en Qwen3-235B y 98,1 en WildGuard en modo no-think) manteniendo utilidad, lo que lo hace apto para atencion al cliente o moderacion asistida.
- Evaluacion de cuantizacion block-floating-point: los dos formatos empaquetados y las metricas KL permiten comparar el impacto de `bfloat4_b` frente a `bfloat8_b` en un mismo modelo y hardware, util para investigacion en compresion de pesos.
- Prototipado en modo think para tareas de razonamiento: el modelo base reporta 65,6 en AIME25 y 48,4 en LCB-v6 en modo think, por lo que puede usarse en pipelines de resolucion de problemas matematicos y de codigo cuando se dispone de presupuesto de computo.
- Generacion multilingue ingles-coreano: los pesos estan evaluados en posiciones de ambos idiomas y la model card reporta KL especifica sobre ellos, lo que respalda su uso en aplicaciones que mezclan en y ko.
- Servicio de generacion de texto en produccion con `tensix-runner`: el runner permite carga directa de los tiles empaquetados y decodificacion trazada (traced decode), adecuado para servicios de baja latencia en hardware Tenstorrent.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | (cifra truncada en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, stock clocks, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Tamano de pesos: `bfp4-packed/` 3,612 GB empaquetados; `bfp8-packed/` 5,428 GB empaquetados; repositorio completo 7,5 GB.
- Configuraciones validadas: 1, 2 y 4 chips con `FABRIC_1D_RING` en TP2/TP4.
- VRAM en GPU: no disponible; los pesos deben desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) para su uso fuera de Tenstorrent.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa de tiles; `ttnn 0.83.0` en el entorno medido.
- Throughput medido: hasta 154,38 tokens/s en tg128 con 2 chips en `bfp4-packed`; 119,87 tokens/s en regimen estable (Steady) con 1 chip.
- Eficiencia: 0,622 J/token con 1 chip en `bfp4-packed`, la mejor cifra reportada; empeora al escalar a 2 y 4 chips (0,735 y 1,292 J/token).
- No cabe en GPU de consumo en su formato nativo; el modelo base de 4B en BF16 si cabria en GPUs consumer, pero esta publicacion no incluye pesos BF16 listos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---:|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix (este) | 4B | no disponible | Tiles Tensix BFP4/BFP8, Tenstorrent | Apache 2.0 | Cuantizado para Tensix; KL 0,067 (bfp4) y 0,0011 (bfp8) vs BF16 |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible | Safetensors BF16, GPU/CPU | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Qwen/Qwen3-4B | 4B | no disponible | Safetensors BF16 | Apache 2.0 | Sin alineacion SafeRL; tasa de seguridad menor (47,5 vs 86,5 en Qwen3-235B) |
| Qwen3Guard-Gen-4B | 4B | no disponible | Safetensors | no disponible | Modelo de clasificacion de seguridad usado como evaluador en el RL, no como generador |

## Limitaciones y advertencias

- Los pesos estan empaquetados en tiles Tensix; su uso fuera de Tenstorrent requiere desempaquetar a BF16, lo que elimina la ventaja de compresion.
- Solo se declaran idiomas en y ko; el rendimiento en castellano no esta evaluado ni garantizado.
- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,067216 frente a BF16 y una discrepancia de 1 de 32 casos en decodificacion greedy, lo que puede afectar tareas sensibles a la precision.
- La alineacion de seguridad se evalua con Qwen3Guard-Gen-4B y WildGuard; no hay garantia de robustez frente a ataques adversariales no cubiertos por esos evaluadores.
- La model card del modelo base trunca la fila de benchmarks en modo Think para Qwen3-4B-SafeRL, por lo que faltan datos de rendimiento en ese modo.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El numero de descargas (62) y likes (0) indica una adopcion muy baja; no hay evidencia comunitaria de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben respetarse segun el NOTICE y el README upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Paper referenciado (arXiv 2510.14276): https://arxiv.org/abs/2510.14276
