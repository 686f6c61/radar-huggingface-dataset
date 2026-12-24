# Xylolabs/INTELLECT-4-Strata-tt-model

## Resumen

INTELLECT-4-Strata-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo PrimeIntellect/INTELLECT-4 (un MoE de 284,3B parámetros con arquitectura `deepseek_v4`) sobre hardware Tenstorrent Blackhole, concretamente una configuración `P300x2` de 4 chips en anillo 1x4. No contiene pesos propios: el repositorio aloja scripts, configuración y un índice de cuantización Strata (`MCKP_2.95`) que referencia los pesos originales de PrimeIntellect en Hugging Face.

El interés actual del paquete reside en que demuestra inferencia de un modelo MoE de gran escala sobre aceleradores alternativos a GPU, utilizando `tt-strata`, `tensix-runner`, `tensix-kernels` y `tt-model-manager` sobre `ttnn==0.83.0`. El modelo base es de solo texto, con 4.096 tokens de contexto en esta configuración, soporte para un único usuario (`max_num_seqs: 1`) y decodificación plana sin MTP.

El despliegue se realiza con los comandos `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`, y requiere Linux x86_64, TT-KMD >= 2.11 y un anillo de 4 chips Blackhole con 128 GB de GDDR6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `deepseek_v4` con 43 capas, 256 expertos enrutados top-6 + 1 compartido, 4-stream Sinkhorn mHC y atención híbrida sliding/CSA/HCA |
| Parametros totales | 284,3B |
| Parametros activos | no disponible (top-6 de 256 expertos enrutados mas 1 compartido, sin cifra oficial de activos) |
| Longitud de contexto | 4.096 tokens en esta configuración |
| Tipos de cuantizacion | Trunk denso Q8_G32; expertos enrutados cuantizados con Strata `MCKP_2.95` (formato propietario) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos upstream; scripts y configuración del bundle bajo Apache-2.0 |
| Formato de pesos | Pesos upstream de PrimeIntellect/INTELLECT-4 (commit `05bf9276cb6d`), sin copias locales; shards `.bh_ep4.bin` generados en el primer arranque y almacén Strata local en NVMe |

## Arquitectura y entrenamiento

El modelo base INTELLECT-4 es un transformer MoE de 284,3B parámetros y 43 capas con 256 expertos enrutados (top-6) más un experto compartido, atención híbrida que combina sliding window, CSA y HCA, y un mecanismo de 4-stream Sinkhorn mHC. La model card del bundle no detalla la composición del dataset ni si hubo RLHF o DPO; esos datos pertenecen a la model card upstream de PrimeIntellect, no incluida en la información disponible.

La innovación de este repositorio es el empaquetado `Strata` (`MCKP_2.95`), que convierte los expertos enrutados a un formato cuantizado de 95,16 GiB y el trunk denso a Q8_G32 (7,25 GiB), sumando unos 102,4 GiB en NVMe. El despliegue usa paralelismo TP4+EP4 entre los 4 chips Blackhole (27,32 GiB por chip) y genera shards `.bh_ep4.bin` en el primer arranque salvo que se pase `--store`.

## Capacidades

- Generación de texto en inglés y otros idiomas según el modelo base (idiomas no detallados en la información disponible).
- Razonamiento y matemáticas heredados del modelo base MoE, sin datos específicos de benchmarks en este bundle.
- Generación de código no documentada explícitamente para este paquete.
- Sin soporte de visión, audio ni multimodalidad: es un modelo de solo texto.
- No se documenta tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Inferencia con un único usuario (`max_num_seqs: 1`) y decodificación plana sin MTP.

## Casos de uso

- Evaluación de hardware Tenstorrent Blackhole: el paquete permite medir el rendimiento real de un MoE de 284,3B sobre 4 chips P300x2 con TTFT de 1,88 s, 272,2 tok/s de prefill y 1,7 tok/s de generación en batch 1.
- Prototipado de inferencia de gran escala fuera de GPU: útil para equipos que quieren comparar el consumo energético (148,7 W en el perfil medido) frente a soluciones con A100 o H100.
- Integración en pipelines de `tt-model-manager`: los comandos `tt-model pull/serve/check/stop` facilitan pruebas automatizadas de despliegue y verificación con `7/7` checks greedy superados.
- Investigación en cuantización de expertos MoE: el formato Strata `MCKP_2.95` sirve para estudiar el impacto de comprimir expertos enrutados frente a la precisión del trunk denso.
- Validación de despliegues productivos en entornos de borde o centros de datos con aceleradores Tenstorrent, donde el consumo de 180 W por chip es una restricción clave.
- Generación de texto de un solo usuario con contexto de 4.096 tokens para tareas de resumen, extracción o asistencia puntual en entornos aislados.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1,88 s | 272,2 tok/s | 1,7 tok/s | 148,7 W | 90,79 | 4-chip TP4+EP4 Strata MCKP_2.95 (27,32 GiB/chip) |

Medido en TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 180 W/chip), batch 1, decodificación plana sin MTP, `ttnn 0.83.0`, suma de hwmon a 4 Hz. Verificación greedy: `7/7` prompts pasados. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible.

## Requisitos de hardware

- 4 chips Tenstorrent Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6) para servir con EP4+TP4.
- Memoria por chip en el perfil medido: 27,32 GiB.
- Almacenamiento NVMe de unos 102,4 GiB para el almacén Strata local (95,16 GiB de expertos cuantizados + 7,25 GiB de Q8_G32 del trunk denso) más los shards `.bh_ep4.bin`.
- No cabe en GPU de consumo: el requisito es hardware Tenstorrent Blackhole, no RTX 4090 ni similares.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, toolchain SFPI 7.96.0 (provisionada por `install.sh` si difiere).
- Despliegue mediante `tt-model pull`, `tt-model serve` en el puerto 20000, `tt-model check` y `tt-model stop`. También se menciona `vllm` en las etiquetas del repositorio.
- Consumo medido: 148,7 W en el perfil p300x2 (180 W por chip nominales en el QuietBox 2).
- Throughput: 1,7 tok/s de generación y 272,2 tok/s de prefill con batch 1, ISL 512 y OSL 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Rendimiento medido |
|---|---|---|---|---|---|
| INTELLECT-4-Strata-tt-model (bundle) | 284,3B MoE | 4.096 | MIT (pesos) / Apache-2.0 (scripts) | 4x Blackhole P300x2 | 1,7 tok/s tg, 272,2 tok/s pp, 148,7 W |
| PrimeIntellect/INTELLECT-4 (upstream) | 284,3B MoE | no disponible en esta ficha | MIT | GPU (no disponible en esta información) | no disponible |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere 4 chips Blackhole en anillo 1x4 (128 GB GDDR6); no es un despliegue genérico en GPU.
- El primer arranque empaqueta el almacén Strata `MCKP_2.95` (~102,4 GiB en NVMe) y los shards `.bh_ep4.bin`, lo que implica tiempo y espacio de disco considerables si no se pasa `--store`.
- Solo texto; sin visión, audio ni multimodalidad.
- Contexto limitado a 4.096 tokens, muy inferior al de otros modelos de este tamaño.
- Un solo usuario concurrente (`max_num_seqs: 1`).
- Decodificación plana sin MTP en las mediciones; no hay datos de rendimiento con MTP.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) ni datos de sesgos o alucinación en la información disponible.
- Idiomas soportados no documentados.
- Los pesos provienen de PrimeIntellect/INTELLECT-4 y se rigen por su licencia MIT upstream; los scripts del bundle son Apache-2.0.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- El modelo base está referenciado con el commit `05bf9276cb6d`; cambios upstream pueden afectar la reproducibilidad si no se fija dicho commit.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/18ecd1d9b7b955d25409a3ab6d35336f84953e07
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-bfp-gptq (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
