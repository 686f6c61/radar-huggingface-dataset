# Xylolabs/Qwen3-VL-4B-Instruct-tt-model

## Resumen

`Xylolabs/Qwen3-VL-4B-Instruct-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo multimodal `Qwen/Qwen3-VL-4B-Instruct` sobre aceleradores Tenstorrent Blackhole, en concreto la tarjeta P150 de un solo chip. No es un modelo entrenado desde cero: es una adaptación de pesos y servidor para el stack `ttnn==0.83.0`, con cuantización bfp4-packed y un servidor HTTP compatible con la API de OpenAI.

El interés práctico reside en que habilita inferencia de un modelo Qwen3-VL de 4.000 millones de parámetros en hardware no-NVIDIA, con un consumo medido de 75,3 W en la configuración de un chip y un throughput de generación de 98 tokens por segundo con un solo usuario. El bundle incluye scripts de instalación, servidor y utilidades de gestión (`tt-model`), y los pesos se cargan desde el repositorio `Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix` en formato bfp4-packed de 4,14 GB.

La relevancia actual es la ampliación del ecosistema de inferencia más allá de CUDA: permite evaluar modelos de la familia Qwen3-VL en hardware Tenstorrent con una interfaz estándar y métricas de rendimiento publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, modelo base Qwen/Qwen3-VL-4B-Instruct) |
| Parametros totales | 4B (según el nombre del modelo base; no se detalla en la ficha del bundle) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (configuración de servicio) |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (4,14 GB), cargados desde Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: empaqueta el modelo base `Qwen/Qwen3-VL-4B-Instruct` (familia Qwen3-VL, transformer multimodal con capacidad de visión y lenguaje) y lo adapta para ejecutarse sobre el stack de Tenstorrent. Los pesos se convierten a un formato bfp4-packed específico de Tensix y se sirven mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa: la tabla de rendimiento indica explícitamente "plain decode without MTP", es decir, decodificación estándar sin multi-token prediction.

## Capacidades

- Generación de texto en un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- El modelo base Qwen3-VL-4B-Instruct es multimodal (texto e imagen), pero en este bundle solo se sirve texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Capacidades multilingües del modelo base: no disponibles en la información proporcionada.
- Modo de razonamiento / etiquetas think: no disponible en la información proporcionada.
- Servicio de un solo usuario (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un modelo de 4B en una tarjeta Blackhole P150 para entornos donde no se dispone de GPU NVIDIA, con un consumo medido de 75,3 W y 98 tokens/s de generación.
- Asistentes de texto con tool calling: el bundle valida `--tools`, por lo que puede integrarse como backend de agentes que invocan funciones mediante la API compatible con OpenAI.
- Prototipado de aplicaciones LLM con API OpenAI: al exponer un endpoint compatible, permite sustituir un backend CUDA por Tenstorrent sin cambiar el código cliente.
- Evaluación de rendimiento en placas Tenstorrent: los perfiles p150, p300 y p300x2 publicados permiten comparar TTFT, throughput y consumo energético en configuraciones de 1, 2 y 4 chips.
- Procesamiento de texto por lotes de un solo usuario: adecuado para tareas interactivas o de baja concurrencia donde el límite de `max_num_seqs: 1` no es restrictivo.
- Entornos de investigación en hardware abierto: estudio del stack `ttnn` y de la cuantización bfp4 sobre modelos Qwen3.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval, que no están disponibles en la información proporcionada):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 97,3 | 5.264,8 | 98,00 | 75,3 | 0,765 | 1 chip bfp4-packed (d4096: 81,92) |
| p300 | 512 | 128 | 1 | 102,8 | 4.980,5 | 109,39 | 118,7 | 0,960 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 88,4 | 5.789,3 | 125,93 | 204,7 | 1,403 | 4 chips bfp4-packed (d4096: 113,82) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación estándar sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware mínimo: un chip Tenstorrent Blackhole (32 GB GDDR6), tarjeta P150 para el perfil de un chip.
- Sistema operativo: Linux x86_64, con TT-KMD >= 2.11.
- Memoria: los pesos bfp4-packed ocupan 4,14 GB; el bundle no indica VRAM adicional para cachés o buffers.
- Escalado: perfiles publicados para 1 chip (p150), 2 chips (p300) y 4 chips (p300x2).
- No es compatible con GPU de consumo NVIDIA: el despliegue es específico de Tenstorrent Blackhole.
- Despliegue: `tt-model pull` y `tt-model serve` con servidor HTTP compatible con OpenAI; requiere `tt-model-manager` de Tenstorrent y SFPI 7.96.0 (el `install.sh` lo aprovisiona en el venv del bundle si es necesario).
- Latencia y throughput: TTFT de 97,3 ms y 98 tokens/s de generación en p150 con ISL 512 y OSL 128; hasta 125,93 tokens/s en p300x2.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-tt-model | 4B | 4.224 tokens (servicio por defecto) | Tenstorrent Blackhole P150/P300 | Apache-2.0 | Hugging Face (bundle) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en la información proporcionada | GPU estándar (CUDA) | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | 4B | no disponible | Tenstorrent (pesos bfp4-packed) | Apache-2.0 | Hugging Face (pesos) |

La comparativa con alternativas de otros fabricantes o familias (por ejemplo, modelos de 4B de otras series) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo servicio de texto en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP, pese a que el modelo base es multimodal.
- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, lo que limita escenarios de alta concurrencia o documentos largos.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, con la latencia adicional que ello implica.
- Dependencia estricta de hardware: Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU NVIDIA ni en CPU.
- Licencia Apache-2.0 en scripts, servidor y pesos (los pesos conservan la licencia upstream), por lo que el uso comercial está permitido con las obligaciones de atribución de Apache-2.0.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado datos de calidad (benchmarks de razonamiento, código o matemáticas) para este bundle.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
