# Xylolabs/clairic-flash-tt-model

## Resumen

Clairic-flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Cloudflare/clairic-flash sobre hardware Tenstorrent Blackhole, concretamente en una unica chip P150 (o escalando hasta cuatro chips p300c en una QuietBox 2). No es un modelo nuevo, sino un artefacto de integracion: combina scripts de instalacion, un manifiesto y pesos preempaquetados en formato bfp8 (empaquetado, 11,44 GB) para lanzar un servidor HTTP compatible con la API de OpenAI mediante ttnn 0.83.0, tensix-runner y tensix-kernels.

El objetivo es llevar la inferencia de un modelo de generacion de texto de la familia clairic-flash a aceleradores de Tenstorrent sin requerir una GPU convencional, con un flujo gestionado por tt-model-manager (pull, serve, check, stop). El modelo soporta modo de razonamiento opcional activable con la clave `enable_thinking` en `chat_template_kwargs` y tool calling, segun el propio README.

Es relevante en el contexto actual de busqueda de alternativas a NVIDIA para inferencia de IA open source: demuestra un camino reproducible (Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0) para servir modelos en Blackhole con metricas publicadas de TTFT, throughput y consumo energetico. La informacion disponible no incluye la arquitectura, el numero de parametros ni la longitud de contexto del modelo base mas alla del limite operativo del servidor (max_model_len = 4224).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Cloudflare/clairic-flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos segun Cloudflare/clairic-flash, Apache-2.0 |
| Formato de pesos | bfp8-packed (11,44 GB), publicado en Xylolabs/clairic-flash-Tenstorrent-Tensix (revision 97da6934864f) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento de clairic-flash-tt-model. Se trata de un bundle de despliegue: el modelo base es Cloudflare/clairic-flash y este repositorio proporciona la integracion para ejecutarlo sobre Tenstorrent Blackhole con el runtime ttnn 0.83.0, los kernels de Xylolabs (tensix-kernels, con commits fijados en install.sh) y el runner tensix-runner.

Los pesos se cargan desde Xylolabs/clairic-flash-Tenstorrent-Tensix en formato bfp8-packed (11,44 GB). El servidor expone una interfaz HTTP compatible con OpenAI y soporta tool calling. El modo de razonamiento (thinking) esta desactivado por defecto y se activa por peticion mediante `"chat_template_kwargs": {"enable_thinking": true}`. El registro de cambios del 27 de diciembre de 2026 indica que los resultados de herramientas se devuelven en el formato propio del modelo, se mantienen las etiquetas de herramienta en las respuestas y se emiten errores claros para peticiones invalidas.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (idiomas no disponibles).
- Razonamiento opcional mediante modo thinking activable por peticion.
- Tool calling / function calling, verificado mediante `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, integrable con clientes existentes.
- Ejecucion sobre aceleradores Tenstorrent Blackhole (1 chip P150, o 2 y 4 chips p300/p300c).
- Gestion del ciclo de vida del modelo mediante TT-Model Manager (pull, serve, check, stop).
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Servicio de inferencia local en hardware Tenstorrent: desplegar un endpoint compatible con OpenAI sobre una QuietBox 2 con cuatro Blackhole p300c, con 101,97 tokens/s de generacion agregada y 5.178,3 tokens/s de prefill (perfil p300x2, ISL 512 / OSL 128).
- Evaluacion comparativa de eficiencia energetica: medir joules por token (1,637 J/tok en P150, 2,273 J/tok en p300x2) para estudiar alternativas de silicio frente a GPU.
- Integracion en pipelines de herramientas (tool calling) en entornos de desarrollo que ya consumen la API de OpenAI y solo necesitan cambiar la URL base del servidor.
- Experimentacion con modos de razonamiento bajo demanda: activar `enable_thinking` solo en peticiones que lo requieran para mantener el rendimiento por defecto.
- Investigacion en compilacion y despliegue de kernels TT-NN: el bundle fija versiones de ttnn, tensix-runner y tensix-kernels, lo que permite reproducir resultados de forma determinista.
- Automatizacion del provisionado de modelos mediante agentes de codigo: el README incluye un prompt para que un agente ejecute el despliegue y la verificacion (`tt-model check`).
- Evaluacion de calidad del modelo base en hardware alternativo: consultar las metricas de divergencia KL y precision de respuestas publicadas en el repositorio de pesos Tensix.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 183,8 | 2.786,3 | 45,31 | 74,6 | 1,637 | 1 chip, bfp8-packed (d4096: 44,41) |
| p300 | 512 | 128 | 1 | 128,5 | 3.985,2 | 68,81 | 138,8 | 1,907 | 2 chips, bfp8-packed (d4096: 66,67) |
| p300x2 | 512 | 128 | 1 | 98,9 | 5.178,3 | 101,97 | 247,9 | 2,273 | 4 chips, bfp8-packed (d4096: 100,40) |

Mediciones realizadas en una QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Un unico chip Tenstorrent Blackhole P150 para el perfil p150 (74,6 W medidos en la carga de referencia); dos chips p300 o cuatro chips p300c en una QuietBox 2 para los perfiles superiores.
- Memoria de peso en bfp8-packed: 11,44 GB, por lo que la capacidad de memoria del chip debe cubrir esa huella.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; SFPI 7.96.0 se instala automaticamente en el entorno virtual del bundle si es necesario.
- No es compatible con GPU convencionales (NVIDIA/AMD): la ejecucion depende del stack ttnn 0.83.0 y de los kernels de Tenstorrent.
- Despliegue: TT-Model Manager (`tt-model pull`, `tt-model serve --port 20000`), con servidor HTTP compatible con OpenAI.
- Limitaciones de servicio: `max_num_seqs = 1` (una peticion simultanea) y `max_model_len = 4224`.
- Latencia y throughput: TTFT desde 98,9 ms (p300x2) hasta 183,8 ms (p150); generacion de 45,31 a 101,97 tok/s; prefill de 2.786,3 a 5.178,3 tok/s para ISL 512.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Formato de pesos | Contexto operativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-tt-model | Tenstorrent Blackhole P150 / p300 / p300c | bfp8-packed (11,44 GB) | 4224 tokens | Apache-2.0 | Hugging Face, via tt-model-manager |
| Cloudflare/clairic-flash | no disponible (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/clairic-flash-Tenstorrent-Tensix | Tenstorrent Blackhole | bfp8-packed | no disponible | Apache-2.0 (pesos del modelo base) | Hugging Face |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor monorreplicado: `max_num_seqs = 1` impide atender peticiones concurrentes, lo que limita su uso en produccion con trafico elevado.
- Ventana operativa reducida: `max_model_len = 4224` tokens, muy por debajo de los modelos de contexto extendido actuales.
- La primera peticion por longitud de prompt provoca compilacion de kernels TT-NN en `.tt-cache`, con latencia adicional.
- Dependencia fuerte de versiones exactas (ttnn 0.83.0, commits fijados de tensix-runner y tensix-kernels, TT-KMD >= 2.11, SFPI 7.96.0): cualquier desviacion puede romper el despliegue.
- Requiere hardware Tenstorrent Blackhole especifico; no se puede ejecutar en GPU de consumo.
- No hay informacion sobre sesgos, idiomas soportados ni calidad del modelo base en esta ficha; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- Licencia Apache-2.0 en scripts y manifiesto, y Apache-2.0 en los pesos segun la model card del modelo base; no obstante, conviene revisar los avisos (NOTICE) y terminos de Tenstorrent para el uso de marcas y software asociado.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El paquete no anade capacidades nuevas al modelo base: las limitaciones del modelo Cloudflare/clairic-flash (no documentadas aqui) se heredan integramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- TT-Model Manager: https://github.com/tenstorrent/tt-model-manager
