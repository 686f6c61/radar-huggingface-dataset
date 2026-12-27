# Xylolabs/Qwen3.5-27B-tt-model

## Resumen

Qwen3.5-27B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.5-27B (27 000 millones de parametros) sobre aceleradores Tenstorrent Blackhole, en concreto sobre una chip P150. No se trata de un modelo entrenado desde cero, sino de un paquete de scripts y servidor compatible con la API HTTP de OpenAI que orquesta tensix-runner y tensix-kernels sobre ttnn 0.83.0, cargando los pesos cuantizados en bfp4-packed (20,62 GB) del repositorio Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix.

La relevancia de este bundle es que traslada un modelo de la familia Qwen de 27B, tradicionalmente asociado a GPUs NVIDIA, a hardware alternativo de Tenstorrent con un flujo de instalacion gestionado por tt-model-manager. La cuantizacion bfp4 reduce la huella a algo mas de 20 GB, lo que encaja en los 32 GB de GDDR6 de una Blackhole P150. El paquete es de diciembre de 2026 y esta orientado a despliegues monousuario con contexto por defecto de 4 224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-27B; bundle de despliegue sobre Tenstorrent Blackhole con ttnn 0.83.0) |
| Parametros totales | 27 000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 224 tokens (contexto por defecto del servidor) |
| Tipos de cuantizacion | bfp4-packed (formato de pesos del bundle, 20,62 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, revision `7b9d4cdd90b2`) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna del Qwen3.5-27B original ni los datos de entrenamiento, razonamiento, RLHF o DPO. Lo que si detalla es la infraestructura de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con commits fijados en `install.sh`, exponiendo un servidor HTTP compatible con OpenAI. Los pesos se cargan desde el repositorio Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix en formato bfp4-packed.

La innovacion tecnica del bundle es el soporte de decodificacion especulativa mediante MTP (multi-token prediction) como opcion de perfil, ya que las mediciones publicadas se hicieron con decodificacion simple sin MTP. El modo thinking del modelo base esta desactivado por defecto y se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}`. La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Capacidades

- Generacion de texto mediante un endpoint HTTP compatible con la API de OpenAI.
- Soporte de tool calling y function calling, verificado con `tt-model check --tools`; la ultima version devuelve resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramienta en las respuestas.
- Modo thinking opcional mediante etiquetas think activado por peticion.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-27B (no cuantificados en la informacion disponible).
- Multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no enrutados a traves del endpoint HTTP en este bundle; el servicio es solo texto.
- Servicio monousuario (`max_num_seqs: 1`).

## Casos de uso

- Asistente local de codigo en una estacion de trabajo con Blackhole P150: el servidor OpenAI-compatible permite apuntar IDE y agentes de codigo al endpoint local, con tool calling verificable mediante `tt-model check --tools` y modo thinking activable para tareas de razonamiento.
- Agentes de codigo autonomos: el prompt de quickstart para agentes de programacion permite que un agente ejecute `tt-model pull`, `serve`, `check` y `stop` sin intervencion humana, usando el endpoint en el puerto 20000.
- Evaluacion de hardware Tenstorrent en I+D: util para medir prestaciones reales (TTFT, throughput, vatios, J/tok) de un modelo de 27B sobre Blackhole en configuraciones de 1, 2 y 4 chips.
- Prototipos de analisis de texto en local: con contexto de 4 224 tokens y uso monousuario, apto para resumen, clasificacion y extraccion sobre documentos cortos sin salida a la nube.
- Inferencia reproducible en entornos de investigacion: los commits de tensix-runner y tensix-kernels estan fijados en `install.sh` y `ttnn==0.83.0`, lo que facilita reproducir resultados y comparar mediciones.
- Demostracion de despliegue con vLLM y tt-model-manager: el flujo `tt-model pull --with-weights`, `tt-model serve` y `tt-model check` sirve como referencia para productizar modelos de Qwen sobre hardware Tenstorrent.
- Pruebas de tool calling en produccion interna: el bundle valida el formato de resultados de herramientas y los errores para peticiones mal formadas, util para integrar el endpoint en pipelines de agentes.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz), con ISL 512 y OSL 128:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---|---|---|---|---|---|---|
| p150 | 1 | 506,9 | 1 010,0 | 21,28 | 82,9 | 3,784 | bfp4-packed, d4096: 20,72 |
| p300 | 2 | 347,7 | 1 472,4 | 30,60 | 142,2 | 4,299 | bfp4-packed, d4096: 30,05 |
| p300x2 | 4 | 237,3 | 2 158,0 | 51,32 | 234,4 | 4,563 | bfp4-packed, d4096: 50,77 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Una chip Tenstorrent Blackhole P150 con 32 GB de GDDR6; soporte para configuraciones de 2 chips (p300) y 4 chips (p300x2) segun los perfiles medidos.
- Sistema operativo Linux x86_64 y controlador TT-KMD >= 2.11.
- Huella de pesos: 20,62 GB en formato bfp4-packed.
- Consumo medido: 82,9 W en p150, 142,2 W en p300 y 234,4 W en p300x2 (p300c, 180 W TDP).
- No esta pensado para GPU NVIDIA/AMD; el despliegue usa tt-model-manager (`tt-model pull`, `serve`, `check`, `stop`) y un endpoint HTTP compatible con OpenAI en el puerto 20000.
- `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Perfil monousuario (`max_num_seqs: 1`); con ISL 512 y OSL 128 se obtiene TTFT de 506,9 ms y generacion de 21,28 tok/s en una chip.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con otros modelos o bundles; la informacion proporcionada solo incluye los tres perfiles de rendimiento del propio bundle. La comparativa de calidad frente al Qwen3.5-27B original en GPU queda como no disponible.

## Limitaciones y advertencias

- Servicio solo texto: imagenes y audio no se enrutan por el endpoint HTTP.
- Uso monousuario (`max_num_seqs: 1`) y contexto por defecto de 4 224 tokens, insuficiente para tareas de contexto largo.
- Pensamiento desactivado por defecto; hay que activarlo explicitamente con `chat_template_kwargs`.
- La compilacion inicial de kernels TT-NN por longitud de prompt anade latencia en el primer arranque.
- Dependencias duras: Linux x86_64, chip Blackhole (32 GB GDDR6), TT-KMD >= 2.11 y ttnn 0.83.0.
- Las mediciones de rendimiento se hicieron sin MTP y con batch 1; el throughput puede variar con otras configuraciones.
- Licencia Apache-2.0 aplicable a scripts y servidor (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos conservan la licencia de origen `apache-2.0`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, idiomas o calidad del modelo base en esta informacion.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.5-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Pesos: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
