# Xylolabs/Speed-2-Decider-tt-model

## Resumen

Speed-2-Decider-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto sKT-Ai-Labs/Speed-2-Decider sobre hardware Tenstorrent Blackhole, concretamente en un chip P150. No se trata de un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en formato bfp8-packed (0,94 GB) que se sirven mediante un servidor HTTP compatible con la API de OpenAI, apoyado en tensix-runner, tensix-kernels y ttnn 0.83.0.

El interes practico esta en que traslada un modelo de la familia Speed-2-Decider al ecosistema Tenstorrent, una alternativa de aceleracion no-GPU que esta ganando traccion en despliegues de inferencia de bajo consumo. El bundle reporta metricas concretas en un QuietBox 2 (4x Blackhole p300c, 180 W TDP): 60,8 ms de TTFT, 8.426,5 tokens/s de prefill y 645,21 tokens/s de generacion para un unico usuario con ISL 512 y OSL 128.

La model card es muy escueta en cuanto a arquitectura, parametros y datos de entrenamiento del modelo base; la informacion disponible se centra en el empaquetado, el rendimiento medido y las limitaciones del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de generacion de texto; el bundle no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8-packed (formato BFP8 propio del stack Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 0,94 GB); pesos alojados en Xylolabs/Speed-2-Decider-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base sKT-Ai-Labs/Speed-2-Decider, ni el numero de parametros, ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El bundle de Xylolabs se limita a empaquetar los pesos en formato bfp8-packed y a proporcionar el runtime para ejecutarlos en Tenstorrent Blackhole.

Lo que si se detalla es el stack de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con un servidor HTTP compatible con OpenAI. La cuantizacion bfp8-packed reduce el peso del checkpoint a 0,94 GB, lo que explica que quepa en un unico chip P150. El primer arranque compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`, un comportamiento habitual en este tipo de stacks y que introduce latencia inicial.

## Capacidades

- Generacion de texto en un servidor compatible con la API de OpenAI (`/v1/completions`, `/v1/chat/completions` presumiblemente, aunque la model card no lo detalla).
- Soporte de tool calling: la model card incluye el comando `tt-model check --tools`, lo que indica que el bundle valida el uso de herramientas.
- Capacidades multilingues: no disponible.
- Razonamiento, codigo, matematicas: no disponible (no hay informacion sobre evaluaciones de estas capacidades).
- Modo thinking, vision o audio: no disponible.
- Ejecucion en hardware Tenstorrent Blackhole P150 con `ttnn==0.83.0`.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el bundle permite servir el modelo en un chip Blackhole P150 sin GPU, util en entornos donde se busca un TDP bajo (180 W en el QuietBox 2) y una alternativa a CUDA.
- Integracion con clientes compatibles con OpenAI: al exponer un servidor HTTP con API compatible, permite conectar aplicaciones existentes que ya hablan con OpenAI sin cambiar el codigo cliente.
- Pruebas de tool calling en pipelines de agentes: el comando `tt-model check --tools` y el soporte de herramientas permiten validar flujos de function calling en un entorno de desarrollo local sobre Tenstorrent.
- Evaluacion comparativa de backends: util para equipos que quieren medir latencia y throughput de un modelo concreto en Tenstorrent frente a GPU, con metricas reportadas (TTFT 60,8 ms, 645,21 tokens/s de generacion).
- Prototipado de asistentes conversacionales de un solo usuario: el servidor esta limitado a `max_num_seqs = 1`, por lo que encaja en demos, entornos de desarrollo o asistentes personales, no en produccion multiusuario.
- Despliegue en entornos de borde o laboratorio con QuietBox 2: el bundle se ha medido en un QuietBox 2 con 4x Blackhole p300c, un formato de estacion de trabajo compacta.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento del servidor en hardware Tenstorrent:

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60,8 | 8.426,5 | 645,21 | 41,3 | 0,063 | 1-chip bfp8-packed (d4096: 577,58) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`). La model card remite a Xylolabs/Speed-2-Decider-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check, pero no se incluyen esos valores en la informacion disponible.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole P150 (Linux x86_64, TT-KMD >= 2.11). No se ejecuta en GPU.
- Peso del checkpoint cuantizado: 0,94 GB en bfp8-packed, lo que permite cargarlo en un unico chip P150.
- Entorno medido: QuietBox 2 con 4x Blackhole p300c, 180 W TDP.
- Software: `ttnn==0.83.0`, `tt-model` (tt-model-manager), SFPI 7.96.0 (provisto por `install.sh` si es necesario).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`. Servidor HTTP compatible con OpenAI.
- Latencia y throughput medidos: TTFT 60,8 ms, prefill 8.426,5 tokens/s, generacion 645,21 tokens/s con un usuario, ISL 512 y OSL 128.
- No cabe en GPU consumer: el runtime es especifico de Tenstorrent.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas. Como referencia estructural, el propio bundle apunta a su variante de pesos Xylolabs/Speed-2-Decider-Tenstorrent-Tensix, que comparte modelo base y stack de ejecucion.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea: `max_num_seqs = 1`, no apto para cargas concurrentes.
- Ventana de contexto limitada a 4224 tokens (`max_model_len = 4224`).
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia fuerte de hardware y software: requiere Blackhole P150, TT-KMD >= 2.11 y `ttnn==0.83.0`; no es portable a GPU.
- Informacion insuficiente sobre el modelo base: no se documentan parametros, arquitectura, datos de entrenamiento, idiomas ni evaluaciones de calidad, lo que dificulta valorar sesgos y riesgo de alucinacion.
- Licencia: el bundle (scripts y manifiesto) es Apache-2.0; los pesos siguen la licencia del modelo base sKT-Ai-Labs/Speed-2-Decider (apache-2.0). Verificar terminos antes de uso comercial.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Speed-2-Decider-tt-model
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
