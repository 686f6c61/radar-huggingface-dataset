# Xylolabs/MiniCPM5-1B-tt-model

## Resumen

MiniCPM5-1B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje openbmb/MiniCPM5-1B sobre aceleradores Tenstorrent Blackhole, en concreto una unica chip P150. No se trata de un modelo entrenado desde cero, sino de un envoltorio (bundle) con manifiesto, scripts de instalacion y pesos cuantizados en bfp8 que se sirven mediante un servidor HTTP compatible con la API de OpenAI.

El paquete integra tensix-runner y tensix-kernels sobre ttnn 0.83.0, y carga los pesos desde el repositorio Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix (1,53 GB en formato bfp8). El modelo base MiniCPM5-1B es un transformer de aproximadamente 1.000 millones de parametros con licencia Apache 2.0.

Su relevancia radica en que demuestra la ejecucion de un LLM de ~1B en hardware Tenstorrent con un flujo de trabajo gestionado por tt-model-manager, ofreciendo metricas de rendimiento publicadas (TTFT de 29,9 ms y 253,79 tokens/s de generacion en ISL 512 / OSL 128 con un usuario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B) |
| Parametros totales | ~1B (modelo base MiniCPM5-1B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 (pesos en bfp8/, 1,53 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (scripts y manifiesto); pesos siguen openbmb/MiniCPM5-1B (Apache 2.0) |
| Formato de pesos | bfp8 (formato Tenstorrent); pesos alojados en Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-1B, un transformer denso de aproximadamente 1.000 millones de parametros. Esta ficha corresponde a un artefacto de despliegue: Xylolabs no entrena el modelo, sino que lo compila y cuantiza a bfp8 para ejecutarlo en Blackhole P150 mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de este paquete es la compilacion de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, y la cuantizacion bfp8 que reduce el peso a 1,53 GB.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling (verificable con `tt-model check --tools`).
- Razonamiento y generacion de codigo heredados del modelo base MiniCPM5-1B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion en un unico chip Blackhole P150 con `max_num_seqs = 1` (una sola peticion concurrente).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un LLM de ~1B en una P150 mediante `tt-model serve`, util para entornos con aceleradores Blackhole y requisitos de soberania de datos.
- Prototipado de aplicaciones con API OpenAI: el servidor compatible con OpenAI permite apuntar clientes existentes al endpoint local en el puerto 20000 sin cambios de codigo.
- Asistentes de texto de baja latencia: con TTFT de 29,9 ms y 253,79 tokens/s de generacion, es adecuado para tareas interactivas de un solo usuario.
- Automatizacion con tool calling: el soporte verificado con `tt-model check --tools` permite integrar el modelo en flujos de function calling para tareas acotadas.
- Evaluacion de rendimiento en Blackhole: util como banco de pruebas para medir throughput y latencia de kernels Tensix con un modelo real.
- Generacion de texto en entornos embebidos o de borde: el peso de 1,53 GB en bfp8 y el consumo de 60 W en el perfil medido lo hacen viable en despliegues con restricciones de energia.
- Educacion e investigacion: referencia practica para estudiar cuantizacion bfp8 y compilacion de kernels TT-NN.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 29,9 | 17.133,5 | 253,79 | 60,0 | 0,216 | 1 chip bfp8 (d4096: 210,17) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). El repositorio de pesos (Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix) publica ademas datos de divergencia KL y precision de answer-check, no incluidos en la informacion disponible. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (requisito obligatorio).
- Sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- Memoria de pesos: 1,53 GB en bfp8.
- Consumo medido: 60,0 W en el perfil p150 (equipo QuietBox 2 con 180 W TDP).
- No cabe en GPU consumer: el artefacto esta compilado para Tensix/Blackhole y no es ejecutable en CUDA.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT 29,9 ms, prefill 17.133,5 tokens/s, generacion 253,79 tokens/s, 0,216 J/tok (ISL 512, OSL 128, 1 usuario).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-tt-model | ~1B | 4224 | Blackhole P150 | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-1B | ~1B | No disponible | GPU/CPU generica | Apache 2.0 | Hugging Face |
| Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix | ~1B | No disponible | Blackhole P150 | Apache 2.0 | Hugging Face (pesos bfp8) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para cargas multi-usuario sin replicas.
- Contexto limitado a 4224 tokens (`max_model_len`).
- El primer arranque compila kernels TT-NN por longitud de prompt, lo que anade latencia inicial.
- Dependencia estricta de hardware Tenstorrent Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a GPU.
- Riesgo de alucinacion inherente a un modelo de ~1B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero los pesos dependen de las condiciones de openbmb/MiniCPM5-1B.
- Sin descargas ni likes registrados en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- https://huggingface.co/Xylolabs/MiniCPM5-1B-tt-model
- https://huggingface.co/openbmb/MiniCPM5-1B
- https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://github.com/tenstorrent/tt-model-manager
