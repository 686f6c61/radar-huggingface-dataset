# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` es una cuantización del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., que adapta los pesos para su ejecución en hardware de inferencia dedicado mediante el stack `tt-metal`/`ttnn` y `tt-forge`.

La cuantización utiliza formato de bloque en coma flotante `bfloat4_b` (block-floating-point de 4 bits) para las capas de atención y MLP, manteniendo el resto de los pesos en BF16. El paquete `bfp4-packed/` ocupa 17,658 GB empaquetados y presenta una divergencia media de KL de 0,09391 frente a BF16, medida sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, tanto en modo plano como con plantilla de chat).

Es relevante porque demuestra que un modelo de 30.000 millones de parámetros puede desplegarse en aceleradores no-GPU con requisitos energéticos muy contenidos: en un chip Blackhole `p300c` a 65,2 W sostenidos se alcanzan 10,17 tokens/s, y con 4 chips a 183,7 W se llega a 14,09 tokens/s. La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-30b`) |
| Parametros totales | 30.000 millones (modelo base; no se detalla el desglose en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` en atención y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`), con utilidad de desempaquetado a BF16 |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. La arquitectura subyacente es la del modelo `ibm-granite/granite-4.2-30b` de IBM, un transformer de 30.000 millones de parámetros. Xylolabs aplica una cuantización de bloque en coma flotante de 4 bits (`bfloat4_b`) a las capas de atención y MLP, dejando el resto de tensores en BF16. El resultado se empaqueta en el directorio `bfp4-packed/` con un tamaño de 17,658 GB.

La metodología de cuantización se apoya en el repositorio `tensix-bfp-gptq` de Xylolabs, que incluye scripts como `pack_tensix.py` y `verify_grid.py`, y una utilidad de desempaquetado a BF16 (`python -m tensix_bfp.packed unpack`). La calidad de la cuantización se evalúa mediante la divergencia KL media frente a BF16 sobre 16.216 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en modo plano y con plantilla de chat, obteniendo 0,09391.

El despliegue se realiza con `tensix-runner` (versión `2b70968` o posterior) sobre chips Blackhole `p300c` y Wormhole, con soporte de paralelismo tensorial TP2 y TP4 (TP4 usa `FABRIC_1D_RING`), decodificación trazada en modo eager y MTP desactivado en las mediciones publicadas. La versión de `ttnn` empleada es 0.83.0.

## Capacidades

- Generación de texto en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Razonamiento y generación de código heredados del modelo base Granite 4.2 de 30B (no se detallan capacidades específicas en la información disponible).
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `oTensix`.
- Soporte de paralelismo tensorial TP2 y TP4 para escalar en varios chips.
- Compatibilidad con plantillas de chat (la evaluación KL incluye modo chat-templated).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Despliegue en servidores con NPU Tenstorrent Blackhole: el paquete `bfp4-packed/` está diseñado para ejecutarse con `tensix-runner` en chips `p300c`; con 4 chips se obtienen 14,09 tokens/s sostenidos a 183,7 W, adecuado para entornos donde no se dispone de GPU NVIDIA o donde prima la eficiencia energética.
- Inferencia de borde con presupuesto térmico estricto: en un solo chip Blackhole a 65,2 W sostenidos se alcanzan 10,17 tokens/s, lo que permite integrar un modelo de 30B en equipos con refrigeración limitada.
- Servicio multilingüe en 12 idiomas: el modelo cubre inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino, útil para asistentes de texto en organizaciones con usuarios en esos idiomas.
- Evaluación e investigación de cuantización de bloque en coma flotante: los scripts `pack_tensix.py` y `verify_grid.py` y la métrica KL publicada permiten reproducir y comparar técnicas de cuantización `bfloat4_b` frente a BF16.
- Prototipado de pipelines de generación de texto en entornos Tenstorrent: el servidor `oTensix` expone el modelo como `granite4.2:30b`, lo que facilita pruebas de integración antes de pasar a producción.
- Benchmarking de eficiencia energética en inferencia LLM: las métricas publicadas (potencia en vatios y energía en julios por token para 1, 2 y 4 chips) sirven como referencia para comparar configuraciones de despliegue.
- Generación de texto en modo chat con plantilla: la evaluación KL incluye posiciones con plantilla de chat, lo que respalda su uso en aplicaciones conversacionales básicas.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole `p300c` (batch 1, decodificación trazada en modo plano, MTP desactivado, `ttnn 0.83.0`; TP2/TP4 sobre `tensix-runner 2b70968` a 180 W TDP; 1 chip medido en `9f98058` a 125 W TDP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Calidad de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 |
| Conjuntos de evaluación | WikiText-2 test (inglés), Wikipedia en coreano |
| Modos | Plano y con plantilla de chat |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (chips `p300c`).
- Tamaño empaquetado: 17,658 GB en el directorio `bfp4-packed/`; el tamaño del repositorio completo es de 17,7 GB.
- Configuraciones medidas: 1 chip (65,2 W), 2 chips (103,4 W) y 4 chips (183,7 W) en Blackhole `p300c`.
- No está diseñado para GPU convencionales (NVIDIA, AMD) ni para CPU; el formato empaquetado requiere el stack Tenstorrent.
- Software necesario: `tensix-runner` versión `2b70968` o posterior, `ttnn 0.83.0`, `tt-metal`, `tt-forge`.
- Servidor de inferencia: `oTensix`, que expone el modelo como `granite4.2:30b` en Blackhole.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (10,17 a 14,09 tokens/s sostenidos según número de chips; pp512 entre 1.338 y 1.924,94 tokens/s).
- No se dispone de datos de VRAM ni de requisitos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30.000 M (base) | no disponible | `bfloat4_b` en atención y MLP, BF16 en el resto | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face (89 descargas) |
| ibm-granite/granite-4.2-30b | 30.000 M | no disponible | BF16 original | GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Granite 4.2 30B (GGUF, AWQ, GPTQ) | 30.000 M | no disponible | GGUF, AWQ, GPTQ (según repositorio) | GPU, CPU, Apple Silicon | Apache 2.0 | Hugging Face (no verificado en esta ficha) |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de rendimiento de alternativas en el mismo hardware Tenstorrent para comparar directamente.

## Limitaciones y advertencias

- La cuantización introduce una divergencia KL media de 0,09391 frente a BF16, lo que implica degradación de calidad respecto al modelo original; no se publican evaluaciones por tarea (MMLU, HumanEval, etc.) para cuantificar el impacto.
- La evaluación de calidad KL solo cubre inglés y coreano (16.216 posiciones); no hay datos para el resto de los 12 idiomas soportados.
- El formato empaquetado `bfp4-packed/` requiere el stack Tenstorrent (`tensix-runner`, `ttnn`, `tt-metal`); no es directamente utilizable en GPU, CPU ni en frameworks estándar sin desempaquetar a BF16.
- La longitud de contexto no está documentada en la información disponible.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 89 descargas y 0 likes, lo que indica un nivel de validación comunitaria muy bajo; conviene verificar el comportamiento en producción antes de adoptarlo.
- El rendimiento medido (10,17 a 14,09 tokens/s sostenidos) es bajo en términos absolutos comparado con GPU de gama alta; el interés principal es la eficiencia energética y el uso de hardware no-GPU.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento extendido; si la aplicación los requiere, habría que verificar el comportamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en el archivo `NOTICE`, que conviene revisar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento `BENCHMARKS.md` (referenciado en la model card, ruta relativa `./BENCHMARKS.md` dentro del repositorio de Hugging Face)
- Documento `NOTICE` (referenciado en la model card, ruta relativa `./NOTICE` dentro del repositorio de Hugging Face)
