# Xylolabs/Qwen3.5-4B-tt-model

## Resumen

Qwen3.5-4B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Qwen/Qwen3.5-4B sobre hardware de Tenstorrent, concretamente un chip Blackhole P150 de 32 GB de GDDR6. No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, servidor HTTP compatible con OpenAI y pesos precompilados en formato bfp8-packed que se sirven mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El problema que resuelve es la falta de vías de despliegue maduras para modelos Transformer de la familia Qwen en aceleradores de Tenstorrent, un ecosistema emergente alternativo a las GPU de NVIDIA. El paquete integra gestión de dependencias, compilación de kernels TT-NN en caché y un servidor de inferencia de texto con soporte de tool calling, lo que simplifica la puesta en marcha en placas como la TT-QuietBox 2.

Su relevancia ahora radica en que demuestra inferencia funcional de un modelo de 4B en un chip de arquitectura no NVIDIA con métricas publicadas de latencia y consumo energético medido (0,933 J/token en la configuración de un chip). El contexto por defecto es de 4.224 tokens, la licencia es Apache-2.0 y el modelo es solo texto en este bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B), inferencia sobre tenstorrent ttnn 0.83.0 |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp8-packed (7,26 GB en disco) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y servidor: Apache-2.0, Jiyong Youn y Xylolabs Inc.; pesos con licencia aguas arriba apache-2.0) |
| Formato de pesos | bfp8-packed (repositorio hermano Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix, commit 63deddbedbd6) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-4B, un Transformer de 4B de parámetros de la familia Qwen3.5. Qwen3.5 incluye un modo de razonamiento controlable mediante el parámetro `enable_thinking` del chat template. Los detalles concretos de arquitectura del modelo base (atenciones, número de capas, dimensiones, vocabulario) no están disponibles en la información proporcionada.

Este repositorio no entrena ni afina el modelo: publica un bundle de inferencia. Los pesos se cargan desde Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix en formato bfp8-packed, una cuantización de punto flotante en bloque de 8 bits orientada a los tensores Tensix de Tenstorrent. La inferencia se ejecuta con tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0, con decodificación estándar sin MTP en las mediciones publicadas. El bundle no incluye datos de entrenamiento ni números de tokens, y no se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto en streaming a través de un servidor HTTP compatible con la API de OpenAI.
- Tool calling y function calling, verificable con `tt-model check --tools`.
- Razonamiento opcional: el modo thinking está desactivado por defecto y se activa por petición con `"chat_template_kwargs": {"enable_thinking": true}`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio no están enrutados por el endpoint HTTP en este bundle (solo texto).
- Gestión del ciclo de vida mediante tt-model (pull, serve, check, stop) con caché de kernels TT-NN en `.tt-cache` y compilación por longitud de prompt.
- No se documenta soporte de agentes multi-paso más allá del tool calling habilitado al servidor.

## Casos de uso

- Asistente de código local en un puesto de desarrollo: el modelo expone tool calling a través del endpoint compatible con OpenAI, lo que permite conectarlo a editores o agentes como cliente de herramientas locales sin depender de infraestructura cloud.
- Automatización de tareas de texto en entornos con requisitos de soberanía de datos: con 4.224 tokens de contexto por defecto y ejecución local en Blackhole P150, encaja en flujos de clasificación, resumen y extracción que no pueden salir del perímetro.
- Evaluación de modelos Qwen3.5 en placas Tenstorrent: el bundle sirve como banco de pruebas reproducible para medir rendimiento en hardware alternativo antes de comprometerse con despliegues mayores.
- Prototipado de pipelines con modo thinking: activando `enable_thinking` se pueden probar en local tareas de razonamiento de varios pasos, útil para diseñar agentes y comparar coste energético frente a GPU.
- Investigación sobre cuantización bfp8-packed: el bundle publica las métricas de la variante bfp8-packed (por ejemplo, 62,07 tok/s en p150 y 96,27 tok/s en d4096 sobre p300), lo que facilita comparar precisiones y configuraciones de chips.
- Servicio de chat interno de baja concurrencia: con `max_num_seqs: 1` y una única petición simultánea, encaja en herramientas internas usadas por una persona a la vez, donde la latencia (TTFT de 110–213 ms según configuración) es aceptable.
- Pruebas de CI o desarrollo con caché de kernels: la compilación de kernels TT-NN en `.tt-cache` se reutiliza entre ejecuciones, útil para pipelines que reinstancian el servidor repetidamente.

## Benchmarks y rendimiento

Tabla de rendimiento publicada por el autor (Blackhole p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificación estándar sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 212,6 | 2.408,8 | 62,07 | 68,9 | 0,933 | 1 chip, bfp8-packed (d4096: 62,98 tok/s) |
| p300 | 512 | 128 | 1 | 110,1 | 4.652,0 | 97,05 | 124,3 | 1,131 | 2 chips, bfp8-packed (d4096: 96,27 tok/s) |
| p300x2 | 512 | 128 | 1 | 145,4 | 3.520,3 | 132,74 | 227,6 | 1,490 | 4 chips, bfp8-packed (d4096: 134,11 tok/s) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Todos los datos anteriores miden throughput y latencia, no calidad del modelo.

## Requisitos de hardware

- Memoria: chip Tenstorrent Blackhole con 32 GB GDDR6; los pesos bfp8-packed ocupan 7,26 GB en disco.
- GPU recomendada: Tenstorrent Blackhole P150 (1 chip). El bundle también publica perfiles p300 (2 chips) y p300x2 (4 chips) sobre TT-QuietBox 2 con p300c.
- No compatible con GPU NVIDIA, AMD ni CPU: requiere Linux x86_64, Blackhole P150 y TT-KMD >= 2.11.
- Despliegue: tt-model-manager (comandos `tt-model pull`, `serve`, `check`, `stop`); el paquete usa tensix-runner, tensix-kernels y ttnn 0.83.0, y expone un servidor HTTP compatible con OpenAI. Se menciona vLLM entre las etiquetas del repositorio, sin que la información proporcione más detalle sobre su rol.
- Rendimiento estimado: 62,07 tok/s (p150), 97,05 tok/s (p300) y 132,74 tok/s (p300x2) con ISL 512, OSL 128 y 1 usuario; TTFT entre 110,1 y 212,6 ms; consumo de 68,9 a 227,6 W.
- Concurrencia: single-user, `max_num_seqs: 1`; el contexto por defecto es de 4.224 tokens.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`; el paquete instala SFPI 7.96.0 en el venv si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-tt-model | 4B (bfp8-packed) | 4.224 tokens por defecto en el bundle | 62,07 tok/s en 1 chip Blackhole P150; 97,05 tok/s en 2 chips | apache-2.0 | Hardware Tenstorrent, bundle en Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible en la informacion | no disponible (benchmarks de tareas del base no incluidos) | no disponible en la informacion | Hugging Face, modelo base |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix | 4B (bfp8-packed) | no disponible | no aplica (pesos) | aguas arriba apache-2.0 | Hugging Face, origen de los pesos |
| Otros modelos de 4B de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

Los únicos modelos comparables documentados en la información son el propio Qwen3.5-4B base y el repositorio de pesos Tensix, ambos de la misma cadena. No hay alternativas externas cuantificadas en esta ficha.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP en este bundle.
- Concurrencia limitada a un usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, poco adecuado para documentos largos o chats extensos.
- Dependencia estricta de hardware: requiere Linux x86_64, un chip Blackhole P150 con 32 GB y TT-KMD >= 2.11.
- Arranque lento: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; longitudes nuevas provocan recompilación.
- Modelo no afiliado a Tenstorrent Inc.; Blackhole, Tensix, Wormhole y Tenstorrent son marcas de Tenstorrent Inc. El proyecto es una comunidad independiente.
- Riesgo de alucinación: no se documentan tasas; la evaluación de calidad del modelo base no se incluye en este bundle.
- Sesgos e idiomas: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, aunque los pesos mantienen su licencia aguas arriba apache-2.0; conviene revisar términos de terceros (TT-NN, tensix-kernels, tt-model-manager) al integrar en producción.
- El bundle puede haber cambiado su formato de resultados de herramientas en la última actualización (2026-12-27); si el autor pide re-pull, conviene comprobar compatibilidad con el cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
