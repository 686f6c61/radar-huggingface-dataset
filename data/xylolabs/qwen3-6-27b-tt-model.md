# Xylolabs/Qwen3.6-27B-tt-model

## Resumen

Qwen3.6-27B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.6-27B sobre hardware Tenstorrent Blackhole, concretamente en una unica chip P150, mediante los proyectos tensix-runner y tensix-kernels sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de una distribucion preconfigurada con pesos cuantizados en formato bfp4-packed (20,61 GB) y scripts de instalacion y arranque gestionados por `tt-model`.

El modelo base es Qwen3.6-27B, un transformer de 27.000 millones de parametros de la familia Qwen3.6, con licencia Apache-2.0. La relevancia de esta ficha radica en que documenta una via de inferencia alternativa a las GPU convencionales: aceleradores Tenstorrent Blackhole con cuantizacion de bloque bfp4, pensada para entornos de baja potencia (180 W TDP por chip en QuietBox 2) y despliegue local.

El bundle esta orientado a generacion de texto unicamente y limita el servicio a una sola peticion concurrente (`max_num_seqs = 1`) y a una longitud maxima de modelo de 4224 tokens, por lo que su uso realista es la evaluacion y el prototipado sobre hardware Tenstorrent mas que el servicio de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.6-27B) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor incluido) |
| Tipos de cuantizacion | bfp4-packed (formato de bloque bfp4 para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos bajo la licencia de Qwen/Qwen3.6-27B (apache-2.0) |
| Formato de pesos | bfp4-packed (20,61 GB), cargados desde Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix (revision `18596526e890`) |

## Arquitectura y entrenamiento

El bundle no define una arquitectura propia: ejecuta el modelo Qwen/Qwen3.6-27B, un transformer denso de 27B parametros, sobre el stack de software de Tenstorrent. La ejecucion se realiza con tensix-runner y tensix-kernels sobre `ttnn==0.83.0`, con pesos convertidos a bfp4-packed (cuantizacion de bloque de 4 bits con exponente compartido, propia del formato bfp de Tensix). Los pesos ocupan 20,61 GB en disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3.6-27B y no se incluyen en esta ficha. Como innovacion tecnica destacable del bundle, la primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, de modo que el coste de compilacion se amortiza en arranques posteriores.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base (los idiomas concretos no estan listados en la informacion disponible).
- Servidor HTTP compatible con la API de OpenAI para inferencia de texto.
- Soporte de tool calling: el bundle incluye el comando de verificacion `tt-model check --tools`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-27B (no se detallan capacidades especificas en la model card del bundle).
- Capacidades multimodales del modelo base no disponibles en este bundle: las entradas de imagen y audio no se enrutan a traves del endpoint HTTP.
- Modo de pensamiento (etiquetas think) no documentado en la informacion disponible para este bundle.

## Casos de uso

- Evaluacion de modelos Qwen3.6 sobre hardware Tenstorrent: el bundle permite medir TTFT, throughput y consumo energetico de Qwen3.6-27B en Blackhole P150, P300 y configuraciones multi-chip sin necesidad de montar manualmente el stack tensix-runner, tensix-kernels y ttnn.
- Prototipado de asistentes de texto en local: con un servidor compatible con OpenAI en el puerto 20000, se puede conectar cualquier cliente que hable el protocolo OpenAI y probar flujos conversacionales de hasta 4224 tokens de contexto.
- Integracion con herramientas mediante tool calling: el soporte de `tt-model check --tools` permite validar llamadas a funciones y encajar el modelo en agentes sencillos que necesiten invocar APIs externas.
- Demostraciones en entornos de baja potencia: con 78 W medidos en P150 y 180 W TDP por chip en QuietBox 2, el bundle es adecuado para demostraciones donde el consumo electrico o la ausencia de GPU sean restrictivos.
- Benchmarking comparativo de cuantizacion: al cargar pesos bfp4-packed, se puede comparar la calidad de respuesta frente a la version en precision completa del modelo base usando las metricas de KL divergence y answer-check publicadas en el repositorio de pesos.
- Generacion de texto por lotes pequenos en investigacion: con `max_num_seqs = 1`, el bundle sirve para experimentos secuenciales de generacion, resumen o clasificacion donde no se requiere concurrencia.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 509,0 | 1.005,9 | 21,10 | 78,0 | 3,561 |
| p300 | 2 | 438,8 | 1.166,7 | 31,32 | 143,0 | 4,314 |
| p300x2 | 4 | 237,5 | 2.155,6 | 49,29 | 264,0 | 5,019 |

Notas adicionales de la model card: en el perfil p150, con d4096 el throughput de generacion es de 20,71 tok/s; en p300, 30,68 tok/s; en p300x2, 48,28 tok/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite al repositorio Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150 (1 chip) como minimo; escalable a P300 (2 chips) y p300x2 (4 chips) en QuietBox 2.
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tt-model-manager) y SFPI 7.96.0 (provisto por `install.sh` en el venv del bundle).
- Memoria de pesos: 20,61 GB en formato bfp4-packed, cargados desde Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix.
- Consumo: 78 W medidos en P150; 143 W en p300; 264 W en p300x2 (180 W TDP por chip p300c).
- No cabe en GPU consumer: el bundle esta disenado exclusivamente para aceleradores Tenstorrent, no para CUDA.
- Despliegue: `tt-model pull Xylolabs/Qwen3.6-27B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3.6-27B-tt-model --port 20000`; servidor HTTP compatible con OpenAI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta informacion.
- Latencia y throughput: TTFT de 509,0 ms (p150) a 237,5 ms (p300x2); generacion de 21,10 a 49,29 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-tt-model | 27B | 4224 tokens (servidor incluido) | Tenstorrent Blackhole P150/P300 | Apache-2.0 | Hugging Face, bundle tt-model |
| Qwen/Qwen3.6-27B | 27B | no disponible | GPU (formato original) | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix | 27B | no disponible | Tenstorrent Blackhole | Apache-2.0 (pesos bajo licencia Qwen) | Hugging Face (solo pesos) |

La comparativa con alternativas de otros fabricantes de aceleradores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para cargas con varios usuarios simultaneos.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), muy por debajo de la ventana tipica de modelos de 27B en GPU.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pueda soportarlas.
- Primera ejecucion lenta: compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia de versiones concretas: `ttnn==0.83.0`, TT-KMD >= 2.11 y SFPI 7.96.0; cambios de version pueden romper el bundle.
- Cuantizacion bfp4: perdida de precision frente a pesos en punto flotante; la model card remite a metricas de KL divergence para cuantificar el impacto.
- Licencia: scripts y manifiesto Apache-2.0; los pesos siguen la licencia de Qwen/Qwen3.6-27B (apache-2.0). Verificar terminos antes de uso comercial.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los heredados del modelo base Qwen3.6-27B.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.6-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
