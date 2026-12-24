# Xylolabs/Qwen3.5-27B-tt-model

## Resumen

`Xylolabs/Qwen3.5-27B-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs para ejecutar el modelo base `Qwen/Qwen3.5-27B` sobre aceleradores Tenstorrent Blackhole, concretamente sobre una tarjeta `P150` de un solo chip. No se trata de un modelo nuevo: es un artefacto de inferencia que combina scripts, servidor compatible con OpenAI y pesos cuantizados en `bfp4-packed` para la pila `ttnn==0.83.0`, servida a través de `tensix-runner` y `tensix-kernels`.

El interés del repositorio radica en que demuestra inferencia de un modelo de 27 000 millones de parámetros sobre hardware no convencional (Tenstorrent), con una huella de pesos de 20,62 GB en cuantización bfp4 y unos 21,28 tokens por segundo en el perfil P150 con una sola tarjeta, escalando hasta 51,32 tokens por segundo en el perfil `p300x2` con cuatro chips. Para investigadores y desarrolladores que trabajan con alternativas a GPU NVIDIA, es una referencia concreta de rendimiento y compatibilidad.

El bundle está orientado a text-only serving, con `max_num_seqs: 1` y una longitud de contexto por defecto de 4 224 tokens, lo que restringe su uso a cargas de un único usuario o a entornos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-27B; el bundle no la detalla) |
| Parámetros totales | 27B (según el nombre del modelo base; el bundle no aporta desglose) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4 224 tokens (valor por defecto del servidor de este bundle) |
| Tipos de cuantización | bfp4-packed (block floating point de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 20,62 GB, commit `7b9d4cdd90b2`) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura ni el proceso de entrenamiento del modelo subyacente. Lo que sí especifica es la pila de ejecución: `tensix-runner` y `tensix-kernels` (con commits fijados en `install.sh`) sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI. Los pesos se cargan desde `Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix` en formato `bfp4-packed`, un esquema de cuantización de 4 bits con escalado en bloque propio de la ruta de compilación de Tenstorrent.

La compilación es en caliente por longitud de prompt: en el primer arranque, TT-NN compila kernels por cada longitud de prompt y los guarda en caché en `.tt-cache`. Esto implica que la primera petición con una longitud nueva incurre en un coste de compilación, y que el rendimiento observado en la tabla de benchmarks corresponde a ejecuciones posteriores a la compilación. No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto a través de un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Integración con el gestor de modelos `tt-model` de Tenstorrent (`pull`, `serve`, `check`, `stop`).
- Servicio en modo single-user (`max_num_seqs: 1`) con contexto por defecto de 4 224 tokens.
- Decodificación estándar sin MTP (multi-token prediction) en las mediciones publicadas.
- Capacidades multimodales del modelo base no expuestas: la entrada de imagen y audio no se enruta por el endpoint HTTP.
- Capacidades multilingües no documentadas en el repositorio.

## Casos de uso

- Evaluación de rendimiento en hardware Tenstorrent: el bundle permite medir TTFT, throughput y consumo (J/token) de un modelo de 27B en Blackhole P150, p300 y p300x2, útil para decidir si la plataforma cumple los requisitos de un proyecto antes de comprar o escalar.
- Laboratorio de investigación con alternativas a GPU: investigadores que quieren comparar la decodificación de un transformer de 27B sobre Tenstorrent frente a GPU consumer pueden usar el servidor OpenAI-compatible como sustrato, sin reescribir clientes existentes.
- Prototipado de asistentes de un solo usuario: con `max_num_seqs: 1` y 4 224 tokens de contexto, encaja en tareas de chat o generación textual para un único usuario en entornos de desarrollo, donde el límite de concurrencia no es un problema.
- Pruebas de integración de tool calling en pipelines: la comprobación `tt-model check --tools` permite validar que el formato de llamada a funciones funciona en esta pila, antes de conectar agentes que dependen de herramientas.
- Benchmarking de cuantización bfp4: al publicar pesos en `bfp4-packed`, el bundle sirve para estudiar la degradación de calidad frente a los pesos originales del modelo base y para reproducir el perfil de memoria (20,62 GB) en una tarjeta de 32 GB.
- Estimación de coste energético por token: con datos de J/token (3,784 en P150, 4,299 en P300, 4,563 en p300x2) y TDP de 180 W del TT-QuietBox 2, es posible modelar el coste eléctrico de una carga de generación de texto antes de desplegarla.
- Análisis de escalado en multi-chip: los perfiles p300 y p300x2 permiten medir cómo escala el throughput al duplicar y cuadruplicar chips (de 21,28 a 30,60 y 51,32 tokens por segundo), un dato relevante para diseñar configuraciones de clúster.

## Benchmarks y rendimiento

Los datos publicados corresponden a rendimiento de inferencia medidos en un Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificación sin MTP, `ttnn 0.83.0`, telemetría hwmon a 4 Hz).

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 506,9 | 1 010,0 | 21,28 | 82,9 | 3,784 | 1 chip, bfp4-packed (d4096: 20,72) |
| p300 | 512 | 128 | 1 | 347,7 | 1 472,4 | 30,60 | 142,2 | 4,299 | 2 chips, bfp4-packed (d4096: 30,05) |
| p300x2 | 512 | 128 | 1 | 237,3 | 2 158,0 | 51,32 | 234,4 | 4,563 | 4 chips, bfp4-packed (d4096: 50,77) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM: 20,62 GB de pesos en formato `bfp4-packed`, sobre una tarjeta Blackhole con 32 GB de GDDR6.
- Acelerador: un chip Tenstorrent Blackhole (P150) en la configuración mínima; los perfiles p300 y p300x2 escalan a 2 y 4 chips respectivamente.
- No cabe en GPU consumer: el bundle está construido para `ttnn` y kernels Tensix, no para CUDA.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, y `tt-model-manager` de Tenstorrent.
- Dependencias de compilación: SFPI 7.96.0, que `install.sh` provisiona en el venv del bundle si hace falta.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, y cliente en cualquier lenguaje compatible con la API OpenAI. No se documentan soporte para vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 506,9 ms en P150 con ISL 512 y OSL 128; 21,28 tokens/s de generación a un usuario. El primer arranque no está caracterizado en los datos por la compilación de kernels en `.tt-cache`.
- Consumo: 82,9 W medidos en P150, 142,2 W en P300 y 234,4 W en p300x2, con TDP nominal de 180 W en el TT-QuietBox 2.

## Comparativa con modelos similares

El bundle no publica comparaciones con otros paquetes de la misma categoría. La referencia más directa es el propio modelo base sin cuantizar y la versión de pesos `Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix`.

| Elemento | Qwen3.5-27B (base) | Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | Xylolabs/Qwen3.5-27B-tt-model |
|---|---|---|---|
| Tipo | Modelo | Pesos cuantizados | Bundle de despliegue |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Formato | no disponible | `bfp4-packed/` (20,62 GB) | Scripts + referencias a pesos |
| Contexto | no disponible | no disponible | 4 224 tokens por defecto |
| Hardware objetivo | no especificado | Tenstorrent Blackhole | Blackhole P150/P300/QuietBox 2 |
| Benchmark de calidad | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Orientado a text-only: las entradas de imagen y audio del modelo base no pasan por el endpoint HTTP.
- Single-user: `max_num_seqs: 1`, por lo que no sirve para cargas concurrentes sin cambios en la configuración.
- Contexto corto: 4 224 tokens por defecto, muy inferior a lo que suele ofrecer el modelo base completo; hay que verificar si es un límite de la pila o configurable.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que penaliza la primera petición de cada longitud nueva.
- Requisitos estrictos: Linux x86_64, chip Blackhole de 32 GB GDDR6 y TT-KMD >= 2.11. No funciona en GPU convencional.
- Licencias: los scripts y el servidor son Apache-2.0 (Copyright 2026 Jiyong Youn, Xylolabs Inc.); los pesos conservan la licencia ascendente Apache-2.0 del modelo base.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre evaluación de calidad, tasas de alucinación ni sesgos del modelo en este bundle.
- No es un proyecto oficial de Tenstorrent: el propio autor indica que es una iniciativa comunitaria independiente, sin afiliación, respaldo ni patrocinio de Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Cero descargas y cero likes en el momento de la consulta: es un repositorio recién publicado (creado el 20 de diciembre de 2026), sin validación de terceros.
- No se documentan idiomas soportados, por lo que conviene validar el comportamiento multilingüe antes de usarlo en producción en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de la cuantización bfp/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
