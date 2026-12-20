# Xylolabs/Muse-Glimmer-1.5-30B-tt-model

## Resumen

Muse-Glimmer-1.5-30B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto meta-models/Muse-Glimmer-1.5-30B sobre hardware Tenstorrent Blackhole, concretamente sobre una chip P150 de 32 GB de GDDR6. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptacion de inferencia: los pesos se cargan desde el repositorio Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix en formato bfp4-packed (23,41 GB) y se sirven mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El interes de esta ficha es practico: documenta como llevar un modelo de 30B a aceleradores Tenstorrent con cuantizacion bfp4 y medir su rendimiento real en configuraciones de una, dos y cuatro chips (P150, P300 y P300x2). Segun la model card, el paquete alcanza 24,84 tokens/s en un solo chip P150 con 417 ms de TTFT para ISL 512 y OSL 128, y escala hasta 50,99 tokens/s con cuatro chips, con un consumo de 277,3 W.

Es relevante ahora porque amplia el ecosistema de inferencia fuera de NVIDIA y porque el bundle incluye scripts de instalacion, gestion de pesos y servidor, con licencia Apache-2.0 tanto en scripts como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base meta-models/Muse-Glimmer-1.5-30B; el bundle no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens por defecto en el bundle (max_num_seqs: 1) |
| Tipos de cuantizacion | bfp4-packed (formato propietario de Tenstorrent/Xylolabs, 23,41 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn y Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed, cargados desde Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (commit bd0d058e21da) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Lo unico relevante desde el punto de vista tecnico es el stack de ejecucion del bundle: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos empaquetados en bfp4-packed y un servidor HTTP compatible con OpenAI. El bundle requiere Linux x86_64, una chip Tenstorrent Blackhole (P150, 32 GB GDDR6) y TT-KMD >= 2.11; install.sh provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

El rendimiento medido se realizo en Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificacion plana sin MTP, ttnn 0.83.0 y telemetria hwmon a 4 Hz). La primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que anade latencia inicial.

## Capacidades

- Generacion de texto en modo texto unicamente; las entradas de imagen y audio no se enrutan por el endpoint HTTP en este bundle.
- Soporte de tool calling, verificado mediante el comando `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes existentes.
- Gestion de pesos y ciclo de vida del modelo mediante tt-model (pull, serve, check, stop).
- No se documentan capacidades de razonamiento multi-paso, modo thinking, vision ni audio en este bundle.
- Capacidades multilingues no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en local sobre hardware Tenstorrent: el bundle expone un endpoint compatible con OpenAI que permite sustituir un backend GPU por una chip Blackhole P150 en entornos con restricciones de suministro de NVIDIA.
- Prototipado de aplicaciones con tool calling: el soporte verificado de herramientas permite conectar el modelo a funciones externas (APIs, bases de datos) en flujos de asistente.
- Evaluacion comparativa de aceleradores: las metricas de TTFT, tokens/s y vatios por token publicadas en la model card sirven para comparar P150, P300 y P300x2 frente a GPUs en tareas de decodificacion de batch 1.
- Despliegue en entornos de bajo consumo: con 82,3 W en P150 y 164,5 W en P300, el modelo es adecuado para estaciones de trabajo o laboratorios con presupuesto termico limitado.
- Investigacion en cuantizacion bfp4: el formato bfp4-packed de 23,41 GB para un modelo de 30B permite estudiar el impacto de la cuantizacion en calidad y latencia sobre hardware Tensix.
- Integracion en pipelines de CI para pruebas de regresion de inferencia: los comandos `tt-model check` y `tt-model check --tools` permiten validar el despliegue de forma automatizada.
- Servicio single-user de asistencia interna: con contexto de 4.224 tokens y max_num_seqs 1, encaja en aplicaciones de un solo usuario concurrente donde la simplicidad operativa prima sobre el throughput.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento del bundle (no benchmarks de calidad como MMLU o HumanEval, que no estan disponibles). Las mediciones se realizaron en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 417,0 | 1.227,9 | 24,84 | 82,3 | 3,273 | 1 chip bfp4-packed (d4096: 23,98) |
| p300 | 512 | 128 | 1 | 285,9 | 1.790,8 | 40,79 | 164,5 | 3,855 | 2 chips bfp4-packed (d4096: 40,03) |
| p300x2 | 512 | 128 | 1 | 236,6 | 2.164,0 | 50,99 | 277,3 | 5,038 | 4 chips bfp4-packed (d4096: 49,87) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el bundle usa GDDR6 de la chip Blackhole. Los pesos bfp4-packed ocupan 23,41 GB, por lo que encajan en los 32 GB GDDR6 de una P150.
- GPU recomendadas: ninguna GPU NVIDIA/AMD; el requisito es una chip Tenstorrent Blackhole. Perfiles soportados: P150 (1 chip), P300 (2 chips) y P300x2 (4 chips).
- No cabe en GPU consumer: el bundle no soporta CUDA ni ROCm; requiere TT-KMD >= 2.11 y Linux x86_64.
- Opciones de despliegue: tt-model (tt-model pull, serve, check, stop) con servidor HTTP compatible con OpenAI sobre ttnn 0.83.0; tensix-runner y tensix-kernels como componentes de ejecucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI como backends de este bundle, aunque la etiqueta vllm aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 417,0 ms (P150), 285,9 ms (P300) y 236,6 ms (P300x2) para ISL 512 y OSL 128; generacion de 24,84, 40,79 y 50,99 tokens/s respectivamente; consumo de 82,3, 164,5 y 277,3 W; 3,273, 3,855 y 5,038 J/tok.
- Nota operativa: la primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que incrementa la latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El bundle no publica benchmarks de calidad frente a otros modelos de 30B, y no se han encontrado en la model card alternativas equivalentes sobre hardware Tenstorrent. La comparativa mas cercana es interna, entre los tres perfiles de hardware del propio bundle (P150, P300 y P300x2), recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP en este bundle.
- Servicio single-user: max_num_seqs fijado a 1, sin soporte de batching concurrente.
- Contexto limitado: 4.224 tokens por defecto, inferior a los contextos habituales de modelos de 30B actuales.
- Requisitos de plataforma estrictos: Linux x86_64, una chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU convencionales.
- Latencia de arranque: la compilacion de kernels TT-NN por longitud de prompt en .tt-cache anade coste en el primer uso.
- Calidad no verificada: no hay benchmarks de calidad publicados para el modelo base ni para la version bfp4, por lo que el impacto de la cuantizacion en precision no esta documentado.
- Sesgos y alucinaciones: no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 en scripts y servidor, y apache-2.0 en los pesos segun la licencia upstream; se permite uso comercial, pero conviene revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- tensix-runner (commit eabf478): https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels (commit be7b4e2): https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets y referencia del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
