# Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed

## Resumen

`Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed` no es un modelo completo, sino un paquete de tablas Engram preempaquetadas para el modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario Sibbers bajo licencia MIT y ocupa 202,8 GB (188,83 GiB) en el Hub, distribuidos en dos ficheros `.bin` de tablas Engram, un mapa de tokens y ficheros de manifiesto.

El paquete resuelve un problema logístico concreto: el release original de DeepSeek-V4.1-Flash-1214 reparte sus tablas Engram entre los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` (unos 94 GiB cada uno), y los usuarios de TensorFold que quieran servir el modelo con la cuantización EXL3 de 2,9 bpw de Mia-AiLab necesitarían empaquetar esos shards localmente. Este repositorio ofrece el resultado ya empaquetado en formato de sharding por filas que el cargador DeepSeek-V4.1 de `ashhart/TensorFold` lee directamente.

El interés del repositorio es acotado pero real: es un repack que preserva el byte original de las filas FP8 Engram (`F8_E4M3` de 256 bytes más escala `F8_E8M0` de 8 bytes, 264 bytes por fila), sin recuantizar, y con verificación SHA-256 y de 200 004 filas devueltas sin diferencias. Solo es útil si se va a desplegar el modelo base 1214 en TensorFold sobre Apple Silicon con streaming de Engram desde NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no contiene los pesos del modelo, solo tablas Engram con formato de fila FP8 `F8_E4M3` + escala `F8_E8M0`) |
| Parametros totales | no disponible (corresponde al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no declarado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Filas Engram en FP8 `F8_E4M3` con escala `F8_E8M0` (264 B/fila, sin recuantizar). Pensado para combinarse con la cuantizacion EXL3 de 2,9 bpw del modelo base |
| Idiomas soportados | no disponibles (no declarados para el paquete; heredados del modelo base) |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario de TensorFold (row-shard: `engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`), mas `engram-token-map.bin` y manifiestos JSON |

Detalle de ficheros del repositorio:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `engram-l1-r0of1.bin` | 101 377 632 448 | `240d0bb1cc3d16c25ecd3c3994cb1576fea481a2356318ef4004f8cecfafb8f1` |
| `engram-l14-r0of1.bin` | 101 380 408 144 | `4b4e7a9969d76c530a56dd5e7a227b5d6ef53962dd1ed239aea47d21b08603aa` |
| `engram-token-map.bin` | 517 680 | `809eb0a93c59a539bfd4e0deb0fc1a50ee481247a6e89bcf6b56d4c2483283d1` |
| `engram-token-map.bin.json` | 1 614 | `b616f5fcbeb5e06f757140c493e273415fb7ee3378224938f8a1978edf34cac1` |
| `engram-manifest.json` | 1 605 | `34faa7f8805a010f4c610717681e2682da864fc8dab1979600140836ba6b9643` |

## Arquitectura y entrenamiento

La model card del paquete no describe la arquitectura del modelo base. Lo que documenta es el formato de almacenamiento de las tablas Engram: dos tablas, correspondientes a las capas 1 y 14 (el par de capas que el release 1214 dedica a Engram), con 384 006 168 filas en la capa 1 y 384 016 682 filas en la capa 14. Cada fila son 264 bytes: el embedding FP8 `F8_E4M3` de 256 bytes del release más su escala `F8_E8M0` de 8 bytes.

El empaquetado se realizó con `tf-dsv41-engram-pack pack` a partir de los shards `model-00047-of-00048.safetensors` (capa 1, SHA-256 `d2f2b00b1913d0c508acee1c04051c648ce9dcf4e0328702fc5f0ed4d14dc7bf`) y `model-00048-of-00048.safetensors` (capa 14, SHA-256 `56f2a0e34e77d02ced3a9a25569283b1836dd0480faeb5c26811d9fdb70e9ead`), los dos shards que contienen las tablas Engram del release. No hay recuantización: es un repack que preserva el byte original. Verificación con `tf-dsv41-engram-pack verify`: 200 004 filas releídas con el lector del servidor (100 000 aleatorias + primera + última por capa), con 0 diferencias. El sufijo `r0of1` indica rango 0 de 1, es decir, la tabla completa para servicio en un solo nodo.

No se documenta nada sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base en la información disponible. El `engram-manifest.json` guarda 50 filas de muestra por capa para la comprobación de arranque del servidor, y `engram-token-map.bin.json` registra los hashes del tokenizer y de la configuración así como el commit de `inference/engram.py` con el que se construyó el mapa de tokens. El modelo base está referenciado en los tags como `finetune:deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Capacidades

- No es un modelo generativo: es un activo complementario de datos. No genera texto, código ni ninguna salida.
- Proporciona las tablas Engram preempaquetadas para que el cargador `tensorfold-dsv41` las lea desde disco en formato row-shard.
- Permite evitar el empaquetado local de los dos shards fuente de ~94 GiB en máquinas con poco espacio o poco tiempo de proceso.
- Incluye un mapa de tokens (`engram-token-map.bin`) que coincide con el checkpoint para el que fue generado, necesario para el arranque del servidor.
- Incluye manifiesto con 50 filas de muestra por capa para la comprobación de integridad en el arranque.
- Pensado para streaming desde NVMe: el ejemplo documentado con `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` funciona con `< 230 GiB` de memoria cableada en un Apple M5 Ultra de 256 GB.
- No soporta tool calling, agentes, reasoning ni capacidades multilingües por sí mismo; esas capacidades residen en el modelo base, no documentadas aquí.

## Casos de uso

- **Despliegue de DeepSeek-V4.1-Flash-1214 en Apple Silicon con TensorFold**: copiar este paquete a la SSD local y apuntar `TF_DSV41_ENGRAM_DIR` al directorio de shards, junto con la cuantización EXL3 de 2,9 bpw de Mia-AiLab. Evita empaquetar manualmente los dos shards de ~94 GiB antes de arrancar.
- **Preparación de servidores sin acceso a los shards fuente**: en entornos donde no interesa descargar los 48 shards completos del release original, este paquete aísla las dos tablas Engram y el mapa de tokens necesarios para el arranque.
- **Validación de integridad de despliegues**: los SHA-256 por fichero, los manifiestos JSON y las muestras de filas permiten verificar que las tablas servidas coinciden con las del release 1214 sin recomputar el repack completo.
- **Cálculo de presupuesto de memoria y disco**: los tamaños exactos por tabla (101,4 GB y 101,4 GB) permiten planificar el espacio NVMe y el límite de memoria cableada (`sysctl iogpu.wired_limit_mb`) antes de desplegar, con el objetivo de mantenerse por debajo de 230 GiB en máquinas de 256 GB.
- **Reproducibilidad de evaluaciones**: fijar las tablas Engram a una versión concreta evita que una actualización del modelo base cambie las tablas y añada variabilidad a las medidas de prefill y decode de eval.
- **Integración en pipelines de despliegue automatizado**: el comando `hf download` con `--local-dir`, junto con el respaldo de `TF_DSV41_ASSETS`, permite automatizar el aprovisionamiento de la ruta del mapa de tokens y de las tablas en una flota de máquinas Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible. La model card sí publica cifras de rendimiento del servidor `tensorfold-dsv41` en un Apple M5 Ultra de 256 GB con EXL3 2,9 bpw y Engram transmitido por NVMe (`< 230 GiB` de memoria cableada). El autor las marca como cifras de pre-release:

| Carril | Flags adicionales | Prefill (32K) | Decode (simple / DSpark) | Descripcion |
|---|---|---:|---:|---|
| Lane 1 - Exact (0-ULP) | ninguno | ~743 tok/s | ~45,8 / ~85 tok/s | Prefill y decode bit-exactos 0-ULP (delta de logprob 0,0 frente a referencia escalar); DSpark sin pérdida |
| Lane 2 - Precise | `TF_EXL3_PREFILL_TENSOROPS=twosum` | ~1 556 tok/s | ~45,8 / ~85 tok/s | Prefill FP16 a FP32 con TwoSum compensado (~2x más rápido) y decode 0-ULP; DSpark sin pérdida |
| Lane 3 - Balanced (recomendado) | `TF_EXL3_PREFILL_TENSOROPS=turbo` `TF_EXL3_FAST_DECODE_FP32=1` | ~2 286 tok/s | ~50,5 / ~118,5 tok/s | Modo más rápido para la mayoría de usos; DSpark sin pérdida |

Los tres carriles activan `TF_DSV41_DRAFT_AUTOSKIP=auto`, de modo que los prompts con baja tasa de aceptación vuelven al decode simple sin perder rendimiento. El autor indica que publicará benchmarks completos de release y entre plataformas al cortar la siguiente versión de TensorFold.

## Requisitos de hardware

- **Almacenamiento**: al menos 188,83 GiB para este paquete (`engram-l1-r0of1.bin` y `engram-l14-r0of1.bin` suman ~202,7 GB) más el checkpoint EXL3 del modelo base. El autor recomienda SSD NVMe local rápida para el directorio Engram, evitando montajes de red o discos USB externos.
- **Memoria**: el ejemplo documentado usa un Apple M5 Ultra de 256 GB con menos de 230 GiB de memoria cableada. La variable `sysctl iogpu.wired_limit_mb` controla el límite; el autor aconseja subirlo al valor que imprime TensorFold si el arranque falla por memoria cableada.
- **GPU**: el único hardware documentado es Apple M5 Ultra de 256 GB. No hay datos para A100, H100 ni RTX 4090 en la información disponible. Según el autor, el modelo base con esta cuantización no entra en GPU de consumo en este formato.
- **SO y runtime**: macOS 26 o superior (Metal 4). TensorFold compilado desde una revisión que contenga los PR `#10892` (`TF_EXL3_FAST_DECODE_FP32`) y `#10907` (prefill Ozaki 0-ULP por defecto), con Zig 0.17.0 o superior (`zig build dsv41-metal-serve -Doptimize=ReleaseFast`).
- **Opción de despliegue**: `tensorfold-dsv41`, que `tensorfold serve` invoca automáticamente si está en `PATH` o junto a `tensorfold`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Variables de entorno**: `TF_DSV41_ENGRAM_DIR` apunta a los shards de filas y al manifiesto; `engram-token-map.bin` se busca en `TF_DSV41_ASSETS` si está definida, si no en `<model_dir>/engram-token-map.bin` y, como respaldo, en `<engram_dir>/engram-token-map.bin`.
- **Latencia y throughput**: ver la tabla de la sección de benchmarks (cifras de pre-release). No hay latencias por petición publicadas.

## Comparativa con modelos similares

No hay alternativas publicadas con el mismo rol (paquetes de tablas Engram preempaquetadas para DeepSeek-V4.1-Flash-1214) en la información disponible. La única referencia de la que depende es el propio release de DeepSeek-V4.1-Flash-1214, cuyas tablas Engram viajan dentro de los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`.

| Alternativa | Formato de tablas Engram | Preparación previa | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (`Sibbers/...-engram-packed`) | Row-shard `.bin` para TensorFold, 188,83 GiB | Ninguna; listo para `TF_DSV41_ENGRAM_DIR` | MIT | Hub de Hugging Face |
| Shards del release (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) | Safetensors, tablas en shards 47 y 48 (~94 GiB cada uno) | Requiere ejecutar `tf-dsv41-engram-pack` localmente | Licencia del modelo base, no disponible en la información | Hub de Hugging Face |
| Checkpoint EXL3 (`Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`) | No incluye tablas Engram | Requiere las tablas de este paquete o el repack local | No disponible en la información | Hub de Hugging Face |

## Limitaciones y advertencias

- No es un modelo: no produce inferencia por sí solo. Requiere el checkpoint completo `deepseek-ai/DeepSeek-V4.1-Flash-1214` o la versión EXL3 de Mia-AiLab.
- Las tablas Engram son específicas de release: solo sirven para la versión 1214 y no sustituyen a las tablas de otra versión ni de otro formato.
- Solo hay un rango y un nodo (`r0of1`): no está prevista la distribución en varios nodos para servir estas tablas.
- El mapa de tokens depende del tokenizer, la configuración y el commit de `inference/engram.py` registrados en `engram-token-map.bin.json`; si el checkpoint cambia de versión o de tokenizer, el mapa debe regenerarse.
- La comprobación de integridad verificó 200 004 filas de 768 millones totales; es una verificación estadística, no exhaustiva, aunque los SHA-256 por fichero sí cubren el contenido completo.
- Las cifras de rendimiento son de pre-release, medidas en un solo hardware (Apple M5 Ultra de 256 GB) y con una sola cuantización (EXL3 2,9 bpw). El autor advierte que faltan benchmarks completos y entre plataformas.
- El paquete está en el repositorio desde el 15 de diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia de terceros que lo hayan validado.
- Los iconos de soporte de GPU, idiomas y contexto del modelo base no vienen declarados en esta ficha; quien lo evalúe debe consultar el release de DeepSeek-V4.1-Flash-1214.
- No hay información sobre sesgos, tasas de alucinación ni restricciones adicionales de licencia del modelo base. La licencia MIT del paquete cubre solo el repack, no los pesos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint EXL3 2,9 bpw de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- TensorFold (runtime): https://github.com/ashhart/TensorFold
