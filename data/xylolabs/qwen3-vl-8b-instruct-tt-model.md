# Xylolabs/Qwen3-VL-8B-Instruct-tt-model

## Resumen

`Xylolabs/Qwen3-VL-8B-Instruct-tt-model` es un paquete de despliegue ("bundle") que permite ejecutar el modelo `Qwen/Qwen3-VL-8B-Instruct` sobre hardware Tenstorrent Blackhole, concretamente una unidad `P150` (un chip Blackhole con 32 GB de GDDR6). No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia que combina scripts de servicio, kernel y pesos cuantizados en formato `bfp4-packed` (8,32 GB) para exponer el modelo mediante un servidor HTTP compatible con la API de OpenAI.

El paquete lo publica Xylolabs y se apoya en `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, junto con el gestor `tt-model` de Tenstorrent. Su relevancia radica en que demuestra la ejecución de un modelo multimodal de 8B en aceleradores Tenstorrent con cuantización de baja precisión (BFP4), ofreciendo métricas de rendimiento y consumo energético en perfiles de 1, 2 y 4 chips.

La ficha describe el bundle tal como se publica: el modelo base es Qwen3-VL-8B-Instruct, pero el endpoint HTTP de este paquete sirve únicamente texto, con un contexto por defecto de 4.224 tokens y servicio monousuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-8B-Instruct; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto (limitacion del bundle) |
| Tipos de cuantizacion | BFP4 (`bfp4-packed`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Apache-2.0, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | `bfp4-packed` (8,32 GB), cargados desde `Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix` (revision `f985ec5ea9a2`) |

## Arquitectura y entrenamiento

El bundle no incluye entrenamiento propio: reutiliza los pesos de `Qwen/Qwen3-VL-8B-Instruct`, un modelo de 8.000 millones de parametros de la familia Qwen3-VL. La informacion proporcionada no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento), por lo que esos datos deben consultarse en la model card de Qwen.

La innovacion tecnica del paquete es la ruta de ejecucion en hardware Tenstorrent: los pesos se almacenan en formato `bfp4-packed`, se cargan mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, y se sirven a traves de un servidor HTTP compatible con OpenAI. El primer arranque compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`. El despliegue requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6), TT-KMD >= 2.11 y el gestor `tt-model`.

## Capacidades

- Generacion de texto en un endpoint HTTP compatible con OpenAI (`text-generation`).
- Soporte de tool calling: el quickstart incluye la comprobacion `tt-model check --tools`.
- El modelo base Qwen3-VL-8B-Instruct es multimodal (vision y audio), pero este bundle no enruta entradas de imagen ni audio por el endpoint HTTP: el servicio es solo texto.
- Servicio monousuario (`max_num_seqs: 1`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Ejecucion en configuraciones de 1, 2 y 4 chips Blackhole (perfiles `p150`, `p300`, `p300x2`).

## Casos de uso

- Servicio de generacion de texto en local sobre hardware Tenstorrent: el bundle expone un endpoint compatible con OpenAI en el puerto 20000, lo que permite sustituir clientes que ya hablan la API de OpenAI sin cambiar el codigo de aplicacion.
- Integracion con tool calling en pipelines internos: la comprobacion `tt-model check --tools` confirma el soporte de llamadas a funciones, util para asistentes que consultan APIs o bases de datos.
- Evaluacion de rendimiento y eficiencia energetica en Blackhole: las tablas de TTFT, throughput y vatios por token permiten dimensionar despliegues de 1, 2 o 4 chips segun el presupuesto de latencia y potencia.
- Prototipado de asistentes conversacionales de un solo usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto, encaja en demos y entornos de desarrollo donde no se requiere concurrencia.
- Despliegue en entornos con requisitos de soberania o hardware no NVIDIA: al ejecutarse sobre TT-QuietBox 2 con Linux x86_64, sirve para validar cargas de trabajo de IA generativa en aceleradores Tenstorrent.
- Banco de pruebas para cuantizacion BFP4: permite medir la calidad y la velocidad de la cuantizacion `bfp4-packed` frente a los pesos originales del modelo base.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c / TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, `ttnn 0.83.0`, telemetria hwmon a 4 Hz; ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | d4096 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 129,0 | 3.970,4 | 64,04 | 83,7 | 1,261 | 56,97 |
| p300 | 2 | 92,6 | 5.529,5 | 87,09 | 131,6 | 1,450 | 76,26 |
| p300x2 | 4 | 67,8 | 7.547,1 | 106,02 | 223,8 | 1,942 | 94,78 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: un chip Tenstorrent Blackhole `P150` con 32 GB de GDDR6; los pesos `bfp4-packed` ocupan 8,32 GB.
- GPU/acelerador recomendado: Blackhole `P150` (1 chip); escalable a `p300` (2 chips) y `p300x2` (4 chips) en TT-QuietBox 2.
- No cabe en GPU consumer NVIDIA: el bundle depende de `ttnn` y de los kernels Tensix, no de CUDA.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager`; `install.sh` instala SFPI `7.96.0` en el entorno virtual del bundle si es necesario.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 67,8 a 129,0 ms y generacion de 64,04 a 106,02 tok/s segun el numero de chips (ver tabla de benchmarks).
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-tt-model | 8B | 4.224 tokens (bundle) | Tenstorrent Blackhole | Apache-2.0 | Solo texto en el endpoint; BFP4 |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en la informacion | GPU convencional | Apache-2.0 | Modelo base multimodal original |
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | No disponible | Tenstorrent Blackhole | Apache-2.0 | Repositorio de pesos `bfp4-packed` |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo base frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El endpoint HTTP sirve solo texto: las entradas de imagen y audio del modelo base no estan enrutadas.
- Servicio monousuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, insuficiente para cargas con documentos largos.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, con el coste de latencia asociado.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no es portable a GPU NVIDIA ni a Apple Silicon.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; deben evaluarse en el modelo base.
- Licencia Apache-2.0 en scripts, servidor y pesos (upstream), lo que permite uso comercial con las obligaciones de atribucion de la licencia.
- El paquete registra 0 descargas y 0 likes en Hugging Face, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
