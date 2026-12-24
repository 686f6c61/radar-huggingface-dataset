# Xylolabs/Muse-Glimmer-1.5-30B-tt-model

## Resumen

Muse-Glimmer-1.5-30B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de texto meta-models/Muse-Glimmer-1.5-30B (30.000 millones de parametros) sobre hardware Tenstorrent Blackhole, concretamente una unica chip P150 o configuraciones multi-chip P300/P300x2. No es un modelo entrenado desde cero: es un fine-tune/packaging del modelo base de meta-models adaptado al stack tensix de Tenstorrent, con pesos cuantizados en formato bfp4-packed (block floating point de 4 bits) y servido mediante un servidor HTTP compatible con OpenAI.

La relevancia inmediata es de infraestructura: demuestra inferencia de un LLM de 30B en una chip Blackhole de 32 GB GDDR6 con un throughput de 24,84 tok/s y TTFT de 417 ms en modo single-user, y escala a 40,79 tok/s (2 chips) y 50,99 tok/s (4 chips). El bundle integra tt-model-manager, tensix-runner y tensix-kernels sobre ttnn 0.83.0, y se apoya en vLLM-compatible endpoints para el serving.

El modelo se distribuye bajo licencia Apache-2.0 (tanto scripts como pesos, que conservan la licencia upstream) y esta pensado exclusivamente para generacion de texto, con soporte de tool calling verificado mediante `tt-model check --tools`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; bundle sobre tensix/TT-NN) |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto (limite del bundle, `max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4-packed (block floating point 4-bit); pesos de 23,41 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (`bfp4-packed/`, commit `bd0d058e21da`, 23,41 GB), cargados desde Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle ejecuta el modelo base meta-models/Muse-Glimmer-1.5-30B sobre el stack de Tenstorrent: `tensix-runner` proporciona el runtime y el servidor HTTP compatible con OpenAI, mientras que `tensix-kernels` implementa los kernels especificos para la arquitectura Tensix. La ejecucion se apoya en `ttnn==0.83.0` y en el modelo de pesos cuantizados bfp4-packed, que reduce el footprint a 23,41 GB para caber en los 32 GB GDDR6 de una chip Blackhole.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones de arquitectura internas del modelo base (tipo transformer, MoE o hibrido). El bundle no aplica MTP (multi-token prediction) en la decodificacion por defecto: las cifras de rendimiento se midieron con "plain decode without MTP". La primera ejecucion compila los kernels TT-NN (9 minutos en 4 nucleos de Ryzen 9 9950X), y las siguientes arrancan en 168 segundos.

## Capacidades

- Generacion de texto autoregresiva en modo single-user (`max_num_seqs: 1`).
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Endpoint HTTP compatible con OpenAI, lo que permite integrarlo como backend en clientes y frameworks estandar.
- Servicio gestionado con `tt-model` (pull, serve, check, stop).
- Capacidades multimodales: el modelo base puede tenerlas, pero este bundle es text-only (las entradas de imagen y audio no se enrutan por el endpoint HTTP).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, agentes multi-paso o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado en hardware Tenstorrent: validar un LLM de 30B sobre una chip Blackhole P150 (32 GB) sin GPU NVIDIA, con un servidor compatible con OpenAI para pruebas de integracion.
- Inferencia on-premise en un TT-QuietBox 2 (P300c, 180 W TDP): servir un modelo de 30B con 40,79 tok/s en 2 chips, util en entornos que priorizan eficiencia energetica y bajo consumo.
- Evaluacion de cuantizacion bfp4: comparar la calidad de salida de los pesos bfp4-packed frente al modelo base en tareas de generacion de texto antes de desplegar.
- Asistente de generacion de codigo en un entorno controlado: con tool calling disponible, se puede usar como backend en pipelines internos acotados a 4.224 tokens de contexto.
- Chat interno de baja concurrencia: el limite `max_num_seqs: 1` y la ventana de 4.224 tokens encajan con asistencia documental de turnos cortos.
- Servidor de referencia para desarrolladores: integracion con clientes OpenAI-compatibles (SDKs de Python/JS) para benchmarking y validacion de prompts sobre arquitectura Tensix.
- Escalado a multi-chip (P300x2, 4 chips, 277,3 W): pruebas de rendimiento y comparativas de throughput (50,99 tok/s) para dimensionar despliegues en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de servicio en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 417,0 | 1.227,9 | 24,84 | 82,3 | 3,273 | 1 chip, bfp4-packed (d4096: 23,98) |
| p300 | 512 | 128 | 1 | 285,9 | 1.790,8 | 40,79 | 164,5 | 3,855 | 2 chips, bfp4-packed (d4096: 40,03) |
| p300x2 | 512 | 128 | 1 | 236,6 | 2.164,0 | 50,99 | 277,3 | 5,038 | 4 chips, bfp4-packed (d4096: 49,87) |

Notas sobre la tabla: `pp` es prefill throughput, `tg` es throughput de decodificacion (tokens/s), `d4096` indica decodificacion con contexto de 4.096 tokens.

## Requisitos de hardware

- Hardware obligatorio: una chip Tenstorrent Blackhole (32 GB GDDR6) como minimo; configuraciones documedadas P150 (1 chip), P300 (2 chips) y P300x2 (4 chips).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle), `tt-model-manager`, `tensix-runner` y `tensix-kernels` desde Xylolabs.
- VRAM / memoria de pesos: los pesos bfp4-packed ocupan 23,41 GB frente a 32 GB disponibles por chip.
- Consumo: 82,3 W en P150; 164,5 W en P300; 277,3 W en P300x2; 3,273-5,038 J/token.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en hardware NVIDIA: el bundle esta compilado exclusivamente para Blackhole.
- Opciones de despliegue: `tt-model pull Xylolabs/Muse-Glimmer-1.5-30B-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check ...`, `tt-model stop ...`. Endpoint HTTP compatible con OpenAI en el puerto 20000.
- Latencia y throughput: TTFT de 236,6-417,0 ms con ISL=512, OSL=128, usuario unico; prefill de 1.227,9-2.164,0 tok/s; decode de 24,84-50,99 tok/s.
- Tiempo de arranque: 9 minutos en la primera ejecucion (compilacion de kernels TT-NN en 4 nucleos de Ryzen 9 9950X); 168 segundos en lanzamientos posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-tt-model | 30B | 4.224 tokens (bundle) | Tenstorrent Blackhole (P150/P300/P300x2) | 24,84-50,99 tok/s decode | Apache-2.0 | HF + tt-model |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | multiples (modelo base) | no disponible | Apache-2.0 | HF |
| Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix | 30B | no disponible | Tenstorrent Blackhole (pesos) | no disponible | Apache-2.0 | HF |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes o de similar tamano que no aparezcan en la informacion proporcionada.

## Limitaciones y advertencias

- Servicio text-only: imagen y audio no estan soportados en el endpoint HTTP de este bundle.
- Concurrencia limitada a un usuario (`max_num_seqs: 1`) y contexto por defecto de solo 4.224 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere hardware Tenstorrent Blackhole especifico y Linux x86_64; no es portable a GPUs NVIDIA u otras plataformas sin trabajo adicional.
- Primera ejecucion muy lenta (9 minutos) por compilacion de kernels TT-NN; la segunda ejecucion tarda 168 segundos.
- Los datos de calidad del modelo base (benchmarks, sesgos, alucinaciones) no estan disponibles en esta ficha; el bundle no los aporta.
- Las cifras de rendimiento son de usuario unico y decodificacion sin MTP; bajo concurrencia o prompts mas largos el throughput puede caer.
- La licencia Apache-2.0 permite uso comercial de scripts y pesos, pero el modelo base puede tener terminos adicionales de meta-models no detallados aqui.
- Proyecto comunitario independiente: no esta afiliado, respaldado o patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; conviene validar en tareas de produccion antes de confiar en las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec18c8771b07a777f6eed475416c699d7211c029
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- Repositorio tensix-bfp-gptq (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
