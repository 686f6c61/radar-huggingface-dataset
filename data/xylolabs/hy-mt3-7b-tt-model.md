# Xylolabs/Hy-MT3-7B-tt-model

## Resumen

Hy-MT3-7B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base tencent/Hy-MT3-7B (7 000 millones de parámetros) sobre hardware Tenstorrent Blackhole, concretamente sobre un chip P150, mediante los repositorios tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo: es una adaptación de pesos a formato bfp8 empaquetado (8,48 GB) junto con scripts y manifiesto para levantar un servidor HTTP compatible con la API de OpenAI.

El interés radica en que demuestra inferencia de un transformer de 7B en aceleradores Tensix sin GPU NVIDIA, con métricas medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP). El paquete se integra con tt-model-manager mediante los comandos `tt-model pull`, `serve`, `check` y `stop`, y está pensado para caché y catálogo de modelos Tenstorrent.

La licencia del bundle es Apache-2.0 y los pesos heredan la licencia del modelo base tencent/Hy-MT3-7B (Apache-2.0). El proyecto es independiente y no está afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-7B); detalles internos no disponibles |
| Parametros totales | 7B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | max_model_len = 4224 tokens (límite del servidor) |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed, 8,48 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp8-packed (repositorio Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix, commit 32e058888d17) |

## Arquitectura y entrenamiento

El modelo subyacente es tencent/Hy-MT3-7B, un transformer de 7 000 millones de parámetros del que esta ficha no dispone de detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO o innovaciones como decodificación especulativa). La información disponible no cubre esos datos.

El aporte de Xylolabs es la capa de ejecución: conversión de pesos a bfp8 empaquetado, kernels Tensix compilados con TT-NN 0.83.0 y un servidor HTTP compatible con OpenAI. En el primer arranque se compilan kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial. El runtime se apoya en tensix-runner y tensix-kernels, con requisitos de Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (provisionado por `install.sh`).

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions` y similares, según la descripción del paquete).
- Soporte de tool calling verificado mediante `tt-model check --tools`.
- Ejecución en un solo chip Blackhole P150, o escalado a 2 y 4 chips (p300 y p300x2).
- Modo de petición única (`max_num_seqs = 1`), sin batching concurrente.
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 7B en hardware Tenstorrent sin GPU: el paquete permite levantar un endpoint compatible con OpenAI sobre un Blackhole P150 con un solo comando (`tt-model serve`), útil para entornos con aceleradores Tensix disponibles.
- Evaluación de rendimiento en silicio Tenstorrent: las métricas de TTFT, prefill y generación por chip permiten comparar configuraciones p150, p300 y p300x2 en condiciones controladas (ISL 512, OSL 128).
- Prototipado de asistentes con tool calling: el comando `tt-model check --tools` valida el soporte de llamadas a funciones, adecuado para integrar el modelo en flujos de agentes sencillos con una petición a la vez.
- Servicio de generación de texto de baja concurrencia: con `max_num_seqs = 1` y contexto de 4224 tokens, encaja en demos internas, pruebas de integración o entornos de desarrollo donde no se requiere paralelismo.
- Investigación en cuantización bfp8: el formato bfp8-packed y los datos de divergencia KL publicados en el repositorio de pesos permiten estudiar el impacto de la cuantización en la calidad.
- Integración en catálogo y caché de modelos Tenstorrent: los tags tt-model-cache, tt-model-catalog y tt-model-manager indican que el paquete está pensado para distribuirse dentro del ecosistema tt-model-manager.
- Benchmarking de eficiencia energética: las mediciones en QuietBox 2 (180 W TDP) con julios por token (1,868 a 4,551 J/tok según configuración) sirven para comparar coste energético por token frente a GPU.

## Benchmarks y rendimiento

Datos de rendimiento medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | Prefill (tok/s) | Generación (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 315,5 | 1 622,6 | 28,07 | 53,2 | 1,868 | bfp8-packed (d4096: 25,88) |
| p300 | 2 | 94,6 | 5 414,2 | 38,80 | 107,8 | 2,743 | bfp8-packed (d4096: 36,04) |
| p300x2 | 4 | 84,7 | 6 046,8 | 41,55 | 190,5 | 4,551 | bfp8-packed (d4096: 38,19) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio de pesos menciona divergencia KL y precisión de comprobación de respuestas, pero sin cifras en esta ficha.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole P150 como mínimo (perfil p150); escalable a 2 chips (p300) y 4 chips (p300x2) en QuietBox 2.
- Pesos en bfp8-packed de 8,48 GB, cargados desde Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix.
- Sistema operativo Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0.
- ttnn 0.83.0 y tt-model-manager para el despliegue.
- No cabe en GPU de consumo: el runtime es específico de hardware Tensix, no de CUDA.
- Opciones de despliegue: tt-model-manager (`tt-model pull/serve/check/stop`) con servidor HTTP compatible con OpenAI en el puerto 20000.
- Rendimiento estimado: 28,07 tok/s en p150, 38,80 tok/s en p300 y 41,55 tok/s en p300x2 (OSL 128, un usuario); TTFT de 315,5 ms, 94,6 ms y 84,7 ms respectivamente.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, con latencia adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-tt-model (este) | 7B | 4224 tokens (servidor) | Blackhole P150 / p300 / p300x2 | Apache-2.0 | Hugging Face (Xylolabs) |
| tencent/Hy-MT3-7B | 7B | no disponible | GPU convencional | Apache-2.0 | Hugging Face (Tencent) |
| Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix | 7B | no disponible | Blackhole | Apache-2.0 | Hugging Face (pesos bfp8) |

No se dispone de datos de otros modelos de 7B comparables en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Servidor de petición única (`max_num_seqs = 1`): no soporta concurrencia ni batching, lo que limita su uso en producción con múltiples usuarios.
- Contexto máximo de 4224 tokens en el servidor, inferior al que pueda soportar el modelo base.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas de software (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0).
- Riesgo de alucinación y sesgos del modelo base: no se han publicado evaluaciones de calidad en la información disponible.
- Idiomas soportados no documentados.
- Licencia Apache-2.0 en bundle y pesos, pero el proyecto es independiente y no está afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Copyright del bundle: 2026 Jiyong Youn (hletrd), Xylolabs Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
