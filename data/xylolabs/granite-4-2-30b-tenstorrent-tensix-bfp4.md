# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4` es una cuantizacion del modelo base `ibm-granite/granite-4.2-30b` de IBM, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea un formato de cuantizacion de bloque en coma flotante (`bfloat4_b`) aplicado a las capas de atencion y MLP, mientras que el resto de pesos permanece en BF16. El resultado es un paquete de 17,658 GB con una divergencia media de KL de 0,09391 respecto al BF16 original, medida sobre 16.216 posiciones de texto en ingles y coreano.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 30.000 millones de parametros sobre hardware no-GPU de Tenstorrent, con un consumo medido de 65,2 W por chip en configuracion de un solo chip y un rendimiento de generacion de 10,20 tok/s. El modelo conserva la licencia Apache 2.0 del modelo base y soporta doce idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-30b`; detalles de arquitectura interna no disponibles) |
| Parametros totales | 30.000 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` en atencion y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del modelo base `ibm-granite/granite-4.2-30b` de IBM. No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada (tipo de atencion, numero de capas, dimensiones de hidden state, si emplea MoE o no). La cuantizacion aplica `bfloat4_b` (block floating point de 4 bits) a las capas de atencion y MLP, manteniendo el resto de pesos en BF16.

No se han publicado datos de entrenamiento del modelo base en la informacion disponible. La cuantizacion se evalua mediante divergencia KL frente al modelo BF16 de referencia sobre 16.216 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como con plantilla de chat. El resultado es una KL media de 0,09391. El proceso de cuantizacion esta implementado en el repositorio `tensix-bfp-gptq` de Xylolabs, con scripts `pack_tensix.py` y `verify_grid.py`.

## Capacidades

- Generacion de texto en doce idiomas: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh.
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el runtime `ttnn` y `tt-metal`.
- Soporte de decodificacion trazada (traced decode) en Blackhole con `tensix-runner`.
- Compatibilidad con tensor parallelism (TP2 y TP4) en Blackhole `p300c`.
- Capacidad de desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack`.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio, modo de razonamiento extendido ni otras capacidades especiales del modelo base.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent Blackhole: el modelo puede desplegarse en TT-QuietBox 2 con 1, 2 o 4 chips `p300c`, alcanzando 10,20 tok/s en un chip y 14,16 tok/s en cuatro chips en tarea `tg128 d=0`, con un consumo de 65,2 W en configuracion monochip. Es adecuado para entornos donde se prioriza eficiencia energetica (6,410 J/tok en un chip) frente a maxima velocidad.
- Servicio de chat multilingue en produccion sobre NPU: al soportar doce idiomas y conservar una KL de 0,09391 frente a BF16, el modelo puede atender conversaciones en espanol, aleman, frances, japones o coreano con una degradacion de calidad acotada y medible.
- Despliegue en infraestructura de bajo consumo: con 65,2 W por chip y 10,17 tok/s sostenidos, es adecuado para servidores edge o entornos con restricciones termicas donde no se dispone de GPU convencionales.
- Evaluacion de precision de cuantizacion: el modelo sirve como referencia para comparar la fidelidad de `bfloat4_b` frente a BF16 en tareas de generacion de texto en ingles y coreano, usando la metrica de divergencia KL publicada.
- Integracion en pipelines de `oTensix`: el modelo se sirve como `granite4.2:30b` en Blackhole, permitiendo su uso dentro de aplicaciones que ya emplean el stack `tensix-runner` y `ttnn`.
- Investigacion en cuantizacion de bloque para LLM: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir y adaptar el esquema de cuantizacion a otros modelos del catalogo de IBM Granite.
- Prototipado de inferencia escalable con tensor parallelism: la configuracion TP2/TP4 en `FABRIC_1D_RING` permite evaluar el escalado de throughput (de 10,20 a 14,16 tok/s en `tg128 d=0`) y el coste energetico asociado (de 6,410 a 13,030 J/tok).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, decodificacion trazada plana, MTP desactivado, `ttnn 0.83.0`; TP2/TP4 sobre `tensix-runner 2b70968` a 180 W TDP, paridad eager-traced 32/32, TP4 con `FABRIC_1D_RING`; pre-pack en un chip identico en `9f98058` a 125 W TDP, 31+1/32):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Metrica de calidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 17,658 | 0,09391 |

La KL cubre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test, Wikipedia en coreano), en texto plano y con plantilla de chat.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato de GPU. El paquete empaquetado ocupa 17,658 GB en disco; el modelo se ejecuta sobre NPU Tensix, no sobre GPU.
- GPU recomendadas: no aplica; el modelo esta cuantizado especificamente para NPU Tenstorrent Tensix (Wormhole y Blackhole).
- Cabe en consumer GPU: no disponible; el formato `bfloat4_b` y el runtime `ttnn` estan orientados a NPU Tenstorrent.
- Opciones de despliegue:
  - `tensix-runner` (version `2b70968` o posterior) sobre Blackhole, con soporte de 1, 2 o 4 chips.
  - `oTensix` (repositorio de Xylolabs) que sirve el modelo como `granite4.2:30b` en Blackhole.
  - Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`).
- Latencia y throughput: en Blackhole `p300c` con un chip, 10,20 tok/s en `tg128 d=0` y 9,80 tok/s en `tg128 d=4096`; con dos chips, 13,38 y 12,73 tok/s; con cuatro chips, 14,16 y 13,44 tok/s. Prefill `pp512` de 1.338,00 tok/s (1 chip) a 1.924,94 tok/s (4 chips). Consumo de 65,2 W (1 chip) a 183,7 W (4 chips) y energia de 6,410 a 13,030 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4` | 30.000 millones (segun nombre, no verificado) | no disponible | `bfloat4_b` en atencion y MLP, resto BF16; safetensors | Apache 2.0 | Hugging Face, para NPU Tensix |
| `ibm-granite/granite-4.2-30b` (modelo base) | 30.000 millones (segun nombre) | no disponible | BF16 (formato original) | Apache 2.0 | Hugging Face |
| Otros modelos de 30.000 millones en formato BFP4 para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0,09391 frente al modelo BF16, lo que implica una degradacion de calidad medible en la distribucion de probabilidad de salida.
- El modelo esta disenado exclusivamente para NPU Tenstorrent Tensix (Wormhole y Blackhole); no es directamente ejecutable en GPU convencionales sin desempaquetado previo a BF16.
- El rendimiento de generacion es bajo en terminos absolutos (10,20 tok/s con un chip, 14,16 tok/s con cuatro chips), adecuado para entornos de eficiencia energetica pero no para aplicaciones de baja latencia.
- El escalado a cuatro chips reduce la eficiencia energetica (13,030 J/tok frente a 6,410 J/tok en un chip), por lo que el beneficio de throughput debe valorarse frente al coste energetico.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada, respaldada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros no ha sido verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Requiere `tensix-runner` version `2b70968` o posterior y `ttnn 0.83.0` para las mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo (enlace relativo a la model card)
