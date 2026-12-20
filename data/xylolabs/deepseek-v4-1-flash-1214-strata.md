# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata

## Resumen
DeepSeek-V4.1-Flash-1214-Strata es un checkpoint cuantizado y empaquetado por Xylolabs para ejecutar el modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214 sobre hardware Tenstorrent Blackhole P300x2 (4 chips, 128 GB de GDDR6 en total). El modelo base tiene 763B parametros en arquitectura MoE `deepseek_v41` con 40 capas, 384 expertos enrutados con top-6 mas 1 experto compartido. El repo ocupa 348.9 GB y combina pesos en safetensors con un formato de empaquetado propietario denominado Strata.

La relevancia de esta variante es que demuestra una via de despliegue de un modelo de 763B parametros en aceleradores no-GPU mediante cuantizacion agresiva de expertos (3-bit, 2-bit y 1.75 bits por peso con trits) y un reparto de memoria entre los cuatro chips Blackhole. No es un modelo nuevo: es un artefacto de inferencia para el modelo base, con licencia MIT en los pesos upstream y Apache-2.0 en el codigo de empaquetado y runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `deepseek_v41` (40 capas, 384 expertos enrutados top-6 + 1 compartido) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: S3_K (3-bit), S2_K (2-bit) y S15_5TRIT (1.75 bpw, 5 trits/byte); capas densas en Q8_G32; embeddings en TP4 row-sharded |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); Apache-2.0 (empaquetado Strata y runner) |
| Formato de pesos | safetensors (empaquetado Strata para Tenstorrent Blackhole) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados y seleccion top-6 mas un experto compartido, identificado con el tag `deepseek_v41`. El checkpoint Strata no reentrena el modelo: aplica un reparto de expertos enrutados (15.360 en total) mediante MCKP balanceado por chip entre tres formatos de cuantizacion (S3_K de 3 bits, S2_K de 2 bits y S15_5TRIT de 1,75 bits por peso con 5 trits por byte), con calibracion FWHT `H_rot`-LDLQ con `G=128` sobre 262.144 tokens. El 53,5% del trafico de `down_proj` y el 33,3% del trafico de `gate/up` operan a 2-bit/3-bit, con 28,62 GiB por chip de expertos y 131,81 GB de almacenamiento total.

Las capas densas usan `Q8_G32`, los embeddings estan particionados en filas con TP4 y las tablas Engram de 203 GB permanecen mapeadas en memoria del host (host-mmap) con fusion `wkv` con compuerta ejecutada en la NPU. El despliegue usa paralelismo de tensor 4 y de expertos 4 (tp4-ep4) sobre los cuatro chips Blackhole. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: no hay documentacion especifica en la informacion disponible, mas alla de lo que hereda del modelo base.
- Generacion de codigo: no documentada en esta ficha.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidad especial: checkpoint optimizado para inferencia en Tenstorrent Blackhole P300x2 con decodificacion estandar (MTP desactivado en las mediciones publicadas).

## Casos de uso
- Inferencia local soberana sobre aceleradores Tenstorrent: el checkpoint permite servir un modelo de 763B parametros en un TT-QuietBox 2 (4x Blackhole p300c, 256 GB DDR5 de host) sin GPU, usando `tt-model-manager` o el runner `tt-strata`.
- Evaluacion de cuantizacion extrema en MoE: util para investigar el impacto de mezclar 3-bit, 2-bit y 1,75 bpw por experto con calibracion FWHT `H_rot`-LDLQ sobre 262.144 tokens, midiendo calidad frente al modelo base en fp8.
- Reproduccion de benchmarks de hardware: el perfil p300x2 publica TTFT, throughput y consumo (147,7 W, 68,04 J/tok, 31,55 GiB de DRAM por chip) para comparar configuraciones de despliegue.
- Prototipado de pipelines de generacion de texto con API compatible: el runner expone un servidor en el puerto 20000 (`--serve --port 20000`), integrable en servicios internos de generacion.
- Estudio de reparto de memoria en sistemas multi-chip: el particionado TP4 de embeddings y el empaquetado MCKP por chip sirven como referencia para disenar despliegues tp4-ep4 en topologias `1x4 FABRIC_1D`.
- Validacion de runners Tenstorrent: util para equipos que integran `tt-model-manager` y quieren verificar la ruta de descarga, servicio y comprobacion (`tt-model check`).

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | Consumo | J/tok | DRAM/chip | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 8,50 s | 60,2 tok/s | 2,52 tok/s | 147,7 W | 68,04 | 31,55 GiB | 7/7 |

Medido en TT-QuietBox 2 (4x Blackhole `p300c`, `1x4 FABRIC_1D`, 180 W/chip, 256 GB DDR5 de host), batch 1, decodificacion estandar (MTP desactivado), `ttnn==0.83.0`, suma hwmon a 4 Hz. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM: 28,62 GiB por chip de expertos, 131,81 GB de almacenamiento total de expertos y 31,55 GiB de DRAM por chip en ejecucion; el repo completo ocupa 348,9 GB, incluyendo tablas Engram de 203 GB mapeadas en host.
- GPU recomendadas: no aplica; el checkpoint esta empaquetado para Tenstorrent Blackhole P300x2 (4 chips, 128 GB GDDR6).
- Host: TT-QuietBox 2 con 256 GB DDR5 para las tablas Engram.
- Consumer GPU: no soportado en el formato Strata; requeriria conversion a otro formato no documentada.
- Despliegue: `tt-model-manager` (`tt-model pull` / `tt-model serve`) o `tt-strata` (`python -m tt_strata.runners.deepseek_v41_runner --store ./dsv41-strata --engram-dir ./dsv41-engram --chips 4 --serve --port 20000`).
- Latencia y throughput: con ISL 512 y OSL 128, batch 1, TTFT de 8,50 s, prefill de 60,2 tok/s y generacion de 2,52 tok/s a 147,7 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata | 763B MoE (base) | no disponible | MIT (pesos) / Apache-2.0 (codigo) | Tenstorrent Blackhole P300x2 | Cuantizacion mixta 3/2/1,75 bpw en expertos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763B MoE | no disponible | MIT | GPU (formato fp8) | Modelo base sin empaquetar |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias
- No es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del modelo base se hereda; no se han publicado evaluaciones de calidad tras la cuantizacion.
- La cuantizacion a 1,75-3 bits en expertos enrutados puede degradar la calidad respecto al fp8 original; no hay datos publicados que lo cuantifiquen.
- El despliegue esta restringido al stack Tenstorrent (`ttnn==0.83.0`, Blackhole P300x2, topologia `1x4 FABRIC_1D`); no es portable a GPU sin conversion no documentada.
- Las tablas Engram de 203 GB requieren host con 256 GB DDR5 y mapeo en memoria; sin ese host el arranque falla.
- El rendimiento publicado es batch 1 con MTP desactivado (2,52 tok/s de generacion); no apto para cargas de alta concurrencia en ese perfil.
- Idiomas soportados no informados; no asumir cobertura multilingue sin verificar el modelo base.
- Licencia: pesos MIT, pero el codigo de empaquetado y runner es Apache-2.0; revisar atribuciones al redistribuir.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Repo con 2 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y poca validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runner empaquetado para tt-model-manager: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/c1c0f961ad5f9cc266cb9430ef7bdef561a1e443
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata/blob/main/BENCHMARKS.md
- Grafico de rendimiento: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata/resolve/main/assets/dsv41-strata-p300x2.png
