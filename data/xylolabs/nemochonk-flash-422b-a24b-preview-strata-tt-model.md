# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` sobre aceleradores Tenstorrent Blackhole. No se trata de un nuevo modelo de lenguaje, sino de una configuracion de inferencia (scripts, configuracion y kernels) que adapta un MoE de 422.000 millones de parametros totales y 24.000 millones activos al hardware Blackhole P300x2 mediante paralelismo tensorial y de expertos (TP4+EP4) sobre un anillo de cuatro chips.

El modelo base es un transformer de mezcla de expertos con 52 bloques, orientado a generacion de texto. La propuesta de Xylolabs es relevante porque demuestra la portabilidad de un MoE de gran escala a un stack de inferencia no convencional (ttnn 0.83.0, tt-strata, tensix-runner y tensix-kernels), con metricas de rendimiento publicadas y un flujo de despliegue gestionado con `tt-model`.

El repositorio no almacena pesos: los carga desde el repositorio upstream de Mistral. La licencia de los pesos es la Mistral 5 Ecosystem Open-Weight License, mientras que los scripts y la configuracion del bundle se publican bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 52 bloques, EP4 Strata |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | MXFP4 en la referencia nativa del modelo base; el bundle usa un store EP4 Strata empaquetado (no se detallan mas formatos) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (pesos); Apache-2.0 (scripts y configuracion del bundle) |
| Formato de pesos | No almacenados en el repositorio; carga desde el upstream `mistralai/NemoChonk-Flash-422B-A24B-Preview` (commit `9f04c09b0444`). Store local EP4 Strata de ~138 GiB en NVMe |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 52 bloques, 422B parametros totales y 24B activos por token. El bundle de Xylolabs no reentrena el modelo: lo adapta a ejecucion distribuida en cuatro chips Blackhole mediante paralelismo tensorial 4 (TP4) y paralelismo de expertos 4 (EP4), usando un store EP4 Strata empaquetado en disco local. El stack de ejecucion se apoya en `ttnn==0.83.0`, `tt-strata`, `tensix-runner` y `tensix-kernels`, con decodificacion trazada simple y MTP desactivado en las mediciones publicadas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo base. Tampoco se documentan innovaciones de arquitectura mas alla de la condicion MoE y del esquema de despliegue TP4+EP4.

## Capacidades

- Generacion de texto en modo single-user (`max_num_seqs: 1`).
- Razonamiento y generacion autoregresiva con contexto de 4.224 tokens.
- Inferencia sobre hardware Tenstorrent Blackhole mediante el stack ttnn.
- Servicio compatible con la API OpenAI: la model card indica que pasan 10/10 comprobaciones en vivo de OpenAI.
- Gestion del ciclo de vida con `tt-model` (pull, serve, check, stop).
- No se documentan capacidades de vision, audio, tool calling, agentes, modo thinking ni multilingues especificas.

## Casos de uso

- Evaluacion de portabilidad de modelos MoE grandes a aceleradores Tenstorrent: el bundle permite medir TTFT, throughput y consumo energetico de un MoE de 422B en Blackhole sin reescribir el modelo, comparando con la referencia MXFP4.
- Investigacion en inferencia distribuida TP4+EP4: sirve como caso practico para estudiar particionado de expertos y comunicacion en anillo 1x4 con `tt-strata`.
- Benchmarking energetico por token: las metricas publicadas (176,6 W y 15,04 J/token en el perfil p300x2) permiten comparar eficiencia frente a GPUs en cargas de decodificacion batch 1.
- Validacion de calidad de cuantizacion: el bundle reporta KL media de 0,570260, top-1 72,71% y top-5 93,14% frente a la referencia MXFP4, util para estudiar degradacion por empaquetado EP4.
- Pruebas de integracion con la API OpenAI: al pasar 10/10 checks en vivo, el endpoint sirve para validar clientes y pipelines existentes antes de migrar a hardware Tenstorrent.
- Prototipado interno de asistentes de texto de un solo usuario: con contexto de 4.224 tokens y `max_num_seqs: 1`, encaja en demos controladas y entornos de laboratorio, no en produccion multiusuario.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 3,40 s | 150,47 tok/s | 11,74 tok/s | 176,6 W | 15,04 | 4 chips TP4+EP4 d0 (d4096: 10,24 tok/s, 175,5 W; 31,40 GiB/chip) |

Calidad frente a la referencia nativa MXFP4: KL media en 3 textos de 0,570260, top-1 del 72,71% y top-5 del 93,14%. Las pruebas en vivo de la API OpenAI pasan 10/10. Las mediciones se realizaron en TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4 FABRIC_1D_RING, 180 W TDP por chip), batch 1, decodificacion trazada simple con MTP desactivado, ttnn 0.83.0 y muestreo hwmon a 4 Hz sumando los cuatro chips.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6 en total; 31,40 GiB por chip en el perfil medido).
- Sistema operativo: Linux x86_64 con TT-KMD >= 2.11.
- Almacenamiento: ~138 GiB en NVMe para el store EP4 Strata en el primer arranque, salvo que se pase `--store`.
- Toolchain: SFPI 7.96.0 (el `install.sh` lo aprovisiona en el venv si la version del host difiere).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`, con `tt-model-manager` de Tenstorrent.
- Tiempo de carga del servidor: ~94 s una vez empaquetado el store.
- No cabe en GPU consumer ni en GPUs NVIDIA/AMD: el bundle esta ligado a Blackhole y al stack ttnn.
- Throughput medido: 150,47 tok/s de prefill y 11,74 tok/s de generacion en el perfil p300x2 con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model (este bundle) | 422B totales / 24B activos | 4.224 tokens | 11,74 tok/s tg, 150,47 tok/s pp, 176,6 W (p300x2) | Mistral 5 Ecosystem Open-Weight (pesos) + Apache-2.0 (bundle) | Hugging Face, requiere 4 Blackhole |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | referencia MXFP4 usada para KL/top-1/top-5 | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no hay ruta de ejecucion en GPU.
- Primer arranque con ~138 GiB de store EP4 Strata en NVMe y ~94 s de carga del servidor.
- Solo texto, un unico usuario (`max_num_seqs: 1`) y contexto de 4.224 tokens: no apto para cargas multiusuario ni conversaciones largas.
- Puerto experimental en preview: no se han ejecutado suites completas de tareas downstream.
- La licencia de los pesos (Mistral 5 Ecosystem Open-Weight License) impone condiciones propias para uso comercial; los scripts del bundle son Apache-2.0. Hay que revisar `LICENSE` del upstream antes de produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni alucinacion en la informacion disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/fa7e5ac6d2ea6312cd3eb28f6cdc17524dc7c38f
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en el repositorio del bundle (no se proporciona URL directa)
