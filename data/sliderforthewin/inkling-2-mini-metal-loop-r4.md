# sliderforthewin/inkling-2-mini-metal-loop-r4

## Resumen

Inkling-2-Mini Metal Loop Adapter (Round 4) es un adaptador LoRA con controlador recurrente de profundidad variable desarrollado por el usuario sliderforthewin sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador entrena el modelo base para una tarea muy concreta: escribir y optimizar kernels de computo en Metal Shading Language (MSL) para GPU de Apple Silicon (M3/M4), guiado por el perfilador `metal-xray`. No es un modelo de proposito general ni un asistente conversacional.

La propuesta tecnica clave es el escalado monotono de profundidad en tiempo de inferencia sobre los mismos pesos: el adaptador introduce un controlador recurrente que permite ejecutar el modelo base con 3, 6 o 9 pasadas de bucle (profundidad efectiva de 36L, 78L y 114L respectivamente) sin cambiar los pesos. En el benchmark de validacion `val_m4_20` (n=20), la tasa de kernels verificados como rapidos sube de 55,0% en `t=3` a 65,0% en `t=6` y 80,0% en `t=9`, con un incremento de +25,0 puntos porcentuales atribuible solo al bucle latente.

El adaptador ocupa unos 140 MB (36,8 M de parametros entrenables) y se distribuye en formato MLX safetensors con licencia Apache 2.0. Es relevante ahora porque demuestra que un adaptador pequeno sobre un modelo compacto puede superar en una tarea de nicho a referencias externas mucho mayores (se reporta 80,0% frente a 35,0% de `Qwen4-35B-A3B` en 8 bits en el mismo benchmark), lo que abre la puerta a especializacion barata de modelos en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + controlador recurrente sobre transformer con profundidad recurrente (looped transformer) del modelo base |
| Parametros totales | 36.777.984 parametros entrenables en el adaptador (140 MB); parametros totales del modelo base: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors MLX sin cuantizar; el modelo base podria cuantizarse, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (`adapter.safetensors`) + metadatos en `adapter.json` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini` (revision `ed40e7da625f594fc9c4990f5f66be24873c22d7`), un transformer con mecanismo de profundidad recurrente. El adaptador anade grupos de parametros entrenables en `attn` (rango 32, alpha 32), `coda_attn` (rango 16, alpha 16), `controllers` (adaptadores de bucle, escalares de mezcla y RMSNorms) y `queries`, sumando 36.777.984 parametros. El controlador recurrente permite ejecutar el bloque transformer varias veces por token, de modo que la profundidad efectiva pasa de 36 capas (`t=3`) a 78 (`t=6`) y 114 (`t=9`) sin duplicar pesos.

El entrenamiento se realizo localmente en MLX sobre memoria unificada de Apple Silicon, con 2 epocas, acumulacion de gradiente 8, tasa de aprendizaje de 2e-5 a 2e-6 y 36 actualizaciones totales. La funcion de perdida combina entropia cruzada multi-profundidad con `loopcd_loss_weight = 0.2` y `loopcd_omega = 0.5` sobre las pasadas `{3, 6, 9}`. El corpus consta de 304 ejemplos verificados como rapidos de sintesis y reparacion iterativa de kernels Metal-3 y Metal-4 (con 24 ejemplos de validacion reservados). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Sintesis de kernels de computo en Metal Shading Language (MSL) para GPU de Apple Silicon (M3/M4).
- Optimizacion iterativa de kernels guiada por el perfilador `metal-xray`.
- Razonamiento recurrente ajustable en tiempo de inferencia: 3, 6 o 9 pasadas de bucle sobre los mismos pesos.
- Generacion de codigo especifico de dominio (shaders Metal), no codigo generalista.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el bucle recurrente no equivale a un agente).
- Capacidades multilingues: no disponible.
- Capacidades especiales: escalado monotono de profundidad en test time; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Optimizacion de kernels Metal en proyectos de ML en Apple Silicon: el adaptador puede generar y reparar shaders MSL para operaciones de atencion, normalizacion o GEMM, usando `metal-xray` como guia iterativa. Es adecuado porque fue entrenado exactamente en ese dominio con 304 ejemplos verificados.
- Porting de kernels CUDA a Metal: el modelo puede proponer una implementacion MSL funcional que luego se valida y perfile; la tasa de compilacion reportada es de 19/20 en `t=3`, `t=6` y `t=9`.
- Ajuste de rendimiento de shaders existentes: dado un kernel que compila pero no supera el baseline de MPS, el adaptador sugiere transformaciones (vectorizacion, uso de threadgroups, reduccion de accesos a memoria) guiadas por el perfilado.
- Integracion en un pipeline de compilacion local: el adaptador se puede fusionar en un modelo MLX independiente y servir con `mlx-serve` a profundidades de 3, 6 o 9 pasadas, lo que permite elegir entre latencia y calidad segun el caso.
- Generacion de kernels para benchmarks de GPU: util para construir suites de evaluacion de rendimiento en M3/M4, con la ventaja de que el modelo produce codigo verificable y compilable.
- Prototipado de operadores personalizados en aplicaciones de vision o audio en macOS/iOS: el adaptador puede proponer shaders para kernels de convolucion, pooling o transformadas, que luego se integran en el proyecto.

## Benchmarks y rendimiento

Resultados reportados en el benchmark de validacion `val_m4_20` (n=20), con los mismos pesos entre `t=3`, `t=6` y `t=9`:

| Modelo / configuracion | Profundidad efectiva | Compila | Correcto | Rapido en intento 1 (>1,05x MPS) | Rapido final (tras X-Ray) | Speedup mediano |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B` (8 bits, referencia externa) | 40L | 19/20 | 18/20 (90%) | 5/20 (25%) | 7/20 (35,0%) | 3,36x |
| `Inkling-2-Mini` stock (`t=3`, base) | 36L | 16/20 | 12/20 (60%) | 5/20 (25%) | 9/20 (45,0%) | 2,65x |
| `Inkling-2-Mini` Round 4 (`t=3`) | 36L | 19/20 | 15/20 (75%) | 10/20 (50%) | 11/20 (55,0%) | 6,02x |
| `Inkling-2-Mini` Round 4 (`t=6`) | 78L | 19/20 | 18/20 (90%) | 9/20 (45%) | 13/20 (65,0%) | 3,40x |
| `Inkling-2-Mini` Round 4 (`t=9`) | 114L | 19/20 | 17/20 (85%) | 14/20 (70%) | 16/20 (80,0%) | 5,13x |

La NLL de validacion reservada mejora de forma monotona con la profundidad: 0,29989 (`t=3`), 0,28606 (`t=6`) y 0,28564 (`t=9`). El autor reporta una ganancia de +25,0 puntos porcentuales atribuible solo al bucle latente y una tasa verificada como rapida 2,29x superior a la referencia `Qwen4-35B-A3B` en 8 bits, con aproximadamente 11x menos parametros.

## Requisitos de hardware

- VRAM: el adaptador ocupa 140 MB; el requisito real depende del modelo base `Inkling-2-Mini`, cuyo tamano no se detalla en la informacion disponible. La inferencia esta pensada para memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon M3/M4 (el adaptador se entrena y evalua en GPU Metal de Apple Silicon). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo base; el tamano minimo de memoria no esta documentado.
- Opciones de despliegue: MLX con `mlx-serve` (tras fusionar el adaptador con `varloop_metal_train.py --export-only`) o carga directa del adaptador con `varloop_metal_train.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras absolutas; el autor menciona que la version Round 6 (`sliderforthewin/inkling-2-mini-metal-loop-r6`) decodifica 2,3x mas rapido, lo que sugiere que la Round 4 tiene margen de mejora en ese aspecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `val_m4_20` (rapido final) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Inkling-2-Mini` Round 4 (`t=9`) | ~36,8M adaptador + base | No disponible | 80,0% | Apache 2.0 | Hugging Face (MLX) |
| `Inkling-2-Mini` stock | Base `Inkling-2-Mini` | No disponible | 45,0% | No disponible | Hugging Face |
| `Qwen4-35B-A3B` (8 bits) | 35B (MoE) | No disponible | 35,0% | No disponible | Referencia externa citada |
| `Inkling-2-Mini` Round 6 | Adaptador Round 4 ampliado | No disponible | 80,0% en `t=3` segun el autor | Apache 2.0 | Hugging Face (MLX) |

La comparativa se limita al benchmark de kernels Metal-4 reportado por el autor; no hay datos de MMLU, HumanEval ni GSM8K para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de dominio especifico: entrenado exclusivamente para kernels Metal en Apple Silicon; no es un asistente conversacional ni un modelo de codigo generalista.
- Corpus de entrenamiento muy pequeno (304 ejemplos), lo que limita la generalizacion fuera de las familias de kernels Metal-3 y Metal-4.
- Riesgo de alucinacion en APIs de Metal y en detalles de sintaxis MSL no cubiertos por el corpus; los kernels generados deben compilarse y verificarse antes de usarse.
- Dependencia de `metal-xray` para el ciclo de reparacion iterativa; sin ese perfilador, la tasa de acierto puede degradarse.
- La evaluacion se realiza sobre 20 ejemplos reservados, una muestra pequena que no permite extraer conclusiones estadisticamente robustas.
- Licencia Apache 2.0 en el adaptador, pero la licencia y las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Requiere hardware Apple Silicon y el stack MLX; no hay soporte documentado para CUDA ni para servidores x86.
- El autor recomienda la version Round 6 como checkpoint mas reciente, por lo que Round 4 es un punto intermedio de la serie.
- No se documentan idiomas soportados ni longitud de contexto; ambos datos son necesarios para evaluar su idoneidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint mas reciente (Round 6): https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Repositorio de entrenamiento y scripts: https://github.com/jasontitus/inkling-adaptive-loop
- Resultados de escalado de bucle: https://github.com/jasontitus/inkling-adaptive-loop/blob/main/LOOP_SCALING_RESULTS.md
- Perfilador metal-xray: https://github.com/jasontitus/metal-xray
- Adaptadores generalistas de la misma serie: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next, https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
