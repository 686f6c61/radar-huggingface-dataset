# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model

## Resumen

DeepSeek-V4.1-Flash-1214-Strata-tt-model es un paquete de pesos y configuracion publicado por Xylolabs para ejecutar el modelo DeepSeek-V4.1-Flash-1214 de deepseek-ai sobre aceleradores Tenstorrent Blackhole P300x2 (4 chips en anillo 1x4). No es un modelo entrenado desde cero, sino una adaptacion de despliegue: pesos preempaquetados en formato Strata MCKP (variantes S3_K/S2_K/S15_5TRIT con rotacion FWHT de grupo G=128) junto con scripts e infraestructura de ejecucion sobre el stack ttnn 0.83.0.

El modelo base es un MoE de 763.000 millones de parametros con 40 capas, 384 expertos enrutados con top-6 mas un experto compartido, y un mecanismo adicional denominado Engram que se sirve mediante shards mapeados en memoria del host (model-00047/00048, unos 203 GB). La distribucion en hardware se resuelve con tensor parallel 4 y expert parallel 4 (TP4+EP4), ocupando aproximadamente 31,55 GiB por chip.

Su relevancia es acotada pero clara: demuestra la puesta en produccion de un MoE de escala frontera sobre silicio no-GPU (Tenstorrent), con metricas de rendimiento publicadas y licencia MIT en los pesos. Esta pensado para entornos de evaluacion e investigacion con ese hardware concreto, no para despliegue generalista en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sparse (tipo deepseek_v41) con mecanismo Engram; 40 capas; 384 expertos enrutados top-6 + 1 experto compartido |
| Parametros totales | 763.000 millones (modelo base) |
| Parametros activos | No disponible (top-6 sobre 384 expertos enrutados; el numero exacto de activos no se publica) |
| Longitud de contexto | 2.048 tokens por defecto (configuracion de servicio `max_num_seqs: 1`) |
| Tipos de cuantizacion | Strata MCKP: S3_K, S2_K y S15_5TRIT con rotacion FWHT G=128; empaquetado especifico para Tensix |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, heredada del modelo base); scripts y configuracion Apache-2.0 |
| Formato de pesos | Pesos Strata preempaquetados + shards Engram para mmap en host; servicio via `tt-model` (tt-model-manager) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de arquitectura `deepseek_v41` con 763.000 millones de parametros totales, 40 capas, 384 expertos enrutados con seleccion top-6 y un experto compartido por capa. A esto se anade Engram, un componente auxiliar del modelo base cuyos pesos se distribuyen en dos shards (model-00047 y model-00048, aproximadamente 203 GB) que en este paquete se cargan mediante mmap desde el host en lugar de residir en la NPU. La fusion gated de `wkv` se ejecuta en la propia NPU.

El paquete de Xylolabs no incluye entrenamiento: es una adaptacion de despliegue que reempaqueta los pesos del modelo base en cuantizacion Strata MCKP con rotacion FWHT (grupo G=128), disenada para el formato nativo de Tensix. La ejecucion se reparte con tensor parallel 4 y expert parallel 4 sobre los cuatro chips Blackhole, con unos 31,55 GiB de pesos por chip. El stack soportado es ttnn 0.83.0, con commits fijados de tt-strata, tensix-runner y tensix-kernels, y SFPI 7.96.0 aprovisionado por `install.sh`. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo y matematicas propios del modelo base DeepSeek-V4.1-Flash-1214, si bien no hay detalles publicados en este paquete.
- Ejecucion de un MoE de gran escala con enrutamiento top-6 sobre 385 expertos por capa (384 enrutados mas 1 compartido).
- Mecanismo Engram para memoria/recuperacion asociativa, servido desde shards en host.
- Soporte de cuantizacion especifica Tensix (Strata S3_K, S2_K, S15_5TRIT) con rotacion FWHT.
- Despliegue gestionado con `tt-model` (pull, serve, check, stop) a traves de tt-model-manager.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos MoE frontera sobre hardware Tenstorrent Blackhole: permite medir el modelo base sobre P300x2 con metricas reproducibles (TTFT, tokens por segundo) antes de decidir una inversion en ese hardware.
- Investigacion en cuantizacion de baja precision para aceleradores no-GPU: el paquete ofrece pesos preempaquetados en Strata MCKP con rotacion FWHT G=128, utiles para comparar S3_K, S2_K y S15_5TRIT frente a formatos GPU (INT4, FP8).
- Pruebas de integracion de stacks de inferencia alternativos: valida la cadena ttnn, tensix-runner, tensix-kernels y tt-model-manager en un caso real de 763.000 millones de parametros.
- Servicio interno de un solo usuario para generacion de texto en contexto corto: con `max_num_seqs: 1` y 2.048 tokens, sirve para tareas batch o interactivas individuales donde no se requiere concurrencia.
- Banco de pruebas para paralelismo TP4+EP4: el reparto de 31,55 GiB por chip y la carga por mmap de los shards Engram sirven como referencia para disenar despliegues similares en anillos 1x4.
- Docencia y demostracion de inferencia MoE en silicio dedicado: reproduce con comandos concretos (`tt-model pull`, `serve`, `check`) un caso completo con pesos de cientos de gigabytes.

## Benchmarks y rendimiento

Metricas de rendimiento publicadas por el autor en TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 180 W por chip, 256 GB DDR5 en host), batch 1, decodificacion plana (MTP desactivado), ttnn 0.83.0:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Generacion (tg) | Consumo | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 8,50 s | 60,2 tok/s | 2,52 tok/s | 147,7 W | 68,04 | TP4+EP4 Strata MCKP (31,55 GiB/chip) + Engram por mmap en host |

Comprobaciones greedy: 7/7 correctas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (2x P300C), 128 GB de GDDR6 en total.
- Memoria del host: 256 GB de RAM o almacenamiento NVMe con mmap para los shards Engram (~203 GB).
- Version de driver: TT-KMD >= 2.11; Linux x86_64.
- Descarga inicial: ~132 GB del store cuantizado Strata desde Xylolabs/DeepSeek-V4.1-Flash-1214-Strata mas ~203 GB de los shards Engram (model-00047/00048), salvo que se indiquen `--store` y `--engram-dir`.
- No cabe en GPU de consumo: el paquete esta atado a Blackhole y al stack ttnn; no se documenta ruta de ejecucion en CUDA, llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`, sobre tt-model-manager.
- Rendimiento medido: TTFT de 8,50 s para ISL 512, 60,2 tok/s de prefill y 2,52 tok/s de generacion con batch 1; 147,7 W de consumo total y 68,04 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata-tt-model | 763B MoE | 2.048 por defecto | 4x Blackhole P300C (1x4) | MIT (pesos) / Apache-2.0 (scripts) | 2,52 tok/s, 60,2 tok/s prefill, batch 1 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | 763B MoE | No disponible | GPU (no especificado en la informacion) | MIT | No disponible en la informacion |
| Xylolabs/DeepSeek-V4.1-Flash-1214-Strata | 763B MoE | No disponible | Store de pesos cuantizados Strata | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes en el mismo tamano o sobre el mismo hardware.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4 para TP4+EP4; no hay soporte documentado para configuraciones menores ni en GPU.
- Texto unicamente y un solo usuario (`max_num_seqs: 1`); no apto para cargas concurrentes.
- Contexto por defecto de 2.048 tokens, muy limitado frente a modelos frontera tipicos.
- La primera ejecucion exige descargar ~132 GB de pesos Strata y ~203 GB de shards Engram, con requisito de 256 GB de RAM o NVMe con mmap.
- Rendimiento bajo: 2,52 tok/s en generacion y 8,50 s de TTFT para prompts de 512 tokens; no sirve para uso interactivo exigente.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible, aunque son inherentes al modelo base.
- Idiomas soportados no documentados; la calidad multilingue no puede verificarse.
- La licencia MIT cubre los pesos heredados del modelo base; los scripts y la configuracion son Apache-2.0 (`Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.`). Hay que verificar la licencia del modelo base antes de uso comercial.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Paquete recien publicado (0 descargas, 0 likes en la informacion disponible) y dependiente de commits fijados de tt-strata, tensix-runner y tensix-kernels, con SFPI 7.96.0 y ttnn 0.83.0; la reproduccion en el tiempo depende de esas versiones.
- Las comprobaciones greedy (7/7) son una validacion minima de correccion, no un benchmark de calidad.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Store de pesos Strata: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- Repositorio tt-strata (commit fijado): https://github.com/XylolabsInc/tt-strata/tree/c1c0f961ad5f9cc266cb9430ef7bdef561a1e443
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repositorio del paquete): no disponible como URL directa en la informacion proporcionada.
