# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata

## Resumen

DeepSeek-V4.1-Flash-1214-Strata es un checkpoint empaquetado (pre-packed) para hardware Tenstorrent Blackhole P300x2 que redistribuye los pesos del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214 (763B parametros, arquitectura `deepseek_v41`, 40 capas, 384 expertos enrutados con top-6 mas 1 compartido) en un formato optimizado para inferencia sobre 4 chips Blackhole con 128 GB de GDDR6 agregada. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, con licencia MIT heredada del modelo base.

El checkpoint aplica un empaquetado especifico denominado Strata: los 15.360 expertos enrutados se reparten de forma equilibrada por chip mediante MCKP entre tres formatos de cuantizacion (S3_K a 3 bits, S2_K a 2 bits y S15_5TRIT a 1,75 bits por peso con 5 trits por byte), con rotacion FWHT de grupo G=128 y escalas y anchos de bit elegidos sobre 262.144 tokens. Los embeddings se fragmentan en TP4 por filas, las capas densas usan Q8_G32 y las tablas Engram de 203 GB permanecen mapeadas desde el host con fusion `wkv` en la NPU. Todo el store de pesos ocupa 131,81 GB con 28,62 GiB por chip.

Es relevante ahora porque demuestra que un modelo MoE de 763B puede servirse en un equipo de escritorio de 4 chips Blackhole (TT-QuietBox 2, 256 GB de DDR5) con 147,7 W y un throughput medido de 60,2 tok/s en prefill y 2,52 tok/s en decodificacion a batch 1, una combinacion que normalmente exigiria multiples aceleradores de centro de datos. El repositorio tiene 150,4 GB, 109 descargas y 1 like en el momento de la consulta; conviene advertir que el autor indica que los enlaces de descarga anteriores al 23 de diciembre de 2026 contienen un fallo de maquetado de tiles en las capas 2 a 7 y deben repetirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `deepseek_v41` (transformer con 40 capas, 384 expertos enrutados top-6 mas 1 compartido por capa) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible (la model card solo especifica top-6 de 384 expertos enrutados mas 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | S3_K (3 bits), S2_K (2 bits), S15_5TRIT (1,75 bpw, 5 trits/byte), Q8_G32 para capas densas, embeddings en FP8/TP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); empaquetado Strata y runner bajo Apache-2.0 |
| Formato de pesos | safetensors (checkpoint pre-packed para Tenstorrent Blackhole) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 763B parametros con 40 capas y 15.360 expertos enrutados en total, del que se seleccionan 6 expertos enrutados mas 1 compartido por token y por capa. El checkpoint Strata no reentrena los pesos: se limita a redistribuirlos para ejecucion en 4 chips Blackhole `p300c` interconectados mediante un enlace `1x4 FABRIC_1D`. Los expertos se asignan por chip con un problema de mochila multi-restriccion (MCKP) balanceado que combina tres formatos: S3_K a 3 bits, S2_K a 2 bits y S15_5TRIT a 1,75 bits por peso codificando 5 trits por byte. Los anchos de bit y las escalas se eligieron sobre una muestra de 262.144 tokens, de modo que el 53,5% del trafico de `down_proj` y el 33,3% del trafico de `gate/up` quedan a 2 y 3 bits respectivamente, con un total de 28,62 GiB de expertos por chip y un store global de 131,81 GB.

Otras decisiones tecnicas destacadas son la rotacion FWHT con grupo G=128 aplicada antes de la cuantizacion, el uso de Q8_G32 en las capas densas, el sharding TP4 por filas de los embeddings y la gestion de las tablas Engram de 203 GB mediante mmap en el host con fusion condicionada por `wkv` ejecutada en la NPU. El README no documenta el numero de tokens de preentrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos pertenecen a la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214, no a este repositorio.

## Capacidades

- Generacion de texto y conversacion multirreferencia, con pipeline `text-generation` y marca `conversational`.
- Razonamiento y resolucion de tareas de dominio general mediante una arquitectura MoE de gran escala (763B parametros).
- Ejecucion en hardware Tenstorrent Blackhole mediante el runtime `tt-strata` o el gestor `tt-model-manager`.
- Servido HTTP local con `tt-model serve` y comprobacion rapida con `tt-model check`.
- Soporte de despliegue en topologia TP4/EP4 sobre 4 chips Blackhole.
- Tool calling, function calling, capacidades de agente, modo de pensamiento explicito, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local soberana en laboratorio: el checkpoint permite ejecutar un MoE de 763B completamente on-premise sobre un TT-QuietBox 2 (4 chips Blackhole, 256 GB de DDR5 de host) sin GPU de centro de datos, util para entornos con requisitos de confidencialidad o de ahorro energetico.
- Prototipado de modelos frontera en equipos de investigacion: con 131,81 GB de store y 28,62 GiB de expertos por chip, se puede validar el comportamiento de un MoE de gran tamano en un nodo de escritorio antes de escalar a clusters mayores.
- Evaluacion de tecnicas de cuantizacion mixta: los formatos S3_K, S2_K y S15_5TRIT con rotacion FWHT y seleccion MCKP sobre 262.144 tokens sirven como banco de pruebas para estudiar el impacto del bit-width en la calidad de modelos MoE.
- Benchmarking de hardware Tenstorrent: el runner y el gestor permiten reproducir perfiles medidos (TTFT 8,50 s, prefill 60,2 tok/s, decodificacion 2,52 tok/s, 147,7 W, 68,04 J/token a batch 1 con ISL 512/OSL 128) para caracterizar la plataforma Blackhole.
- Investigacion en offloading de memoria: las tablas Engram de 203 GB se mantienen mapeadas desde el host con fusion `wkv` en la NPU, lo que permite estudiar arquitecturas de memoria heterogenea host/dispositivo en inferencia de gran escala.
- Aplicaciones de baja concurrencia y alto valor por token: con 2,52 tok/s en decodificacion a batch 1, el modelo encaja en tareas asincronas como generacion de informes, analisis de documentos o asistencia interna, donde la latencia por token no es critica.
- Entorno de desarrollo para integradores de Tenstorrent: el proyecto `tt-strata` (Apache-2.0) permite extender el runner y adaptar el empaquetado Strata a otras topologias o modelos MoE.

## Benchmarks y rendimiento

El autor publica una tabla de rendimiento medida en TT-QuietBox 2 (4x Blackhole `p300c`, `1x4 FABRIC_1D`, 180 W por chip, host con 256 GB de DDR5, batch 1, decodificacion sin MTP, `ttnn==0.83.0`, suma hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | DRAM/chip | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 8,50 s | 60,2 tok/s | 2,52 tok/s | 147,7 W | 68,04 | 31,55 GiB | 7/7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/GDDR6: 28,62 GiB de expertos por chip y 31,55 GiB de pico por chip medidos en el perfil p300x2; el store distribuido total ocupa 131,81 GB.
- Memoria de host: las tablas Engram de 203 GB se mapean desde el host, por lo que el sistema necesita al menos 256 GB de DDR5 en el host, segun la configuracion de referencia.
- GPU/Hardware recomendado: Tenstorrent Blackhole `p300c` x4 en configuracion P300x2 con enlace `1x4 FABRIC_1D`, por ejemplo un TT-QuietBox 2 con 180 W por chip. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo; no hay soporte documentado para CUDA, ROCm ni Metal en esta informacion.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), el repositorio `Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model`, y ejecucion directa con `python -m tt_strata.runners.deepseek_v41_runner --store ... --engram-dir ... --chips 4 --serve --port 20000`.
- Latencia y throughput: TTFT de 8,50 s, prefill de 60,2 tok/s y decodificacion de 2,52 tok/s a batch 1 con ISL 512 y OSL 128, con 147,7 W de consumo y 68,04 J/token.

## Comparativa con modelos similares

No hay datos comparativos publicados para otros checkpoints empaquetados de esta categoria en la informacion disponible. La siguiente tabla recoge la unica referencia con cifras documentadas (el propio checkpoint) y los datos del modelo base:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata (este) | 763B MoE (top-6 + 1 compartido) | no disponible | 2,52 tok/s decodificacion, 60,2 tok/s prefill, 147,7 W en P300x2 | MIT (pesos) / Apache-2.0 (packing) | Hugging Face, 4 chips Blackhole |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 763B MoE | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo empaquetado para un hardware muy especifico: el checkpoint solo es utilizable en Tenstorrent Blackhole P300x2 (4 chips, 128 GB de GDDR6) con el runtime `tt-strata`; no se documenta soporte para GPU convencionales.
- Requisitos de memoria del host elevados: las tablas Engram de 203 GB se manejan mediante mmap desde el host, por lo que el host necesita al menos 256 GB de DDR5.
- Incidencia conocida en los pesos: el autor advierte de que las descargas realizadas antes del 23 de diciembre de 2026 contienen un maquetado de tiles incorrecto en las capas 2 a 7, lo que provoca que los chips lean pesos erroneos; hay que repetir `hf download`.
- Throughput bajo a batch 1: 2,52 tok/s en decodificacion limita el uso a cargas asincronas o de baja interaccion; la model card no reporta resultados a batch mayor ni con MTP activado.
- Riesgo de alucinacion, sesgos y comportamiento multilingue: no se documentan en la model card; hay que remitirse a la evaluacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Licencias: los pesos upstream son MIT, pero el packing y el runner Strata son Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; hay que conservar los avisos de ambas.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Idiomas y contexto: no disponibles; cualquier requisito concreto de longitud de contexto o de cobertura linguistica debe validarse contra la model card del modelo base.
- Proyecto en fase temprana: 109 descargas, 1 like y un empaquetado con revisiones recientes; no hay garantia de estabilidad del formato ni de los numeros publicados.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- Repositorio de runtime tt-model: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runner tt-strata: https://github.com/XylolabsInc/tt-strata/tree/c1c0f961ad5f9cc266cb9430ef7bdef561a1e443
- Utilidades tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tabla de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata/blob/main/BENCHMARKS.md
