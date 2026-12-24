# Xylolabs/Qwen2.5-14B-Instruct-tt-model

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-tt-model es un paquete de despliegue y distribucion que permite ejecutar el modelo Qwen2.5-14B-Instruct de Alibaba sobre aceleradores Tenstorrent Blackhole (chip P150 y configuraciones multi-chip p300/p300x2) mediante el stack tensix-runner y tensix-kernels sobre TT-NN 0.83.0, expuesto como servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer denso de 14B parametros de la familia Qwen2.5, ajustado para instrucciones. La contribucion de este repositorio no es el entrenamiento del modelo, sino la cuantizacion en bfp8-packed y la integracion con tt-model-manager para descarga, arranque y verificacion del servicio en hardware Blackhole de Tenstorrent.

Es relevante porque documenta una via de inferencia alternativa a GPU (NVIDIA/AMD) para un modelo abierto de 14B con licencia Apache 2.0, con metricas de rendimiento publicadas en configuraciones de 1, 2 y 4 chips y un formato de pesos especifico de 17,16 GB. El proyecto es comunitario e independiente, sin afiliacion a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5/Qwen2) |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4224 tokens configurados en el servidor (`max_model_len = 4224`); el modelo base Qwen2.5 soporta contextos mayores segun su model card, no detallado aqui |
| Tipos de cuantizacion | bfp8-packed (formato de bloque en hardware Tenstorrent) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto), pesos bajo licencia Apache-2.0 del modelo base |
| Formato de pesos | bfp8-packed (17,16 GB, revision `ab1529390b41` del repo de pesos Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix) |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Runtime | ttnn==0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Interfaz | Servidor HTTP compatible con OpenAI |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14 000 millones de parametros desarrollado por Alibaba, entrenado con instrucciones y ajuste de alineacion. Este repositorio no reentrena el modelo: distribuye una version cuantizada en bfp8-packed y los scripts/kernels necesarios para ejecutarla sobre aceleradores Tenstorrent Blackhole usando TT-NN.

La innovacion tecnica del paquete es la compilacion de kernels TT-NN especificos para Tenstorrent: en el primer arranque se compilan kernels por longitud de prompt en la cache `.tt-cache`. El servidor expone un unico slot de secuencia (`max_num_seqs = 1`) y longitud maxima de modelo de 4224 tokens, orientado a inferencia de una peticion a la vez.

## Capacidades

- Generacion de texto en modo instruccion, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y resolucion de tareas de lenguaje natural.
- Generacion de codigo y soporte de matematicas segun las capacidades del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling / function calling, verificable con el comando `tt-model check --tools` documentado en el quickstart.
- Servidor HTTP compatible con la API de OpenAI para integracion con clientes existentes.
- Capacidades multilingues segun el modelo base; no se detallan idiomas concretos en la informacion disponible.
- Modo de inferencia en hardware Blackhole con cuantizacion bfp8-packed.

## Casos de uso

- Servicio de generacion de texto autoalojado en hardware Tenstorrent: desplegar el modelo en un Blackhole P150 o QuietBox 2 mediante `tt-model serve` y consumirlo por HTTP con clientes compatibles OpenAI.
- Pruebas de viabilidad de inferencia fuera de GPU: evaluar rendimiento de un modelo de 14B en Blackhole con metricas de TTFT, tokens por segundo y consumo energetico publicadas.
- Automatizacion de tool calling: usar el endpoint HTTP con function calling para orquestar acciones en aplicaciones internas, verificando previamente con `tt-model check --tools`.
- Asistente de codigo en entornos aislados: aprovechar el modelo Qwen2.5-14B-Instruct para generacion y revision de codigo en infraestructura propia con licencia Apache-2.0.
- Prototipado de agentes de un solo hilo: dado que el servidor limita a una secuencia concurrente, encaja en flujos secuenciales de razonamiento paso a paso sin paralelismo.
- Banco de pruebas para cadenas de cuantizacion bfp8: comparar divergencia KL y precision de respuestas frente al modelo base original usando los informes del repo de pesos.
- Demostraciones tecnicas de despliegue con tt-model-manager: automatizar pull, arranque, comprobacion y parada del servicio en scripts de CI o laboratorio.

## Benchmarks y rendimiento

Metricas de rendimiento del perfil publicadas por el autor (ISL 512, OSL 128, 1 usuario, QuietBox 2 con 4x Blackhole p300c a 180 W TDP, ttnn 0.83.0):

| Perfil | Chips | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 272,1 | 1881,5 | 22,55 | 70,3 | 2,996 | bfp8-packed; d4096: 21,73 tg |
| p300 | 2 | 841,4 | 608,5 | 32,91 | 126,6 | 3,770 | bfp8-packed; d4096: 30,23 tg |
| p300x2 | 4 | 138,0 | 3709,4 | 42,06 | 219,7 | 5,061 | bfp8-packed; d4096: 37,90 tg |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor remite al repo de pesos para datos de divergencia KL y precision de comprobacion de respuestas.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) / p300x2 (4 chips, QuietBox 2).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- SFPI 7.96.0, provisto por `install.sh` en el entorno virtual del bundle si es necesario.
- Memoria de pesos: 17,16 GB en formato bfp8-packed.
- No es compatible con GPU NVIDIA/AMD ni con consumer GPU; el despliegue se realiza exclusivamente sobre hardware Tenstorrent Blackhole.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) y servidor HTTP compatible OpenAI puerto 20000 por defecto.
- Latencia y throughput estimados segun los perfiles de la tabla anterior: entre 22,55 y 42,06 tokens/s de generacion segun numero de chips, con TTFT de 138 a 841 ms.
- Primera ejecucion: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, con latencia inicial adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-tt-model | 14B | 4224 configurados | Apache-2.0 | Blackhole P150 / p300 / p300x2 | TTFT 138-841 ms; tg 22,55-42,06 tok/s |
| Qwen/Qwen2.5-14B-Instruct (original) | 14B | Contexto nativo mayor; consultar model card | Apache-2.0 | GPU convencional (CUDA) | No disponible en esta informacion |
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (pesos) | 14B | Depende del runtime | Apache-2.0 | Blackhole | Informes de KL y accuracy remitidos aqui |

No se dispone de datos de modelos equivalentes en hardware Tenstorrent con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para cargas con usuarios simultaneos.
- Longitud maxima de modelo limitada a 4224 tokens en la configuracion publicada, muy inferior al contexto nativo del modelo base.
- Requiere hardware Tenstorrent Blackhole y TT-KMD >= 2.11; no funciona en GPU consumer.
- Primera ejecucion con compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia inicial.
- Repositorio comunitario independiente del autor, no afiliado ni respaldado por Tenstorrent Inc; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las capacidades multilingues y los sesgos del modelo base no se detallan en la informacion disponible; riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct.
- Licencia Apache-2.0 en scripts, manifiesto y pesos del modelo base; se recomienda revisar `LICENSE` y `NOTICE` del bundle.
- El rendimiento medido corresponde a ISL 512 / OSL 128 con un usuario; cargas con prompts u outputs mayores pueden degradar las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
