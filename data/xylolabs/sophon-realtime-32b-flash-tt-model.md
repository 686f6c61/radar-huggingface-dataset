# Xylolabs/Sophon-Realtime-32B-Flash-tt-model

## Resumen

Sophon-Realtime-32B-Flash-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de generacion de texto Sophon-Realtime-32B-Flash-BF16 (de adventists-ai) sobre aceleradores Tenstorrent Blackhole. No se trata de pesos nuevos, sino de un "tt-model" que empaqueta manifiesto, scripts de arranque y kernels compilados (tensix-runner y tensix-kernels sobre `ttnn==0.83.0`) para servir el modelo con una API HTTP compatible con OpenAI.

El modelo subyacente es un transformer de 32.000 millones de parametros en punto flotante BF16, del que este paquete distribuye una version cuantizada a 4 bits en formato propietario `bfp4d-packed` (28,16 GB de pesos). La cuantizacion se ha realizado con la herramienta `tensix-bfp-gptq` de Xylolabs, orientada al formato block floating point de los nucleos Tensix.

Es relevante ahora porque permite ejecutar un modelo de 32B en hardware de inferencia no-GPU de Tenstorrent: un unico chip Blackhole P150 alcanza 17,31 tokens/s de generacion con 512 tokens de entrada y 128 de salida, y escala hasta 37,65 tokens/s con cuatro chips p300 en un QuietBox 2. El registro en Hugging Face es muy reciente (creado el 20 de diciembre de 2026) y no presenta descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (la model card no detalla variantes; se infiere de un modelo base de 32B en BF16, informacion no disponible a nivel de capas) |
| Parametros totales | 32.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | `bfp4d-packed` (block floating point de 4 bits, GPTQ sobre formato Tensix) |
| Idiomas soportados | no disponible (los metadatos no listan idiomas) |
| Licencia | Apache-2.0 (pesos segun el modelo base; scripts y manifiesto Apache-2.0, copyright 2026 Jiyong Youn y Xylolabs Inc.) |
| Formato de pesos | `bfp4d-packed` (empaquetado para Tensix), descargados desde `Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix` (28,16 GB) |

## Arquitectura y entrenamiento

La model card de este paquete no describe la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base `adventists-ai/Sophon-Realtime-32B-Flash-BF16`: esa informacion esta en la ficha del modelo original. Lo que si detalla este repositorio es la capa de ejecucion: el modelo se ejecuta en un chip Blackhole P150 mediante los proyectos `tensix-runner` y `tensix-kernels` de Xylolabs, con commits fijados en `install.sh` y sobre la version `ttnn==0.83.0` de la pila software de Tenstorrent.

La innovacion tecnica del paquete es la cuantizacion `bfp4d-packed`, generada con la herramienta `tensix-bfp-gptq`, que adapta el modelo a los formatos numéricos block floating point de los nucleos Tensix. El servidor expone la API HTTP de OpenAI en modo de peticion unica (`max_num_seqs = 1`) y compila kernels TT-NN por longitud de prompt en la primera ejecucion, dejando el resultado en `.tt-cache`. El changelog documenta que las llamadas a herramientas conservan los tipos de los argumentos y que los streams mantienen las listas y ocultan las cadenas de parada.

## Capacidades

- Generacion de texto e inferencia autoregresiva con un prompt de hasta 4224 tokens.
- Llamadas a herramientas: el servidor OpenAI-compatible soporta herramientas y el changelog indica que preserva los tipos de los argumentos.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en esta model card (dependen del modelo base, no disponible en la informacion proporcionada).
- Capacidades multilingues: no disponibles; los metadatos no listan idiomas.
- Salida en streaming con soporte de listas y ocultacion de cadenas de parada.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local sobre una unica tarjeta Blackhole P150: el perfil p150 obtiene 17,31 tokens/s con ISL 512 y OSL 128, lo que permite ejecutar un modelo de 32B en un chip de aceleracion sin GPU CUDA, por ejemplo para demos o entornos de desarrollo con baja concurrencia.
- Despliegue en borde con bajo consumo energetico: el perfil p150 reporta 88,9 W durante la ejecucion, adecuado para entornos con restricciones termicas o de presupuesto de energia donde una GPU de centros de datos no es viable.
- Agentes de codigo orquestados desde CLI: la model card incluye un prompt para que un agente de programacion ejecute el modelo via `tt-model pull` y `tt-model serve`, y `tt-model check --tools` valida el soporte de herramientas, lo que permite usar el modelo como backend en flujos de agentes de desarrollo.
- Escalado por lotes en un QuietBox 2: con cuatro chips p300c (perfil p300x2) se alcanzan 37,65 tokens/s de generacion y 2.203,6 tokens/s de prefill, idoneo para servir una carga moderada de una empresa con hardware de bajo perfil de consumo (180 W TDP por chip) frente a GPUs dedicadas.
- Prototipado y evaluacion de modelos: el paquete integra `tt-model-manager` y el catalogo de Xylolabs, lo que facilita la comparacion del rendimiento real de un 32B cuantizado a 4 bits frente a la ejecucion en GPU sin reescribir el servidor (API compatible con OpenAI).
- Validacion de cuantizacion y precision numerica: los pesos `bfp4d-packed` tienen datos asociados de divergencia KL y precision de respuesta en el repositorio `Sophon-Realtime-32B-Flash-Tenstorrent-Tensix`, utiles para investigacion sobre cuantizacion a 4 bits en formatos block floating point.

## Benchmarks y rendimiento

Datos de rendimiento del propio repositorio, medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), con ISL 512, OSL 128 y un usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 538,6 | 950,7 | 17,31 | 88,9 | 5,086 | bfp4d-packed, d4096: 16,28 |
| p300 | 2 | 312,9 | 1.636,4 | 28,94 | 165,9 | 5,542 | bfp4d-packed, d4096: 26,67 |
| p300x2 | 4 | 232,3 | 2.203,6 | 37,65 | 280,6 | 7,144 | bfp4d-packed, d4096: 34,77 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware de destino: aceleradores Tenstorrent Blackhole en versiones `P150` (un chip) y `p300`/`p300c` (dos y cuatro chips en un QuietBox 2). No se ha disenado para GPUs NVIDIA o AMD.
- Memoria: los pesos `bfp4d-packed` ocupan 28,16 GB; el bundle requiere descarga con `--with-weights` y debe residir en el almacenamiento del sistema con `tt-model`.
- Software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, gestor `tt-model`; `install.sh` provisiona SFPI `7.96.0` en un entorno virtual del bundle si es necesario.
- Consumo: 88,9 W con un chip P150, 165,9 W con dos chips p300 y 280,6 W con cuatro chips en el perfil p300x2.
- Throughput y latencia: ver la tabla de benchmarks (17,31 a 37,65 tokens/s de generacion; TTFT de 538,6 a 232,3 ms segun numero de chips).
- Despliegue: servidor HTTP compatible con OpenAI, con una sola peticion simultanea (`max_num_seqs = 1`); no se mencionan soporte en vLLM, llama.cpp, Ollama o TGI, aunque el tag `vllm` aparece en los metadatos del repositorio.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia de arranque inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-tt-model | 32B | 4224 tokens | Blackhole P150 / p300 | Apache-2.0 | Hugging Face, 0 descargas |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B | no disponible | GPU (formato BF16) | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | 32B | no disponible | Tenstorrent | Apache-2.0 | Hugging Face (pesos bfp4d-packed) |

No se han encontrado otros modelos de 32B empaquetados para Tenstorrent con datos comparables en la informacion disponible; la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; habria que consultar la ficha del modelo base de adventists-ai.
- Riesgo de alucinacion: no documentado; el modelo es de proposito general y no se ofrecen evaluaciones de fidelidad.
- Ventana de contexto limitada: 4224 tokens (`max_model_len = 4224`), inferior a la de muchos modelos de 32B modernos, lo que restringe conversaciones largas o documentos extensos.
- Concurrencia: el servidor limita a `max_num_seqs = 1`, por lo que no admite batching de multiples usuarios en un mismo chip.
- Idiomas: no disponibles; sin garantias de rendimiento en castellano u otros idiomas distintos del que conste en el modelo base.
- Hardware excluyente: requiere Tenstorrent Blackhole y Linux x86_64; no es ejecutable en GPU NVIDIA/AMD ni en Apple Silicon con las herramientas descritas.
- Licencia: Apache-2.0 para los scripts y los pesos del modelo base; es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc. (sus marcas registradas aparecen en la model card).
- Registro reciente y sin adopcion observable (0 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-tt-model/
- `tt-model-manager` (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
