# Xylolabs/Qwen3.8-27B-tt-model

## Resumen

Xylolabs/Qwen3.8-27B-tt-model es un paquete de despliegue (bundle) que permite ejecutar el modelo Qwen/Qwen3.8-27B sobre hardware Tenstorrent Blackhole, en concreto en una chip P150 o en configuraciones multichip p300 y p300x2 (TT-QuietBox 2). No es un modelo entrenado desde cero: es una adaptacion de inferencia publicada por Xylolabs que combina scripts de instalacion, servidor compatible con la API de OpenAI y pesos cuantizados en formato bfp4-packed alojados en un repositorio hermano (Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix, 19,41 GB).

El interes practico reside en que traslada un modelo de 27.000 millones de parametros al stack de Tenstorrent (ttnn 0.83.0, tensix-runner y tensix-kernels, TT-KMD >= 2.11) mediante `tt-model pull` y `tt-model serve`, con soporte de tool calling verificado por `tt-model check --tools`. La model card reporta metricas de rendimiento medidas sobre Blackhole p300c a 180 W de TDP, con un throughput de generacion de 21,26 tokens/s en una chip (p150) y hasta 51,56 tokens/s en configuracion de cuatro chips (p300x2).

La relevancia actual es limitada pero especifica: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, su contexto por defecto se limita a 4.224 tokens con `max_num_seqs: 1`, y la licencia Apache-2.0 se mantiene tanto en scripts como en pesos. Es una pieza de infraestructura para quien ya dispone de un Blackhole P150 y quiere servir Qwen3.8-27B sin GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.8-27B; el bundle ejecuta la inferencia con ttnn 0.83.0, tensix-runner y tensix-kernels) |
| Parametros totales | 27B (segun el identificador del modelo base Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens (valor por defecto en el servidor del bundle) |
| Tipos de cuantizacion | bfp4-packed (formato nativo Tensix BFP4; 19,41 GB de pesos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, commit `651f6e300213` en Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento del modelo base ni su arquitectura interna; la unica referencia es Qwen/Qwen3.8-27B como `base_model` con relacion `finetune`. Lo que si describe es el stack de ejecucion: `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. La cuantizacion aplicada es bfp4-packed, un formato de bloque en punto flotante de 4 bits propio del flujo tensix-bfp-gptq de Xylolabs, que reduce los pesos a 19,41 GB.

Un detalle operativo relevante es la compilacion de kernels TT-NN por longitud de prompt en el directorio `.tt-cache` durante el primer arranque, lo que implica un coste inicial de compilacion por cada longitud de secuencia de entrada nueva. Las mediciones de rendimiento se hicieron en modo de decodificacion simple, sin MTP (multi-token prediction), con batch 1, ttnn 0.83.0 y telemetria hwmon a 4 Hz, sobre un Blackhole p300c (TT-QuietBox 2, 180 W TDP). No se proporcionan datos sobre dataset de entrenamiento, numero de tokens ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en streaming mediante servidor HTTP compatible con la API de OpenAI (puerto configurable, 20000 en el ejemplo de la model card).
- Soporte de tool calling y function calling, verificable con `tt-model check --tools`.
- Inferencia sobre hardware Tenstorrent Blackhole: P150 de una chip, p300 de dos chips y p300x2 de cuatro chips.
- Gestion del ciclo de vida del modelo con `tt-model pull`, `serve`, `check` y `stop`, incluyendo descarga de pesos con la opcion `--with-weights`.
- Provisionado automatico del toolchain SFPI 7.96.0 en el entorno virtual del bundle si no esta presente.
- Servicio de un solo usuario (`max_num_seqs: 1`).
- Modelo solo texto en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- No se documentan capacidades multilingues explicitas, modo de razonamiento (etiquetas think) ni soporte de agentes multi-paso.

## Casos de uso

- Evaluacion de silicio Tenstorrent en laboratorio: sirve para medir el rendimiento real de Qwen3.8-27B sobre Blackhole P150, p300 o p300x2 con el comando `tt-model serve` y el endpoint OpenAI-compatible, comparando TTFT, prefill y generacion frente a GPU.
- Sustitucion de GPU en servidores de pruebas con restricciones de consumo: el perfil p150 en una chip consume 77,8 W durante la decodificacion, lo que permite desplegar un modelo de 27B sin tarjeta grafica dedicada si ya se dispone de un QuietBox.
- Prototipos de asistentes con tool calling: el bundle valida herramientas con `tt-model check --tools`, de modo que se puede integrar el endpoint en un flujo de function calling en entornos de desarrollo o CI antes de validar el mismo prompt en produccion sobre GPU.
- Pruebas de integracion continua de servicios de inferencia: con `tt-model pull --with-weights`, `serve`, `check` y `stop` se puede automatizar el ciclo completo en un pipeline sobre Linux x86_64 con TT-KMD >= 2.11.
- Investigacion de cuantizacion de bajo bitwidth: el formato bfp4-packed y el pipeline tensix-bfp-gptq permiten estudiar el impacto de pesos de 4 bits en la calidad de salida frente a otros esquemas, dentro del limite de 4.224 tokens de contexto.
- Generacion de texto de un solo usuario con requisitos de contexto moderado: prompts de hasta 512 tokens de entrada y 128 de salida estan caracterizados en la model card (TTFT de 508,1 ms en p150, 319,8 ms en p300 y 229,5 ms en p300x2), por lo que encaja en tareas de procesamiento de sentencias o parrafos cortos.
- Entornos de desarrollo en los que no sea viable un cruce de proveedor: el componente de software es Apache-2.0 y los pesos conservan la misma licencia, lo que simplifica la revision legal de uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card solo incluye mediciones de rendimiento de servicio sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 508,1 | 1.007,7 | 21,26 | 77,8 | 3,550 | 1 chip bfp4-packed (d4096: 18,08) |
| p300 | 512 | 128 | 1 | 319,8 | 1.600,9 | 31,92 | 142,9 | 4,251 | 2 chips bfp4-packed (d4096: 31,42) |
| p300x2 | 512 | 128 | 1 | 229,5 | 2.231,0 | 51,56 | 231,6 | 4,781 | 4 chips bfp4-packed (d4096: 48,89) |

## Requisitos de hardware

- Hardware nativo: una chip Tenstorrent Blackhole P150 (32 GB GDDR6) como minimo; las configuraciones p300, p300x2 y TT-QuietBox 2 (p300c) usan dos o cuatro chips.
- Memoria de pesos: 19,41 GB en formato bfp4-packed, por lo que cabe en la memoria de una unica P150 de 32 GB.
- No cabe en GPU consumer ni en GPU de datacenter: este bundle esta pensado exclusivamente para ejecucion sobre Tensix, no hay ruta de inferencia CUDA documentada.
- Sistema operativo y controlador: Linux x86_64 y TT-KMD >= 2.11.
- Software: `tt-model` (tenstorrent/tt-model-manager), ttnn 0.83.0, tensix-runner y tensix-kernels; SFPI 7.96.0 se provisiona en el entorno virtual del bundle por `install.sh`.
- Despliegue: `tt-model serve` expone un servidor HTTP compatible con la API de OpenAI en el puerto indicado (20000 en el ejemplo). No se documentan opciones con vLLM externo, llama.cpp, Ollama ni TGI; la etiqueta `vllm` aparece en los metadatos del repositorio sin detalle adicional.
- Lanzamiento: `tt-model pull Xylolabs/Qwen3.8-27B-tt-model --with-weights` descarga conjunto y pesos, y `tt-model check` verifica la respuesta de inferencia.
- Consumo medido: 77,8 W (p150), 142,9 W (p300) y 231,6 W (p300x2), con valores de energia por token de 3,550, 4,251 y 4,781 J/tok respectivamente.
- Latencia y throughput estimados: TTFT de 508,1 ms a 229,5 ms y generacion de 21,26 a 51,56 tokens/s segun el numero de chips, calculados para batch 1, 512 tokens de entrada y 128 de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma de ejecucion | Rendimiento en la informacion disponible | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-tt-model | 27B (segun base) | 4.224 tokens (por defecto en el bundle) | Tenstorrent Blackhole 1-4 chips | 21,26-51,56 tok/s; TTFT 229,5-508,1 ms | Apache-2.0 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | GPU / CPU convencionales | no disponible | no disponible |
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix | pesos del mismo modelo (19,41 GB bfp4-packed) | no disponible | Tenstorrent | no disponible | apache-2.0 |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita al modelo base y al repositorio de pesos del mismo autor.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`), por lo que no sirve para cargas concurrentes sin cambiar la configuracion.
- Contexto por defecto de 4.224 tokens, muy inferior al de los modelos de la misma familia en GPU; no se documenta como ampliarlo.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP del bundle.
- Primer arranque con compilacion de kernels TT-NN por cada longitud de prompt en `.tt-cache`, lo que anade latencia y uso de disco en cada nueva longitud de entrada.
- Dependencia estricta de Linux x86_64, TT-KMD >= 2.11 y una chip Blackhole de 32 GB GDDR6; no hay alternativa sobre GPU o CPU.
- Riesgo de alucinacion propio de un modelo generativo de 27B; no se han publicado evaluaciones de calidad que permitan cuantificarlo con este bundle.
- Sesgos conocidos y cobertura linguistica no documentados: el repositorio no declara idiomas soportados.
- Las mediciones de rendimiento se hicieron sin MTP y con batch 1, por lo que no reflejan escenarios con speculative decoding o mayor paralelismo.
- Repositorio practicamente sin uso (0 descargas, 0 likes) y proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole se citan como propiedad de sus titulares.
- Licencia Apache-2.0: sin restricciones de uso comercial, pero los pesos heredan la licencia upstream del modelo base, que debe revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
