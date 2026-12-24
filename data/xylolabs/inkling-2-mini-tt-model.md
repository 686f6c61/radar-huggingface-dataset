# Xylolabs/Inkling-2-Mini-tt-model

## Resumen

Inkling-2-Mini-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje thinkingmachines/Inkling-2-Mini sobre hardware Tenstorrent Blackhole P150 (un chip Blackhole), mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0 y un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de una adaptacion de pesos y scripts de inferencia para aceleradores Tenstorrent, cuantizados en bfp4.

El modelo base es un Mixture of Experts (MoE) del que la model card solo confirma la arquitectura MoE, 40 capas y un bucle de 4 iteraciones en el grafo de decodificacion; no se publican el numero total de parametros, los parametros activos ni la longitud de contexto nativa. Los pesos se distribuyen en el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix en formato bfp4, con un tamano de 52,16 GB.

Su relevancia actual es acotada pero tecnica: demuestra la portabilidad de un MoE a Tenstorrent fuera del ecosistema GPU NVIDIA/AMD, con mediciones reales en QuietBox 2 (4x Blackhole p300c, 180 W TDP). Sin embargo, la propia model card advierte de que el bundle fijado tiene un fallo en tensix-runner que intercambia las matrices gate y up de cada experto, por lo que no debe servirse en produccion hasta que exista una version corregida que pase una prueba en chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas, bucle de 4 iteraciones en decodificacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (limite de despliegue fijado en el servidor) |
| Tipos de cuantizacion | bfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos sujetos a la licencia del modelo base, apache-2.0) |
| Formato de pesos | bfp4 (52,16 GB, directorio `bfp4/`) |

## Arquitectura y entrenamiento

El modelo subyacente, thinkingmachines/Inkling-2-Mini, es un Mixture of Experts con 40 capas y un bucle de 4 iteraciones en el grafo de decodificacion, segun los datos del despliegue. El paquete de Xylolabs no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; esos detalles pertenecen a la model card del modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica del bundle es la ejecucion del MoE en el acelerador Blackhole de Tenstorrent mediante kernels Tensix personalizados (tensix-runner y tensix-kernels, con commits fijados en install.sh) sobre ttnn 0.83.0. Los pesos se cargan desde el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix en bfp4. El despliegue expone un servidor HTTP compatible con OpenAI, con `max_num_seqs = 1` y `max_model_len = 1280`, y utiliza un buffer de traza de 256 MiB en dispositivo para el grafo de decodificacion MoE. En el primer arranque se empaquetan las cachés locales del MoE y se compilan los kernels TT-NN por cada longitud de prompt.

## Capacidades

- Generacion de texto en modo autoregresivo mediante un servidor HTTP compatible con la API de OpenAI.
- Inferencia de un Mixture of Experts con 40 capas y bucle de 4 iteraciones en decodificacion.
- Ejecucion en un unico chip Blackhole P150 con pesos cuantizados en bfp4.
- No hay informacion disponible sobre soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, capacidades multilingues, modo thinking, vision o audio.
- No se confirma ninguna capacidad especial (etiquetas think, vision, audio) en la informacion proporcionada.

## Casos de uso

- Prototipado de inferencia de un MoE sobre hardware Tenstorrent: permite a equipos de plataforma validar el pipeline tensix-runner, los kernels Tensix y la carga de pesos bfp4 en un Blackhole P150 antes de comprometerse con despliegues mayores.
- Evaluacion de cuantizacion bfp4 frente a precisiones mas altas: el repositorio de pesos incluye datos de divergencia KL y precision de comprobacion de respuestas, utiles para medir el impacto de bfp4 en la calidad de salida.
- Integracion con clientes OpenAI: al exponer un servidor compatible con OpenAI, se puede conectar a clientes existentes (SDKs, frameworks de orquestacion) sin cambios de codigo en el lado cliente.
- Investigacion de consumo energetico en inferencia: las mediciones en QuietBox 2 (38,4 W y 7,764 J/token en el perfil p150) sirven para comparar eficiencia energetica frente a GPUs bajo cargas de un solo usuario.
- Validacion de rendimiento de hardware alternativo: los datos de TTFT, pp y tg permiten construir lineas base para estudios de portabilidad de modelos MoE a aceleradores no GPU.
- Banco de pruebas de servidores de inferencia de un solo usuario: el despliegue con `max_num_seqs = 1` resulta adecuado para entornos de demostracion y pruebas de integracion, no para produccion concurrente.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento del despliegue en el perfil p150, no benchmarks academicos de calidad del modelo.

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 177162,6 | 2,9 | 4,80 | 38,4 | 7,764 | 1 chip, bfp4 |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para divergencia KL y precision de comprobacion de respuestas, la model card remite al repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix.

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole P150 para el perfil de despliegue documentado.
- Pesos bfp4 de 52,16 GB, cargados desde el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix.
- Mediciones realizadas en QuietBox 2 con 4x Blackhole p300c a 180 W TDP, con ttnn 0.83.0.
- Buffer de traza de 256 MiB en dispositivo para el grafo de decodificacion MoE (40 capas x 4 iteraciones, `max_model_len = 1280`).
- No es compatible con GPU NVIDIA, AMD ni consumer GPU: el paquete depende del stack Tensix/TT-NN.
- Software necesario: ttnn 0.83.0, tensix-runner y tensix-kernels (commits fijados en install.sh).
- Primer arranque mas lento por empaquetado de cachés locales del MoE y compilacion de kernels TT-NN por longitud de prompt.
- Rendimiento medido en un usuario, ISL 512 y OSL 128: TTFT de 177162,6 ms, 2,9 tokens/s de prefill, 4,80 tokens/s de generacion, 38,4 W y 7,764 J/token.
- El despliegue es de una sola peticion concurrente (`max_num_seqs = 1`) y contexto maximo de 1280 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ni con otros bundles de despliegue.

## Limitaciones y advertencias

- Advertencia critica del autor: no servir este bundle en su estado actual. El tensix-runner fijado intercambia las matrices gate y up de cada experto, lo que provoca que las respuestas repitan una frase. La correccion existe en el codigo fuente del runner y el bundle se reabrira cuando pase una prueba en chip.
- Servidor OpenAI HTTP de una sola peticion simultanea (`max_num_seqs = 1`) y `max_model_len = 1280`; no apto para cargas concurrentes.
- Contexto maximo de 1280 tokens, muy por debajo de modelos comparables de la misma epoca.
- El primer arranque requiere empaquetar cachés locales del MoE y compilar kernels TT-NN por longitud de prompt, lo que incrementa la latencia inicial.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada.
- Licencia: scripts y manifiesto Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos heredan la licencia Apache-2.0 de thinkingmachines/Inkling-2-Mini.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca visibilidad y validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-tt-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos bfp4: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
