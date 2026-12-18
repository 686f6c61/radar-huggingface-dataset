# sliderforthewin/inkling-2-mini-metal-loop-r5

## Resumen

inkling-2-mini-metal-loop-r5 es un adaptador LoRA especializado publicado por el usuario sliderforthewin sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo completo, sino un conjunto de pesos de adaptación (36,8 M de parámetros entrenables, 140 MB en formato safetensors) que se fusiona con el modelo base para dotarlo de una capacidad muy concreta: la síntesis y optimización iterativa de kernels de cómputo en Metal Shading Language (MSL) para GPU de Apple Silicon (generaciones M3 y M4).

La relevancia del adaptador reside en su enfoque de "recurrent-depth" o transformer con bucle: el modelo puede ejecutar un número variable de pasadas internas (`t=3`, `t=6` o `t=9`) sobre el mismo bloque, y el adaptador incluye un controlador recurrente que decide la profundidad óptima según la tarea. Se entrenó con 356 ejemplos verificados en hardware real, incluyendo trazas de reparación guiadas por el perfilador metal-xray, y está pensado para integrarse en flujos de trabajo de optimización de shaders, no para conversación general ni programación genérica.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el propio autor indica que existe un checkpoint posterior (Round 6) que lo sustituye. La licencia es Apache 2.0 y la librería de referencia es MLX, lo que restringe su uso práctico al ecosistema de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + controlador recurrente sobre transformer con bucle (recurrent-depth / looped transformer) del modelo base Inkling-2-Mini |
| Parametros totales | 36,8 M de parametros entrenables en el adaptador (140 MB); parametros totales del modelo fusionado no disponibles |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--ctx-size 32768` |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors MLX; no se documentan cuantizaciones GGUF/INT4/INT8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `adapter.safetensors` de 140 MB |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini`, un transformer con mecanismo de profundidad recurrente ("looped transformer"): en lugar de apilar capas distintas, un mismo bloque se ejecuta varias veces (`t` pasadas) y el adaptador añade un controlador recurrente que modula la profundidad. El adaptador LoRA se entrena de forma conjunta con ese controlador para que el modelo aprenda a asignar más pasadas (`t=6`, `t=9`) a tareas de optimización difíciles y menos (`t=3`) a tareas sencillas, con una pérdida específica de control de profundidad (`loopcd_loss_weight=0.2`, `loopcd_omega=0.5`).

El entrenamiento se realizó íntegramente en MLX sobre memoria unificada de Apple Silicon, con `epochs=2`, `grad_accum=8`, tasa de aprendizaje de `1.5e-5` a `2e-6` y `total_updates=36`. El corpus de entrenamiento son 356 ejemplos de kernels MSL verificados en hardware Metal-3 y Metal-4, incluyendo kernels "0-Win" recién desbloqueados y trazas de reparación de metal-xray. La asignación de pasadas en el entrenamiento es 75 % para `t ≥ 6` y 25 % para `t=3`, con topes de longitud por pasada (`6p ≤ 4480`, `9p ≤ 3584`) para evitar el hambre de ejemplos largos. El pico de memoria durante el entrenamiento fue de 83,4–90,7 GiB, frente a 108,1 GiB en la ronda anterior.

## Capacidades

- Generación y optimización de kernels MSL (Metal Shading Language) para GPU Apple M3 y M4, con foco en rendimiento medido en hardware real.
- Optimización iterativa guiada por perfilado: el adaptador consume trazas de metal-xray y produce reescrituras de kernel orientadas a velocidad (`ALGORITHMIC_SPEED_REWRITE` para kernels correctos pero lentos, `<0,95×`).
- Razonamiento recurrente de profundidad variable: el controlador selecciona entre `t=3`, `t=6` y `t=9` pasadas según la dificultad de la tarea.
- Compactación segura de turnos (lexer-safe turn-1 compaction) para mantener la coherencia sintáctica del código MSL entre iteraciones.
- No está orientado a chat general ni a programación genérica; el autor lo restringe explícitamente a kernels Metal.
- Soporte de tool calling, agentes multi-paso, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Optimización de shaders de cómputo en proyectos de ML local sobre Mac: el adaptador reescribe kernels MSL lentos en versiones más rápidas usando las trazas de metal-xray como entrada, lo que permite iterar sobre el rendimiento de operaciones como atención, normalización o GEMM sin salir del ecosistema Apple.
- Integración en pipelines de CI para Apple Silicon: al exportar el adaptador fusionado a una profundidad fija (`--passes 9`) y servirlo con `mlx-serve`, se puede automatizar la generación de variantes de kernel y validarlas contra umbrales de velocidad antes de fusionarlas en la rama principal.
- Reparación automática de kernels que fallan la verificación: el corpus de entrenamiento incluye trazas de reparación de metal-xray, de modo que el adaptador puede recibir un kernel con errores de compilación o resultados incorrectos y proponer una versión corregida.
- Exploración de profundidad recurrente en investigación: el controlador recurrente y las métricas de NLL por profundidad (`t=3`: 0,3030; `t=6`: 0,2894; `t=9`: 0,2907) permiten estudiar el compromiso entre coste computacional y calidad en tareas de síntesis de código.
- Generación de kernels "0-Win" para operaciones nuevas: el adaptador se entrenó con kernels que no tenían una implementación previa conocida, por lo que sirve para producir primeras versiones funcionales de operaciones MSL personalizadas.
- Evaluación comparativa de adaptadores de la misma serie: al compartir modelo base y formato, se puede comparar Round 4, Round 5 y Round 6 en el mismo banco de pruebas para medir la ganancia de cada ronda de entrenamiento.
- Servicio por lotes con decodificación agrupada: el ejemplo de despliegue con `--max-concurrent 4` y `--warmup-full` reporta un +48,6 % de tokens por segundo agregados frente a concurrencia 1, útil para procesar lotes de kernels en una estación de trabajo Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas internas de validación del adaptador:

| Metrica | Valor |
|---|---|
| NLL de validacion a t=3 | 0,3030 |
| NLL de validacion a t=6 | 0,2894 |
| NLL de validacion a t=9 | 0,2907 |
| Throughput con decodificacion x4 | +48,6 % tok/s agregados frente a c=1 |
| Pico de memoria de entrenamiento | 83,4–90,7 GiB (frente a 108,1 GiB en Round 4) |

El autor menciona que el checkpoint posterior Round 6 alcanza "80,0 % @ 6,98×" en `t=3`, pero no se detalla la métrica exacta ni el conjunto de evaluación en la información disponible.

## Requisitos de hardware

- VRAM/unified memory para inferencia: no disponible de forma explícita; el adaptador pesa 140 MB y se fusiona con el modelo base, cuyo tamaño no se indica en la información proporcionada.
- GPU recomendadas: Apple Silicon de generación M3 y M4, que son el objetivo declarado del entrenamiento (kernels Metal-3 y Metal-4). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada suficiente para el modelo base fusionado; la cifra concreta de memoria necesaria no está disponible.
- Opciones de despliegue: `mlx-serve` con `--ctx-size 32768 --max-concurrent 4 --warmup-full`; exportación previa con `varloop_metal_train.py --export-only --passes {3,6,9}`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se reporta un +48,6 % de tokens por segundo agregados con decodificación agrupada x4 frente a concurrencia 1; no se dan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-metal-loop-r5 | 36,8 M entrenables (adaptador LoRA) | No disponible | Adaptador de síntesis de kernels MSL para Apple Silicon | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| inkling-2-mini-metal-loop-r6 | No disponible | No disponible | Misma serie, con `{3p, 6p, 9p, 12p}` y autodestilación | Apache 2.0 (según la serie) | Hugging Face; recomendado por el autor |
| inkling-2-mini-metal-loop-r4 | No disponible | No disponible | Ronda anterior, corpus de 304 ejemplos | Apache 2.0 (según la serie) | Hugging Face |
| Looped-Qwen4-35B-A3B | No disponible | No disponible | Adaptador de razonamiento y código de propósito general | No disponible | Hugging Face |
| Looped-Qwen3.8-27B | No disponible | No disponible | Adaptador de razonamiento y código de propósito general | No disponible | Hugging Face |

La comparación con modelos de propósito general no es directa: este adaptador está especializado en kernels Metal y depende del modelo base Inkling-2-Mini, por lo que su rendimiento fuera de ese dominio no es comparable con adaptadores generalistas de la misma serie.

## Limitaciones y advertencias

- Dominio muy restringido: el autor advierte explícitamente de que no es un modelo de chat ni de programación general; usarlo fuera de kernels MSL para Apple Silicon producirá resultados pobres.
- Checkpoint obsoleto: el propio autor indica que Round 6 lo sustituye; se recomienda evaluar Round 6 antes de desplegar Round 5 en producción.
- Dependencia de hardware: el adaptador está entrenado y pensado para Metal-3 y Metal-4 (M3/M4); no hay evidencia de que funcione en otras GPU ni en CPU.
- Dependencia de ecosistema: la librería es MLX y el formato de pesos es safetensors MLX; no se documentan exportaciones a GGUF, ONNX ni otras rutas de despliegue.
- Riesgo de alucinación en código: como cualquier modelo generativo de código, puede producir kernels MSL sintácticamente válidos pero semánticamente incorrectos; el propio flujo de entrenamiento incluye verificación en hardware, por lo que se recomienda validar siempre los kernels generados antes de usarlos.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; el corpus de entrenamiento parece centrado en inglés y código.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener sus propias condiciones que no se detallan en la información disponible; conviene revisar la licencia del modelo base antes de uso comercial.
- Repositorio con muy poca tracción (0 descargas, 1 like) y creado en diciembre de 2026; la documentación y el soporte de la comunidad son limitados.
- El tamaño del modelo base y su contexto efectivo no se documentan en la información disponible, lo que dificulta estimar requisitos de memoria y latencia en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint posterior recomendado (Round 6): https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Checkpoint anterior (Round 4): https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Repositorio de código y benchmarks: https://github.com/jasontitus/inkling-adaptive-loop
- Perfilador metal-xray: https://github.com/jasontitus/metal-xray
- Adaptadores generalistas de la misma serie: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next, https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
