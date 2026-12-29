# Xylolabs/Qwen4-35B-A3B-tt-model

## Resumen

Qwen4-35B-A3B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, sobre hardware Tenstorrent Blackhole P300. No se trata de un modelo nuevo, sino de una adaptación empaquetada con scripts de instalación, servidor HTTP compatible con OpenAI y pesos cuantizados en formato bfp4-packed (59,80 GiB) alojados en un repositorio separado.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 35B en aceleradores no-GPU con dos chips Blackhole (64 GB de GDDR6 total). El bundle integra tensix-runner, tensix-kernels y ttnn 0.83.0, y se gestiona mediante tt-model (tt-model-manager), con soporte de tool calling verificado.

La ficha se centra en las características del bundle y del modelo base según la información publicada; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del modelo base; detalles de capas no disponibles) |
| Parámetros totales | 35.000 millones (según nombre del modelo) |
| Parámetros activos | 3.000 millones (según nombre del modelo) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantización | bfp4-packed (block floating point 4 bits, empaquetado para Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos mantienen licencia upstream Apache-2.0) |
| Formato de pesos | bfp4-packed (repositorio Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix, commit 97187862b3b7) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos por token. La model card del bundle no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

El bundle añade una capa de despliegue específica para Tenstorrent: tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0, con servidor HTTP compatible con OpenAI. Los pesos se cargan en formato bfp4-packed, que ocupa 59,80 GiB y exige dos chips Blackhole P300 (64 GB de GDDR6 total) porque supera los 32 GB de un solo chip. El bundle también menciona compilación de kernels TT-NN por longitud de prompt y empaquetado de cachés locales de MoE/PLE en el primer arranque. La decodificación especulativa (MTP) no está activa en este bundle, aunque el modelo base la contempla.

## Capacidades

- Generación de texto en modo chat y completado, con servidor compatible con OpenAI.
- Tool calling / function calling verificado mediante el comando `tt-model check --tools`.
- Razonamiento multi-paso y agentes: la model card sugiere usar el bundle desde agentes de código con un prompt de arranque.
- Capacidades multilingües: no disponibles en la información del bundle (el modelo base Qwen suele ser multilingüe, pero no se confirma aquí).
- Modo thinking: no disponible en la información proporcionada.
- Visión: el codificador visual del modelo base no está activo en este bundle.
- Decodificación especulativa MTP: no activa en este bundle.
- Contexto limitado a 2.048 tokens (prompt + respuesta).
- Un solo usuario simultáneo (`max_num_seqs: 1`); las peticiones concurrentes se encolan.

## Casos de uso

- Asistente de código en estación de trabajo con acelerador Tenstorrent: el bundle expone un servidor OpenAI-compatible que un agente de código puede consumir directamente, con tool calling habilitado, adecuado para equipos que ya disponen de hardware Blackhole P300 y quieren evitar GPUs NVIDIA.
- Automatización de tareas de razonamiento corto: con 2.048 tokens de contexto, encaja en clasificación, extracción de entidades, resúmenes breves y respuestas a preguntas de un solo turno donde no se requiere memoria extensa.
- Evaluación de despliegues no-GPU en entornos de investigación: permite medir throughput y latencia reales (61-70 tokens/s en generación, 538-1.802 tokens/s en prefill según configuración) para comparar con GPUs.
- Prototipado de agentes con tool calling: `tt-model check --tools` valida el soporte de funciones; útil para pipelines que llaman a APIs externas en un solo paso.
- Servicio interno de un solo usuario: el límite `max_num_seqs: 1` lo hace apto para estaciones de desarrollo o demos, no para atención al cliente concurrente.
- Integración en pipelines de CI/CD para validación de prompts: al arrancar con `tt-model serve`, se puede lanzar como servicio local en tests de regresión de prompts, siempre que el entorno tenga Linux x86_64 y TT-KMD >= 2.11.
- Reproducción de benchmarks en hardware Tenstorrent: el bundle publica perfiles p300 (2 chips, TP2) y p300x2 (4 chips, TP4) con TTFT, pp, tg y J/tok, útiles para estudios de eficiencia energética (180 W TDP en TT-QuietBox 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300 (2 chips, TP2, bfp4-packed) | 512 | 128 | 1 | 951,4 | 538,2 | 61,23 (sostenido: 77,81) | 99,5 | 1,279 |
| p300x2 (4 chips, TP4, bfp4-packed) | 512 | 128 | 1 | 284,2 | 1.801,8 | 70,86 (sostenido: 78,29) | 188,2 | 2,403 |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware

- Dos chips Tenstorrent Blackhole P300 (64 GB de GDDR6 total) como mínimo; los pesos bfp4-packed ocupan 59,80 GiB y no caben en un solo chip de 32 GB.
- Configuración p300x2 con cuatro chips (TP4) para reducir TTFT de 951,4 ms a 284,2 ms y aumentar pp de 538,2 a 1.801,8 tok/s.
- No cabe en GPU de consumo (RTX 4090, etc.) en este formato; el bundle está atado a Tenstorrent.
- Requiere Linux x86_64 y TT-KMD >= 2.11.
- Despliegue mediante tt-model (tt-model-manager): `tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`. El servidor expone API compatible con OpenAI en el puerto indicado (ejemplo: 20000).
- El primer arranque empaqueta cachés locales de MoE/PLE y compila kernels TT-NN por longitud de prompt, lo que añade latencia inicial.
- Throughput sostenido de generación: 77,81 tok/s (p300) y 78,29 tok/s (p300x2). Consumo: 99,5 W (p300) y 188,2 W (p300x2).
- vLLM aparece como tag del repositorio, pero la información disponible no detalla su uso en este bundle; el servidor documentado es el de ttnn.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-tt-model (este bundle) | 35B totales / 3B activos | 2.048 tokens | Apache-2.0 | 2-4 chips Tenstorrent Blackhole P300 | Hugging Face (31 descargas) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible en esta ficha | Apache-2.0 | GPU convencional | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix (pesos) | 35B totales / 3B activos | no disponible | Apache-2.0 | Tenstorrent Blackhole | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento de calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere dos chips Blackhole P300 (64 GB GDDR6 total); no funciona en un solo chip ni en GPUs convencionales en este formato.
- Solo texto: el codificador visual y la cabeza especulativa MTP no están activos en este bundle.
- Un solo usuario simultáneo (`max_num_seqs: 1`); las peticiones concurrentes se encolan.
- Contexto de 2.048 tokens (prompt y respuesta juntos), insuficiente para documentos largos o conversaciones multi-turno extensas.
- El primer arranque empaqueta cachés MoE/PLE y compila kernels TT-NN por longitud de prompt, lo que incrementa la latencia inicial.
- Requiere Linux x86_64 y TT-KMD >= 2.11.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no documentados en el bundle.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 en scripts y servidor, y Apache-2.0 en los pesos upstream; no se indican restricciones adicionales de uso comercial, pero conviene revisar la licencia del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
