# netprojects/nemotron-dory1.0-4b-mlx-nvfp4

## Resumen

Dory 1.0 4B es un modelo de razonamiento de NVIDIA con arquitectura de "looped language model": un bloque compartido de capas se ejecuta entre 1 y 4 veces (2 por defecto), de modo que un unico conjunto de pesos ofrece un dial entre velocidad y precision. Esta ficha corresponde a la conversion a MLX NVFP4 (4 bits) publicada por NetProjects, una build para Apple Silicon hecha a partir del checkpoint NVFP4 original de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4`), que conserva sin cambios los pesos de 4 bits y sus escalas de bloque.

La build ocupa 2.6 GB en disco y, segun las mediciones del autor en un MacBook Pro M5 Max, genera unos 99 tokens/s con 2 loops, con una perplejidad en WikiText-2 de 11.59 frente a 11.62 del build bf16. Es relevante ahora porque permite ejecutar un modelo de razonamiento de 4B en Macs de 8 GB de memoria unificada con MLX, sin recurrir a cuantizacion propia ni a servidores externos.

El modelo esta pensado para generacion de texto en ingles con cadena de razonamiento explicita mediante etiquetas think, y se distribuye bajo licencia OpenMDW-1.1. NetProjects (Internet Projects Ltd) no esta afiliada a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped language model (bloque compartido de capas ejecutado 1 a 4 veces; transformer con atencion y MLP) |
| Parametros totales | 4B (segun denominacion del modelo; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor reporta pruebas con prompts de 16K tokens y caches de ventana deslizante) |
| Tipos de cuantizacion | NVFP4 4-bit (bloques de 16 con escala E4M3 por bloque y una escala extra por matriz); embeddings y cabeza de salida en 8-bit; alternativas del autor en 8-bit y bf16 |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors en formato MLX `nvfp4`, layout fusionado (query, key, value y gate en una matriz; gate y up del MLP en una matriz) |

## Arquitectura y entrenamiento

Dory 1.0 4B emplea una arquitectura "looped": un mismo bloque de capas se aplica repetidamente (de 1 a 4 iteraciones, 2 por defecto), lo que permite reutilizar los mismos pesos para ajustar el coste computacional frente a la calidad de la respuesta. El checkpoint de NVIDIA almacena pesos en float de 4 bits en bloques de 16 con una escala E4M3 por bloque y una escala adicional por matriz; la conversion a MLX copia byte a byte esos valores y escalas al formato nativo `nvfp4` de MLX. Para las dos matrices donde la escala por matriz importa (la puerta de salida de la atencion y la puerta del MLP), la escala se pliega en las escalas por canal de la puerta que Dory ya normaliza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. Las innovaciones tecnicas documentadas son la ejecucion en bucle del bloque compartido, el formato NVFP4 con escalas de bloque, el layout fusionado de matrices y el uso de caches de ventana deslizante (verificados con prefill troceado y decodificacion token a token, con acuerdo top-1 de al menos 99.3%).

## Capacidades

- Generacion de texto en ingles con cadena de razonamiento explicita integrada en la respuesta (etiquetas think) antes de emitir la respuesta final.
- Razonamiento matematico: el autor documenta la resolucion correcta de 17 x 23 = 391 con el paquete `dory_mlx`.
- Ajuste de esfuerzo de razonamiento mediante el parametro `loops` (1 a 4 iteraciones del bloque compartido).
- Conversacion de un solo turno y multi-turno mediante la API `dory_mlx.chat`.
- Inferencia local en Apple Silicon con MLX, incluyendo prompts largos (hasta 16K tokens en las mediciones del autor).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento local en portatiles Mac: un desarrollador con un Mac de 8 GB puede ejecutar el modelo con `dory_mlx` y obtener respuestas razonadas en ingles sin conexion, gracias a los 2.6 GB del build NVFP4.
- Prototipado y evaluacion de modelos looped: el parametro `loops` (1-4) permite medir en la misma maquina el compromiso entre velocidad (149 tokens/s con 1 loop) y precisión (perplejidad 11.52 con 4 loops) antes de fijar una configuracion en produccion.
- Asistente de calculo y explicaciones breves: preguntas de matematicas como 17 x 23 o explicaciones de fenomenos (por ejemplo, por que el cielo es azul) se resuelven con razonamiento paso a paso mediante la API de chat.
- Procesamiento de documentos largos en ingles: con prompts de hasta 16K tokens leidos a 2,600 tokens/s (2 loops) y 7.3 GB de memoria pico, es adecuado para resumir o razonar sobre textos extensos en local.
- Integracion en pipelines de CI para comprobaciones de razonamiento: el modelo puede ejecutarse con MLX desde scripts Python y usarse para validar respuestas a preguntas de logica o aritmetica en pruebas automatizadas.
- Educacion y demostraciones tecnicas: el razonamiento visible (etiquetas think) permite mostrar a estudiantes o asistentes la cadena intermedia que conduce a la respuesta en una demo local sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones del autor en WikiText-2 (primeros 64K tokens, ventanas de 1,024 tokens), MacBook Pro M5 Max (128 GB), MLX 0.32, 7 de noviembre de 2026:

| Build | Tamano | Perplejidad loops 1 / 2 / 4 | Generacion, 2 loops | Mismo token top-1 que bf16 |
|---|---|---|---|---|
| NVFP4 (este) | 2.6 GB | 12.01 / 11.59 / 11.52 | 99 tokens/s | 89% |
| 8-bit | 4.2 GB | 12.05 / 11.64 / 11.58 | 69 tokens/s | 97% |
| bf16 | 8.0 GB | 12.04 / 11.62 / 11.56 | 39 tokens/s | – |

Velocidad y memoria del build NVFP4 (decodificacion greedy, medianas de 3 ejecuciones):

| Loops | Generacion, prompt corto | Generacion tras prompt de 16K | Lectura de prompt de 16K | Memoria pico, 16K |
|---|---|---|---|---|
| 1 | 149 tokens/s | 124 tokens/s | 4,130 tokens/s | 6.1 GB |
| 2 | 99 tokens/s | 82 tokens/s | 2,600 tokens/s | 7.3 GB |
| 4 | 59 tokens/s | 49 tokens/s | 1,500 tokens/s | 9.8 GB |

Verificaciones adicionales: error relativo de 0.08 entre pesos NVFP4 dequantizados y los bf16 de NVIDIA; acuerdo con el build bf16 de top-1 88.5% / 88.9% / 89.0% (loops 1 / 2 / 4) y KL 0.064 / 0.061 / 0.063; frente a re-cuantizar bf16 a nvfp4, la mitad de deriva (KL 0.07 vs 0.13). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras de precision de NVIDIA remiten a la model card original del modelo bf16.

## Requisitos de hardware

- Memoria recomendada por el autor: builds con descarga de hasta aproximadamente el 60% de la memoria del equipo. El NVFP4 (2.6 GB) es la opcion para Macs de 8 GB; el 8-bit (4.2 GB) tambien cabe en 8 GB; el bf16 (8.0 GB) requiere 16 GB o mas.
- Memoria unificada pico medida en el NVFP4: 6.1 / 7.3 / 9.8 GB con prompts de 16K tokens para 1 / 2 / 4 loops.
- Hardware de referencia: Apple M5 Max de 128 GB; el autor no documenta pruebas en GPUs, por lo que no hay VRAM estimada para GPUs dedicadas.
- Despliegue: el modelo es MLX y se ejecuta con el paquete `dory_mlx` (instalable con `pip install "git+https://github.com/internet-projects/dory-mlx"`), sobre MLX 0.32.4 y mlx-lm 0.32.2. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 149 / 99 / 59 tokens/s con prompt corto y 124 / 82 / 49 tokens/s tras 16K de contexto para 1 / 2 / 4 loops; lectura de 16K a 4,130 / 2,600 / 1,500 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Formato |
|---|---|---|---|---|---|
| Dory 1.0 4B NVFP4 MLX (este) | 4B | no disponible | 11.59 (2 loops) | OpenMDW-1.1 | MLX nvfp4 |
| Dory 1.0 4B MLX 8-bit (NetProjects) | 4B | no disponible | 11.64 (2 loops) | OpenMDW-1.1 | MLX 8-bit |
| Dory 1.0 4B MLX bf16 (NetProjects) | 4B | no disponible | 11.62 (2 loops) | OpenMDW-1.1 | MLX bf16 |
| NVIDIA Nemotron-Labs Dory1.0 4B BF16 | 4B | no disponible | 11.62 (referencia) | no disponible | no disponible |

Las unicas alternativas documentadas son las otras builds del autor y el modelo base de NVIDIA. No se dispone de datos sobre modelos de la misma categoria ajenos a la familia Dory.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: [en]` y texto de entrada y salida en ingles; no se documenta cobertura multilingue.
- Las respuestas incluyen la cadena de razonamiento (etiquetas think), por lo que son mas largas que las de un modelo de chat convencional y consumen mas tokens de salida.
- La build NVFP4 coincide con el bf16 en el token top-1 en un 89% de los casos, frente al 97% del build 8-bit; para maxima fidelidad a NVIDIA el autor recomienda el 8-bit.
- No se han publicado benchmarks estandar de razonamiento (MMLU, HumanEval, GSM8K) para esta build; las mediciones disponibles se limitan a perplejidad, acuerdo con bf16 y velocidad.
- La licencia OpenMDW-1.1 figura como `license: other` en el repo; deben revisarse los terminos del archivo LICENSE antes de uso comercial.
- NetProjects no esta afiliada a NVIDIA; los resultados de rendimiento se midieron en un unico equipo (M5 Max con 128 GB) y pueden variar en Apple Silicon de menos recursos.
- La longitud maxima de contexto soportada no esta documentada; las pruebas llegan a 16K tokens con caches de ventana deslizante.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/nemotron-dory1.0-4b-mlx-nvfp4
- Modelo NVIDIA base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
- Model card original bf16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Build 8-bit de NetProjects: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Build bf16 de NetProjects: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Repositorio `dory-mlx`: https://github.com/internet-projects/dory-mlx
- Libreria MLX: https://github.com/ml-explore/mlx
- NetProjects en Hugging Face: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
