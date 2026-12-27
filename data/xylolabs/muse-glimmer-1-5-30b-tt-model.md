# Xylolabs/Muse-Glimmer-1.5-30B-tt-model

## Resumen

Muse-Glimmer-1.5-30B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de 30.000 millones de parametros meta-models/Muse-Glimmer-1.5-30B sobre un chip Tenstorrent Blackhole (familia P150/P300) mediante el runtime tensix-runner y los kernels tensix-kernels sobre ttnn 0.83.0. No es un modelo entrenado desde cero: es un artefacto de inferencia que expone un servidor HTTP compatible con la API de OpenAI para generacion de texto.

Su relevancia radica en que demuestra la ejecucion de un modelo de 30B en aceleradores Tenstorrent con cuantizacion bfp4 (formato de bloque de 4 bits empaquetado), reduciendo el peso de los pesos a 23,41 GB y permitiendo el despliegue en una sola tarjeta Blackhole de 32 GB de GDDR6. El paquete se distribuye bajo licencia Apache-2.0 y esta orientado a estaciones de trabajo x86_64 con Linux y el driver TT-KMD 2.11 o superior.

La informacion disponible no detalla la arquitectura interna, el contexto nativo ni los parametros activos del modelo base; las especificaciones que figuran a continuacion son las declaradas en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer no descrito en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo y el base model) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (max_num_seqs: 1) |
| Tipos de cuantizacion | bfp4-packed (formato de bloque de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (carpeta bfp4-packed/, 23,41 GB); sin indicacion de safetensors ni GGUF |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Runtime | tensix-runner + tensix-kernels sobre ttnn==0.83.0, servidor HTTP compatible con OpenAI |
| Hardware objetivo | Tenstorrent Blackhole P150/P300 (1 chip = 32 GB GDDR6) |
| Sistema operativo | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna, el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO. El artefacto publica un modelo base identificado como meta-models/Muse-Glimmer-1.5-30B y lo empaqueta para su ejecucion en hardware Tenstorrent.

La innovacion tecnica destacable del bundle es la cuantizacion bfp4-packed, que reduce el peso a 23,41 GB y permite cargar el modelo en un unico chip Blackhole de 32 GB. La ejecucion se realiza con tensix-runner y tensix-kernels sobre ttnn 0.83.0, con un servidor HTTP compatible con OpenAI y soporte de decodificacion simple (sin MTP, multi-token prediction). El primer arranque compila los kernels TT-NN; el segundo arranque medido en 4 nucleos de un Ryzen 9 9950X tardo 168 segundos.

## Capacidades

- Generacion de texto en modo servidor compatible con la API de OpenAI.
- Soporte de tool calling basicamente confirmado por el comando `tt-model check --tools` y por el changelog (resultados de herramientas en el formato propio del modelo, etiquetas think conservadas en las respuestas).
- Capacidad de razonamiento con etiquetas think segun el changelog del bundle.
- Servicio en modo mono usuario (max_num_seqs: 1) con contexto por defecto de 4.224 tokens.
- Entradas de solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Multilingue: no disponible.

## Casos de uso

- Prototipado local de un LLM de 30B sobre hardware Tenstorrent: el bundle permite levantar un servidor compatible con OpenAI en una estacion Blackhole P150 sin pasar por CUDA, usando `tt-model pull --with-weights` y `tt-model serve`.
- Integracion de agentes de codigo en pipelines internos: la API HTTP compatible con OpenAI permite conectar el modelo a frameworks que esperan clientes estilo OpenAI; el soporte de tool calling y las etiquetas think resultan adecuados para flujos multi-paso.
- Evaluacion de cuantizacion bfp4 en produccion: util para medir trade-off de calidad frente a peso (23,41 GB) y throughput de generacion en un chip por token.
- Pruebas de concepto de inferencia en infraestructura de bajo consumo: el perfil p300c usa 180 W TDP y 82,3 W en el perfil p150 con un solo chip, lo que encaja en entornos con restricciones termicas.
- Generacion de respuestas en entornos de un solo usuario con contexto moderado (hasta 4.224 tokens): chat asistente en cuadernos tecnicos o herramientas internas con trafico bajo.
- Banco de pruebas comparativo entre configuraciones de hardware (p150, p300, p300x2): las metricas TTFT, pp y tg publicadas en la model card permiten dimensionar despliegues de 1, 2 y 4 chips.
- Validacion rapida de prompts y herramientas mediante `tt-model check` y `tt-model check --tools`, como smoke tests tras actualizar los kernels o el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. La model card publica metricas de rendimiento de inferencia por configuracion de hardware:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 417,0 | 1.227,9 | 24,84 | 82,3 | 3,273 | 1 chip bfp4-packed (d4096: 23,98) |
| p300 | 512 | 128 | 1 | 285,9 | 1.790,8 | 40,79 | 164,5 | 3,855 | 2 chips bfp4-packed (d4096: 40,03) |
| p300x2 | 512 | 128 | 1 | 236,6 | 2.164,0 | 50,99 | 277,3 | 5,038 | 4 chips bfp4-packed (d4096: 49,87) |

Medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware

- VRAM: los pesos bfp4-packed ocupan 23,41 GB; el perfil minimo es un chip Blackhole de 32 GB GDDR6 (P150).
- GPUs / aceleradores recomendados: Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips, TT-QuietBox 2).
- No es compatible con GPUs de consumo CUDA: no se documenta soporte para RTX 4090 ni similares en esta informacion.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisionado por el instalador si falta), ttnn 0.83.0.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: consulte la tabla de rendimiento; p150 alcanza 24,84 tok/s en generacion con TTFT de 417 ms para ISL 512 y OSL 128; p300x2 llega a 50,99 tok/s.
- Arranque: la primera ejecucion compila kernels TT-NN; la segunda tardo 168 segundos en 4 nucleos de Ryzen 9 9950X.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La tabla recoge unicamente las configuraciones del mismo bundle para referencia.

| Configuracion | Chips | Peso | Contexto por defecto | tg (tok/s) | Potencia (W) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| p150 | 1 | 23,41 GB bfp4-packed | 4.224 tokens | 24,84 | 82,3 | Apache-2.0 |
| p300 | 2 | 23,41 GB bfp4-packed | 4.224 tokens | 40,79 | 164,5 | Apache-2.0 |
| p300x2 | 4 | 23,41 GB bfp4-packed | 4.224 tokens | 50,99 | 277,3 | Apache-2.0 |

## Limitaciones y advertencias

- El bundle es solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Servicio mono usuario (max_num_seqs: 1) con contexto por defecto de 4.224 tokens; no apto para cargas concurrentes.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no es portable a GPUs CUDA.
- El primer arranque compila kernels TT-NN; el segundo tardo 168 segundos, lo que penaliza el arranque en frio.
- La informacion disponible no incluye datos sobre sesgos, idiomas soportados ni calidad en benchmarks; la evaluacion de estos aspectos queda pendiente.
- Riesgo de alucinacion: no se documenta; en un modelo de 30B con contexto de 4.224 tokens conviene validar respuestas en produccion.
- Licencia Apache-2.0 para scripts del bundle y pesos upstream; uso comercial permitido segun la licencia, aunque la atribucion y las marcas de Tenstorrent (Tensix, Blackhole, Wormhole) no implican afiliacion ni respaldo.
- Proyecto comunitario independiente; no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec18c8771b07a777f6eed475416c699d7211c029
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
