# Xylolabs/gemma-4-31B-it-tt-model

## Resumen

`Xylolabs/gemma-4-31B-it-tt-model` es un bundle de despliegue, distribuido por Xylolabs, que permite ejecutar el modelo `google/gemma-4-31B-it` (un transformer denso de 31.000 millones de parametros) sobre hardware Tenstorrent Blackhole `P300`, es decir, dos chips Blackhole en una sola placa configurados en paralelo tensorial (TP2). No es un modelo nuevo: es un paquete de scripts, kernels y configuracion de servidor que expone el modelo cuantizado en BFP4 a traves de un servidor HTTP compatible con la API de OpenAI.

El repositorio pesa poco porque no almacena copias de los pesos: estos se cargan directamente desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (revision `859d39e1e8f8`). La pila se apoya en `tensix-runner`, `tensix-kernels`, `ttnn==0.83.0`, `tt-model-manager` y `vllm`, con una cuantizacion BFP4 denominada `bfp4-mlp-packed`.

Su relevancia es de nicho pero concreta: ofrece una via reproducible para servir un modelo de 31B en aceleradores Tenstorrent con un rendimiento medido de 1.021,8 tok/s en prefill y 26,96 tok/s por usuario en decodificacion (ISL 512, OSL 128, batch 1). Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-31B-it`), cuantizado en BFP4 (`bfp4-mlp-packed`) para Tenstorrent Blackhole |
| Parametros totales | 31.000 millones (segun el identificador del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle |
| Tipos de cuantizacion | BFP4 (`bfp4-mlp-packed`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos bajo la licencia upstream, tambien Apache-2.0 |
| Formato de pesos | Pesos remotos cargados desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix`; no se almacenan copias en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente, `google/gemma-4-31B-it`, es un transformer denso de la familia Gemma 4 con 31.000 millones de parametros en su variante instruida (sufijo `-it`). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion especifica de este repositorio es la capa de despliegue: cuantizacion BFP4 generada con la herramienta `tensix-bfp-gptq` de Xylolabs, ejecucion en dos chips Blackhole mediante paralelismo tensorial (TP2) con decodificacion "traced" por defecto y modo eager/traced combinado (se reporta 32/32 en modo eager-vs-traced). El bundle fija los commits de `tensix-runner` y `tensix-kernels` en `install.sh` y provisiona SFPI 7.96.0 de forma automatica dentro del entorno virtual del bundle si la cadena de herramientas del host no coincide. El servidor HTTP resultante es compatible con OpenAI y se sirve sobre `ttnn==0.83.0`.

## Capacidades

- Generacion de texto en modo conversacional (modelo instruido, `-it`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 31B; no se detallan capacidades adicionales en la documentacion del bundle.
- Soporte de tool calling: el propio README incluye una comprobacion especifica (`tt-model check --tools`), lo que indica que el bundle expone function calling.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y frameworks que ya hablan ese protocolo.
- Modo texto unicamente: la torre de vision del modelo base no esta habilitada en Blackhole en este bundle.
- Decodificacion codiciosa (greedy) activada por defecto en dispositivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto autoalojado en hardware Tenstorrent: el bundle arranca un servidor compatible con OpenAI (`tt-model serve ... --port 20000`) que puede consumirse desde cualquier cliente que use el esquema de la API de OpenAI, sin depender de GPUs NVIDIA.
- Evaluacion de rendimiento en aceleradores Blackhole: con metricas ya publicadas (TTFT de 502,1 ms, prefill de 1.021,8 tok/s y decodificacion de 26,96 tok/s por usuario con ISL 512 y OSL 128) sirve como referencia reproducible para comparar configuraciones de BFP4 y TP2.
- Asistentes de codigo para un unico usuario: el soporte de tool calling (`tt-model check --tools`) y la ventana de 4.352 tokens permiten integrarlo en flujos de asistencia a la programacion de uso individual.
- Laboratorio de investigacion sobre cuantizacion de baja precision: al ser un pipeline GPTQ hacia BFP4 (`tensix-bfp-gptq`), el repositorio es un punto de partida para estudiar la perdida de calidad en modelos de 31B cuantizados a 4 bits en formato de bloque.
- Inferencia en entornos con restricciones de suministro de GPU: para equipos que ya disponen de una placa P300 (TT-QuietBox 2) y quieren aprovecharla con un modelo de 31B sin adquirir GPUs adicionales.
- Pruebas de integracion continua de la pila Tenstorrent: los comandos `pull`, `serve`, `check` y `stop` de `tt-model` se prestan a automatizar pruebas de humo de versiones de `ttnn` y de los kernels fijados por commit.
- Prototipado de agentes de un solo paso: aunque el servicio limita la concurrencia a un usuario (`max_num_seqs: 1`), es suficiente para validar bucles de agente con llamadas a herramientas antes de escalar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento del propio bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300 | 512 | 128 | 1 | 502,1 | 1.021,8 | 26,96 | No disponible | No disponible | TP2 en 2 chips, `bfp4-mlp-packed`, 32/32 eager-vs-traced |

Medido en una placa Blackhole p300c (2 chips, TT-QuietBox 2), batch 1, decodificacion traced simple (MTP desactivado), `ttnn` 0.83.0 de serie.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en memoria de dos chips Tenstorrent Blackhole, no en VRAM de GPU.
- Hardware obligatorio: una placa Tenstorrent Blackhole `P300` con 2 chips (paralelismo tensorial 1x2), sistema Linux x86_64 y controlador TT-KMD >= 2.11. SFPI 7.96.0 se instala automaticamente en el entorno del bundle si la cadena de herramientas del host difiere.
- GPU consumer: no es compatible; el bundle no esta pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: `tt-model` (Tenstorrent `tt-model-manager`) con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`; el servidor expone una API HTTP compatible con OpenAI sobre `vllm` y `ttnn==0.83.0`.
- Latencia y throughput medidos: TTFT de 502,1 ms y 26,96 tok/s por usuario con ISL 512 y OSL 128 en batch 1; prefill de 1.021,8 tok/s.
- Concurrencia: `max_num_seqs: 1`, es decir, un solo usuario simultaneo.
- Consumo y energia: no disponibles (las columnas de potencia y energia de la tabla de rendimiento aparecen vacias).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de calidad de este modelo ni de alternativas comparables, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, la referencia mas directa es el modelo base sin cuantizar:

| Aspecto | `Xylolabs/gemma-4-31B-it-tt-model` | `google/gemma-4-31B-it` (base) | Otras alternativas |
|---|---|---|---|
| Parametros | 31B (denso) | 31B (denso) | No disponible |
| Cuantizacion | BFP4 (`bfp4-mlp-packed`) | Pesos originales | No disponible |
| Contexto | 4.352 tokens en el bundle | No disponible | No disponible |
| Hardware objetivo | 2 chips Tenstorrent Blackhole P300 | GPU convencional | No disponible |
| Vision | No habilitada | Disponible en el modelo base (torre de vision) | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Disponibilidad | Repositorio de despliegue con 60 descargas y 0 likes | Modelo upstream | No disponible |

## Limitaciones y advertencias

- Requiere exactamente 2 chips Blackhole en una placa P300 (paralelismo tensorial 1x2); no funciona en otras configuraciones de hardware Tenstorrent ni en GPU.
- Solo texto: la torre de vision del modelo base no esta habilitada en Blackhole en este bundle.
- Servicio monousuario (`max_num_seqs: 1`) con contexto por defecto de 4.352 tokens, muy por debajo de las ventanas habituales de modelos de 31B; conviene revisar si el contexto puede ampliarse antes de usarlo en tareas de documento largo.
- Decodificacion codiciosa por defecto y MTP desactivado en las mediciones publicadas; el rendimiento con tecnicas de decodificacion especulativa no se reporta.
- Dependencias estrictas: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0` y commits fijados de `tensix-runner` y `tensix-kernels`; actualizar cualquiera de ellas puede romper la compatibilidad.
- La cuantizacion BFP4 puede degradar la calidad frente a los pesos originales; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Gemma 4 31B.
- Idiomas soportados no documentados en el repositorio.
- Restricciones de licencia: los scripts y el codigo del servidor son Apache-2.0 y los pesos tambien, segun el README; no obstante, conviene verificar los terminos de uso de Gemma 4 en el repositorio upstream antes de un despliegue comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio no contiene los pesos; depende de la disponibilidad de `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` en la revision `859d39e1e8f8`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tt-model/
- Tenstorrent `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
