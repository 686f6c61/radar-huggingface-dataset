# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model

## Resumen

DeepSeek-V4.1-Flash-1214-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` sobre hardware Tenstorrent Blackhole. El modelo subyacente es un MoE de 763.000 millones de parametros con 40 capas, 384 expertos enrutados con top-6 mas un experto compartido, y una componente denominada Engram.

El repositorio no contiene pesos en formato convencional, sino scripts, configuracion y referencias a un almacen de pesos preempaquetado en cuantizacion Strata MCKP (`S3_K/S2_K/S15_5TRIT`, `G=128`, `H_rot`-LDLQ) alojado en otro repositorio, junto con dos shards de Engram de aproximadamente 203 GB que se cargan mediante mmap desde el host.

Su relevancia es acotada pero especifica: es una de las pocas integraciones publicadas para servir un MoE de este tamano sobre aceleradores Tenstorrent con paralelismo tensor y de expertos (TP4+EP4) en un anillo de cuatro chips. La licencia declarada en el repositorio es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `deepseek_v41` (transformer con 40 capas, 384 expertos enrutados top-6 + 1 compartido, componente Engram) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens por defecto en la configuracion de servicio |
| Tipos de cuantizacion | Strata MCKP (`S3_K`, `S2_K`, `S15_5TRIT`), grupo G=128, `H_rot`-LDLQ |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, heredada del modelo base); scripts y configuracion Apache-2.0 |
| Formato de pesos | Almacen Strata preempaquetado (~132 GB) + shards Engram en mmap (`model-00047/00048`, ~203 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados, seleccionando los 6 mejores mas un experto compartido por token. Incorpora una componente llamada Engram, servida en este despliegue como dos shards separados que se mapean en memoria desde el host y se fusionan en la NPU mediante una compuerta `wkv` (gated fusion).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio se centra exclusivamente en el despliegue en hardware Tenstorrent. La innovacion tecnica destacable de este paquete es la cuantizacion Strata MCKP con rotacion `H_rot`-LDLQ y el reparto TP4+EP4 sobre cuatro chips Blackhole, con aproximadamente 31,55 GiB por chip.

## Capacidades

- Generacion de texto (pipeline `text-generation`).
- Razonamiento y codigo heredados del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la model card.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento con etiquetas think no confirmado; el despliegue indica MTP desactivado en la configuracion de benchmark.

## Casos de uso

- Evaluacion de hardware Tenstorrent: el paquete sirve para medir el rendimiento real de un MoE de 763B sobre Blackhole P300x2 en configuracion TP4+EP4, con metricas de TTFT, tokens por segundo y consumo energetico.
- Investigacion en cuantizacion: permite validar la calidad de la cuantizacion Strata MCKP (`S3_K/S2_K/S15_5TRIT`) frente a los pesos originales del modelo base en tareas de generacion.
- Pruebas de integracion con tt-model-manager: util para desarrolladores que quieran incorporar el flujo `tt-model pull/serve/check/stop` en sus pipelines de despliegue.
- Benchmarking energetico: con 147,7 W medidos y 68,04 J/token, es adecuado para estudios de eficiencia por token en aceleradores de bajo consumo relativo.
- Prototipado de inferencia single-user: con `max_num_seqs: 1` y contexto de 2.048 tokens, encaja en escenarios de demo o validacion de un unico usuario interactivo.
- Verificacion de la fusion Engram en NPU: permite reproducir y auditar el mecanismo de mmap de los shards de 203 GB y la compuerta `wkv` sobre el chip.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 8,50 s | 60,2 tok/s | 2,52 tok/s | 147,7 W | 68,04 | TP4+EP4 Strata MCKP (31,55 GiB/chip) + Engram en mmap de host |

Las mediciones se realizaron en un TT-QuietBox 2 (4x Blackhole `p300c`, anillo `1x4`, 180 W/chip, 256 GB DDR5 de host), batch 1, decodificacion simple con MTP desactivado, `ttnn 0.83.0` y suma de hwmon a 4 Hz. Las comprobaciones greedy pasaron 7 de 7. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 128 GB GDDR6 repartidos en cuatro chips Blackhole (`p300c`), con 31,55 GiB por chip en el perfil TP4+EP4.
- GPU recomendadas: no aplica; requiere exclusivamente hardware Tenstorrent Blackhole `P300x2` (4 chips en anillo `1x4`). No es compatible con GPU NVIDIA o AMD.
- Cabe en consumer GPU: no.
- RAM de host: 256 GB, o mmap sobre NVMe para los shards Engram de 203 GB.
- Software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`, SFPI 7.96.0.
- Despliegue: `tt-model pull`, `tt-model serve` (puerto 20000), `tt-model check`, `tt-model stop`.
- Latencia y throughput: TTFT de 8,50 s con ISL 512; 60,2 tok/s de prefill y 2,52 tok/s de generacion por usuario; 147,7 W y 68,04 J/token.
- Descarga inicial: ~132 GB del almacen Strata y ~203 GB de los dos shards Engram, salvo que se pasen `--store` y `--engram-dir`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata-tt-model | 763B MoE | 2.048 (por defecto) | Blackhole P300x2 (4 chips) | MIT (pesos) | Repositorio publico en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763B MoE | no disponible | GPU convencional | MIT | Repositorio publico en HF |
| Alternativas MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere cuatro chips Blackhole en anillo `1x4` (2x `p300c`, 128 GB GDDR6) para el servicio EP4+TP4; no funciona en otras configuraciones.
- La primera ejecucion descarga ~132 GB del almacen cuantizado y ~203 GB de shards Engram si no se indican rutas locales.
- Solo texto, un unico usuario (`max_num_seqs: 1`) y 2.048 tokens de contexto por defecto.
- El paquete no incluye los pesos en si; depende de repositorios externos y de versiones concretas de `ttnn`, SFPI y TT-KMD.
- Las metricas de rendimiento son de un perfil muy concreto (batch 1, MTP desactivado, ISL 512, OSL 128) y no deben extrapolarse a otros escenarios.
- No se han publicado evaluaciones de calidad, sesgos o alucinacion especificas de esta cuantizacion.
- La cuantizacion Strata MCKP puede degradar la precision respecto a los pesos originales; no se aportan datos comparativos.
- Licencia MIT para los pesos y Apache-2.0 para scripts y configuracion; el uso comercial esta permitido, pero debe respetarse la licencia upstream.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Almacen de pesos Strata: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/c1c0f961ad5f9cc266cb9430ef7bdef561a1e443
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
