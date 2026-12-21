# Xylolabs/Spark-X2.6-4B-Base-tt-model

## Resumen

Spark-X2.6-4B-Base-tt-model es un paquete de despliegue listo para usar que permite ejecutar el modelo de lenguaje XHToken/Spark-X2.6-4B-Base sobre aceleradores Tenstorrent Blackhole P150, usando el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo en sentido estricto: es un bundle de inferencia que incluye scripts, manifiesto y pesos cuantizados en bfp8 (8.91 GB) publicados en el repositorio Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix, y que expone un servidor HTTP compatible con la API de OpenAI.

El modelo base tiene 4B parametros (segun el nombre del checkpoint) y esta orientado a generacion de texto. La relevancia de este paquete es que ofrece una via de ejecucion en hardware no NVIDIA (Blackhole P150, chip de 1.206 J/tok medidos) con un servidor compatible con OpenAI, gestionado a traves de tt-model-manager. El bundle se distribuye bajo Apache-2.0 y declara soporte de tool calling a traves del comando `tt-model check --tools`.

La informacion publicada es escasa en cuanto a arquitectura interna, datos de entrenamiento y capacidades del modelo base; esta ficha recoge lo disponible y marca explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de 4B parametros segun nombre del checkpoint) |
| Parametros totales | 4B (segun identificador Spark-X2.6-4B-Base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 (Blackhole float point 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8 (directorio `bfp8/`, 8.91 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B-Base es un modelo de 4B parametros para generacion de texto, pero la model card no documenta su arquitectura interna (numero de capas, dimensiones, atencion, tipo de normalizacion), ni los datos de entrenamiento (tokens, composicion, RLHF/DPO). Todo ello queda como no disponible.

El paquete tt-model anade sobre el modelo base una capa de ejecucion en hardware Tenstorrent: usa tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos cuantizados a bfp8 y compilacion de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque. El servidor HTTP es compatible con OpenAI y limita la concurrencia a `max_num_seqs = 1`.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Servidor HTTP compatible con OpenAI, con endpoint `/v1/completions` para continuacion directa.
- Soporte de tool calling verificado mediante `tt-model check --tools`.
- Capacidad de continuacion de prompts largos hasta 4224 tokens.
- No hay plantilla de chat incluida: es un modelo base, no instruct.
- Capacidades multilingues: no disponible.
- Vision, audio, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local sobre acelerador Tenstorrent Blackhole P150: el bundle permite desplegar el modelo en un chip P150 sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve` con un servidor compatible con OpenAI.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/completions`, se puede integrar con clientes existentes de OpenAI cambiando la URL base, util para pruebas de continuacion de texto.
- Evaluacion de hardware alternativo en laboratorio: sirve para medir throughput y consumo en Blackhole (45.42 tok/s, 1.206 J/tok en el perfil p150) frente a GPUs convencionales.
- Generacion de texto en entornos de baja concurrencia: con max_num_seqs = 1 y 4224 tokens de contexto, es adecuado para tareas de continuacion o generacion individual, no para servidores de alta carga.
- Experimentacion con tool calling: el comando `tt-model check --tools` permite validar integracion basica de function calling en pipelines de agentes sencillos.
- Pruebas de cuantizacion bfp8: util para investigar el impacto de bfp8 en calidad (KL divergence y answer-check accuracy se publican en el repositorio de pesos Tensix).

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 129.2 | 3,963.7 | 45.42 | 58.2 | 1.206 |

Nota: 1-chip bfp8 (d4096: 43.73 tok/s). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite al repositorio Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole P150 (1 chip). No se indica soporte para GPU NVIDIA, CPU u otros aceleradores.
- Sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle).
- Pesos: bfp8, 8.91 GB en disco.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`).
- Concurrencia: max_num_seqs = 1; no apto para batching multi-usuario.
- Throughput medido: 45.42 tok/s de generacion, 3,963.7 tok/s de prefill, TTFT 129.2 ms con ISL 512 / OSL 128 y 1 usuario.
- Consumo: 58.2 W en el perfil p150; 1.206 J/tok.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (4B, generacion de texto, despliegue en Blackhole). El propio modelo base XHToken/Spark-X2.6-4B-Base seria el referente natural, pero no se dispone de datos de rendimiento ni especificaciones de arquitectura para comparar.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no soporta cargas concurrentes.
- Contexto limitado a 4224 tokens.
- Modelo base sin plantilla de chat: no es un modelo instruct; para conversacion hay que usar `/v1/completions` con formato manual.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia estricta de hardware Tenstorrent Blackhole P150 y versiones concretas de TT-KMD, ttnn y SFPI; no hay portabilidad a GPU o CPU documentada.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser modelo base, la calidad de continuacion depende del prompt.
- Sesgos e idiomas: no disponible.
- Licencia Apache-2.0 en scripts y manifiesto (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia del modelo base (Apache-2.0), por lo que el uso comercial esta permitido con atribucion.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Pesos Tensix (bfp8): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
