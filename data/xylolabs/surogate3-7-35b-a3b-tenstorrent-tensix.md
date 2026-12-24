# Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix

## Resumen

Surogate3.7-35B-A3B-Tenstorrent-Tensix es una version cuantizada del modelo MoE surogate/Surogate3.7-35B-A3B, redistribuida por Xylolabs como pesos empaquetados en tiles Tensix para aceleradores Tenstorrent (Wormhole y Blackhole). El paquete ocupa 21,655 GB empaquetados y emplea block floating point: `bfloat4_b` en MLP y expertos enrutados, `bfloat8_b` en atencion y `bf16` en normalizaciones y embeddings. Es relevante porque permite ejecutar un modelo de 35B parametros totales y 3B activos sobre NPUs Tensix sin GPU convencional, con una perdida de calidad moderada frente a BF16 (KL media de 0,04871 y Top-1 del 90,69 %).

El modelo base pertenece a la familia Surogate 3.7 y sigue una arquitectura de mezcla de expertos, con 35B de parametros totales y aproximadamente 3B activos por token (la nomenclatura A3B asi lo indica; la model card no detalla los parametros activos exactos). La ficha tecnica no documenta la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del base.

La licencia Apache 2.0, identica a la del modelo base, permite uso comercial. La distribucion esta orientada casi exclusivamente a despliegue en hardware Tenstorrent mediante `tensix-runner`, por lo que para GPUs convencionales conviene acudir a los pesos originales del modelo base o desempaquetar a BF16 con `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso: no disponible (el base es MoE segun la nomenclatura A3B) |
| Parametros totales | 35B (segun el nombre del modelo y del base) |
| Parametros activos | 3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP y expertos enrutados), `bfloat8_b` (atencion), `bf16` (normalizaciones y embeddings); empaquetado en tiles Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/`; conversion a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base `surogate/Surogate3.7-35B-A3B` es un modelo de mezcla de expertos con 35B de parametros totales y unos 3B activos por token, segun la nomenclatura y los tags de la ficha. La cuantizacion de Xylolabs aplica block floating point en formato microscaling sobre los tensores del modelo: los bloques del MLP y de los expertos enrutados se almacenan en `bfloat4_b`, la atencion en `bfloat8_b` y las capas sensibles (normalizaciones y embeddings) permanecen en `bf16`. Los pesos resultantes se empaquetan como tiles Tensix especificos para los kernels de `tt-metal`/`ttnn` en Wormhole y Blackhole.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens entrenados, la composicion de datos ni si hubo fases de RLHF, DPO o RL de otro tipo. La model card de esta version unicamente documenta el proceso de cuantizacion, las metricas de fidelidad frente a BF16 (KL media de 0,04871 y Top-1 del 90,69 %) y la verificacion de que la salida de la decodificacion trazada coincide con la salida eager en silicio Blackhole (32/32 casos; la referencia en float32 de 35B en CPU supera el limite de 200 GB del host).

## Capacidades

- Generacion de texto autoregresiva, con decodificacion trazada (traced decode) en `tensix-runner`.
- Razonamiento y generacion de codigo: no confirmado en la documentacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- Soporte de modo thinking: no disponible.
- Vision o audio: no disponibles (el pipeline declarado es `text-generation`).
- Ejecucion sobre NPUs Tenstorrent Wormhole y Blackhole con kernels `tt-metal`/`ttnn`.

## Casos de uso

- Inferencia sobre NPUs Tenstorrent en entornos sin GPU convencional: el paquete `bfp4-packed/` se carga directamente con `tensix-runner` sobre Wormhole o Blackhole, permitiendo servir un MoE de 35B en una sola tarjeta con 79,82 tok/s sostenidos y 60,6 W de consumo (Blackhole p300c, batch 1).
- Servicio de chat con restricciones de consumo energetico: con 0,759 J/token en configuracion de un chip, el modelo es adecuado para despliegues donde el presupuesto de energia es el factor limitante, como edge computing en centros de datos academicos o laboratorios.
- Investigacion en cuantizacion de bajo rango: el paquete sirve como estudio de caso reproducible de block floating point `bfloat4_b` en un MoE, con metricas de KL y Top-1 frente a BF16 y script de desempaquetado a BF16 mediante `tensix_bfp.packed unpack`.
- Punto de partida para adaptaciones a hardware Tensix: el codigo fuente de `tensix-runner` y `tensix-kernels` permite modificar los kernels y volver a empaquetar pesos; util para desarrolladores que integran modulos de NPU en sistemas propios.
- Evaluacion comparativa de escalado multi-chip: los datos de 1, 2 y 4 chips (95,21 tok/s de decode con 4 chips frente a 67,18 con uno) permiten dimensionar configuraciones como TT-QuietBox 2 antes de comprar o desplegar hardware.
- Prototipado offline de aplicaciones de texto: para tareas batch sin requisitos de contexto largo conocidos, el modelo puede ejecutarse localmente con `tensix-runner` en una estacion con NPU, siempre que la aplicacion no dependa de tool calling ni de idiomas no documentados.
- Verificacion de fidelidad de cuantizacion: el flujo de desempaquetado a BF16 y comparacion frente a las salidas del base `surogate/Surogate3.7-35B-A3B` permite validar en produccion la perdida introducida por la cuantizacion antes de adoptar el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente publica metricas de fidelidad de cuantizacion y throughput en hardware Tenstorrent.

| Metrica | Valor |
|---|---|
| Carpeta | `bfp4-packed/` |
| Formatos | MLP y expertos enrutados `bfloat4_b`; atencion `bfloat8_b`; normalizaciones y embeddings `bf16` |
| Tamano empaquetado | 21,655 GB |
| KL media frente a BF16 | 0,04871 |
| Top-1 | 90,69 % |

Throughput en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.931,56 | 67,18 | 66,80 | 79,82 | 60,6 | 0,759 |
| 2 | 2.460,84 | 86,60 | 85,11 | 95,89 | 102,9 | 1,073 |
| 4 | 2.847,54 | 95,21 | 93,24 | 107,43 | 187,1 | 1,742 |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no esta pensado para GPU CUDA.
- VRAM: no aplica en el sentido convencional; el despliegue requiere memoria del chip Tensix. En Blackhole p300c se han medido ejecuciones con 1, 2 y 4 chips; el paquete empaquetado ocupa 21,655 GB, por lo que la configuracion minima documentada es de un chip.
- Memoria de host: el pipeline de desempaquetado a BF16 y las verificaciones frente al modelo base necesitan espacio suficiente en RAM; la referencia en float32 y 35B supera los 200 GB, por lo que la validacion se hizo solo frente a BF16 y salidas eager en silicio.
- GPU consumer: no soportadas; el formato `bfp4-packed/` depende de `tt-metal`/`ttnn`. Para RTX 4090 u otras GPUs habria que usar el modelo base `surogate/Surogate3.7-35B-A3B` en formato GGUF o safetensors compatible (no disponible en esta ficha).
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; `hf download` de Hugging Face para descargar los pesos; `tensix-bfp-gptq` para desempaquetar a BF16.
- Latencia y throughput medidos (Blackhole p300c, batch 1): prefill pp512 entre 1.931 y 2.847 tok/s segun numero de chips; decode entre 66,80 y 107,43 tok/s; consumo entre 60,6 W (1 chip) y 187,1 W (4 chips); energia entre 0,759 y 1,742 J/token.
- Compatibilidad: `ttnn` 0.83.0; verificada la coincidencia entre decodificacion trazada y eager (32/32) en silicio Blackhole.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Los unicos datos comparables disponibles son los del propio modelo base `surogate/Surogate3.7-35B-A3B`.

| Criterio | Surogate3.7-35B-A3B-Tenstorrent-Tensix | surogate/Surogate3.7-35B-A3B |
|---|---|---|
| Naturaleza | Version cuantizada para NPUs Tensix | Modelo base |
| Parametros | 35B totales / 3B activos (inferido) | 35B totales / 3B activos (inferido) |
| Precision | `bfloat4_b` / `bfloat8_b` / `bf16` | BF16 (segun la model card) |
| Tamano | 21,655 GB empaquetado | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 |
| Plataforma | Tenstorrent Wormhole y Blackhole | GPU o CPU con BF16 |

## Limitaciones y advertencias

- Orientado exclusivamente a hardware Tenstorrent Tensix; no se ejecuta en CUDA, ROCm ni CPU convencional sin desempaquetar.
- La cuantizacion introduce perdida respecto a BF16: KL media de 0,04871 y Top-1 del 90,69 %, lo que puede degradar tareas de razonamiento sensible.
- No hay informacion sobre longitud de contexto, idiomas soportados ni capacidades de agentes o tool calling; no conviene asumirlas en produccion.
- El modelo base es MoE; la model card de esta version no detalla cuantos expertos se enrutan ni si la cuantizacion afecta de forma uniforme a todos ellos.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, el riesgo de sesgo es desconocido.
- Riesgo de alucinacion: no evaluado; las metricas publicadas son de fidelidad frente a BF16, no de veracidad.
- Consumo y rendimiento medidos con batch 1; con batching mayor el throughput y el consumo pueden cambiar y no esta documentado.
- Descargas y likes nulos en Hugging Face (0/0) sugieren un uso comunitario muy limitado; verificar el estado del repositorio antes de depender de el.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.
- La decodificacion trazada se probo sin MTP (multi-token prediction); no hay datos publicados con MTP activado.
- Licencia Apache 2.0 permite uso comercial; las modificaciones se documentan en `NOTICE`.

## Enlaces

- [Hugging Face: Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix)
- [Modelo base: surogate/Surogate3.7-35B-A3B](https://huggingface.co/surogate/Surogate3.7-35B-A3B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-tenstorrent-tensix/)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- BENCHMARKS.md y NOTICE: incluidos en el repositorio del modelo en Hugging Face
