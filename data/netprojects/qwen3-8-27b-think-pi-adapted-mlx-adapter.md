# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter

## Resumen

Este repositorio contiene un adaptador LoRA en formato mlx-lm para Apple Silicon, derivado del adaptador `harness-hub/Qwen3.8-27B-think-pi-adapted` (revision `c85fad6`) y publicado por NetProjects (Internet Projects Ltd). No es un modelo completo: es un conjunto de pesos de adaptacion (638 MB, 256 modulos LoRA, rango 32, escala 2.0) que se aplica sobre una build MLX de `Qwen/Qwen3.8-27B` para obtener un agente de programacion afinado con razonamiento activado.

El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programacion pi, con razonamiento activado, esfuerzo de razonamiento xhigh y un limite de salida de 32.768 tokens. Su relevancia practica es que mantiene las puntuaciones de SWE-bench Pro y Terminal-Bench 2.1 del adaptador base mientras reduce de forma notable el numero de tokens de salida (en torno a un 42 % menos de media en SWE-bench Pro y un 35 % menos en Terminal-Bench 2.1), lo que abarata y acelera el razonamiento en produccion.

Al ser un adaptador MLX, su uso esta restringido a hardware Apple Silicon con `mlx-lm` (>= 0.32.2). Para despliegues en un solo archivo listo para ejecutar, el autor recomienda las builds fusionadas en 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B (256 modulos: q, k, v, o de las 16 capas de atencion completa; gate, up, down de las 64 capas) |
| Parametros totales | No disponible (el adaptador pesa 638 MB; el modelo base tiene 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion del adaptador (el limite de salida documentado es de 32.768 tokens) |
| Tipos de cuantizacion | Adaptador en float32 transpuesto al layout de mlx-lm; builds fusionadas disponibles en 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato de adaptador de mlx-lm (safetensors); builds fusionadas en formato MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de 27B parametros con 64 capas, de las cuales 16 son de atencion completa. Los modulos LoRA cubren las proyecciones q, k, v y o de esas 16 capas de atencion completa y las proyecciones gate, up y down de las 64 capas, con rango 32 y escala 2.0. Los pesos originales en float32 se transpusieron al layout de mlx-lm sin modificaciones numericas: segun la model card, cada actualizacion de modulo equivale exactamente a `2.0 · B @ A` del archivo original de harness-hub.

El entrenamiento se realizo con aprendizaje por refuerzo mediante AsyncGRPO en TRL, dentro del agente de programacion pi, con razonamiento activado, esfuerzo xhigh y un tope de 32.768 tokens de salida. Se publico el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150. El adaptador es la variante con razonamiento activado de `Qwen3.8-27B-pi-adapted`; la model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado (etiquetas think), configurable mediante `enable_thinking`.
- Programacion y tareas de agente de codigo: edicion de repositorios, resolucion de tareas tipo SWE-bench Pro y Terminal-Bench 2.1.
- Llamada a herramientas (tool calling): la model card verifica que, con el chat template incluido y el razonamiento desactivado, el modelo produce una llamada a herramienta bien formada.
- Razonamiento multi-paso dentro de un bucle de agente (pi), con un presupuesto de salida de hasta 32.768 tokens.
- Capacidad multimodal imagen-texto a texto, segun el pipeline declarado (`image-text-to-text`) del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion autonomo en local: el adaptador se sirve con `mlx_lm.server` y se conecta a pi para resolver tareas de edicion de codigo en repositorios, aprovechando que el checkpoint fue entrenado especificamente en ese bucle de agente.
- Reduccion de coste en pipelines de razonamiento: al mantener las puntuaciones de SWE-bench Pro y Terminal-Bench 2.1 con un 35-42 % menos de tokens de salida, resulta adecuado para entornos donde el coste por tarea o la latencia del razonamiento son limitantes.
- Desarrollo asistido en portatiles Apple Silicon: con un modelo base MLX en 4 bits (16,3 GB) o 6 bits (23,1 GB) y el adaptador de 638 MB, se puede ejecutar en Mac con 32-36 GB de memoria unificada sin depender de la nube.
- Evaluacion y comparacion de adaptadores: al cargarse sobre una unica build base de Qwen3.8-27B, permite activar y desactivar el adaptador para comparar el comportamiento con y sin ajuste sin duplicar el modelo.
- Automatizacion de tareas de terminal: el adaptador esta evaluado en Terminal-Bench 2.1 (87 tareas), por lo que encaja en agentes que ejecutan comandos y corrigen errores de forma iterativa.
- Prototipado de asistentes con llamada a herramientas: la verificacion funcional con razonamiento desactivado muestra que puede usarse como backend de tool calling en aplicaciones conversacionales ligeras.

## Benchmarks y rendimiento

Resultados publicados por harness-hub bajo pi, con razonamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

Segun harness-hub, las diferencias de puntuacion no son significativas y los tres se consideran equivalentes; la ventaja de think-pi es la eficiencia: aproximadamente un 42 % menos de tokens de salida de media (35 % en mediana) en SWE-bench Pro y un 35 % menos en Terminal-Bench 2.1 respecto a pi-adapted con razonamiento activado.

Metricas de las builds fusionadas publicadas por NetProjects:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K | Memoria Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,8 % | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,0 % | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |

## Requisitos de hardware

- Hardware: exclusivamente Apple Silicon (MLX). No es ejecutable en GPU NVIDIA ni en CPU convencional mediante este formato.
- Memoria: con la build base en 4 bits, el adaptador anade 638 MB; la memoria pico con prompt de 8K es de 17,1 GB (4 bits), 23,4 GB (6 bits) y 29,7 GB (8 bits).
- Mac recomendados: 32 GB+ para 4 bits, 36 GB+ para 6 bits y 48 GB+ para 8 bits, segun el autor.
- Verificacion realizada en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- Despliegue: `mlx_lm.generate`, API de Python con `mlx_lm.load` y servidor con `mlx_lm.server` (requiere `mlx-lm>=0.32.2`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter | Adaptador LoRA MLX | 638 MB sobre base de 27B | No disponible | SWE-bench Pro 76,5 %; Terminal-Bench 2.1 57,5 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| harness-hub/Qwen3.8-27B-think-pi-adapted | Adaptador LoRA original | No disponible | No disponible | Mismos resultados que el adaptador MLX | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | Adaptador LoRA con razonamiento desactivado | No disponible | No disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 59,8 % | Apache-2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit | Build fusionada MLX | 27B (23,1 GB en 6 bits) | No disponible | GSM8K 46/50; 98,8 % mismo siguiente token que bf16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere una build MLX de `Qwen/Qwen3.8-27B` y la libreria `mlx-lm` (>= 0.32.2); sin el modelo base no puede ejecutarse.
- Restriccion de plataforma: solo funciona en Apple Silicon; no hay soporte para CUDA, ROCm ni despliegues en servidores x86.
- Es un adaptador de rango 32 con escala 2.0; los pesos estan en float32 y el rendimiento depende de la cuantizacion del modelo base elegido.
- El checkpoint publicado es el paso 90 de un entrenamiento RL; la model card no detalla sesgos, datos de entrenamiento ni riesgos de alucinacion especificos.
- Las diferencias de puntuacion frente a los adaptadores hermanos no son estadisticamente significativas segun el autor; la ventaja principal es la reduccion de tokens de salida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Licencia Apache-2.0, permisiva para uso comercial, heredada de Qwen3.8-27B y del adaptador de harness-hub; el archivo NOTICE debe conservarse.
- NetProjects no esta afiliada a Hugging Face, harness-hub ni Alibaba.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Adaptador hermano sin razonamiento: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build fusionada 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build fusionada 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build fusionada 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
