# sliderforthewin/inkling-2-mini-metal-loop-r4

## Resumen

Inkling-2-Mini Metal Loop Adapter (Round 4) es un adaptador LoRA con controlador recurrente entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `sliderforthewin`. Su proposito concreto es la sintesis y optimizacion de kernels de GPU para Metal, el framework de computacion en GPU de Apple Silicon. El adaptador anade 36,8 millones de parametros entrenables (140 MB en formato safetensors de MLX) sobre el modelo base y permite variar la profundidad efectiva del modelo en tiempo de inferencia sin cambiar los pesos.

La innovacion principal es el escalado de bucles en tiempo de prueba (test-time loop scaling): el mismo conjunto de pesos puede ejecutarse con 3, 6 o 9 pasadas recurrentes, lo que corresponde a 36, 78 o 114 capas efectivas. Segun la model card, esta variacion produce mejoras estrictamente monotonicas en la tasa de kernels verificados como rapidos, del 55,0 % al 65,0 % y al 80,0 % sobre el benchmark interno Metal-4 (n=20), sin ningun cambio de pesos entre configuraciones.

El modelo esta pensado para un nicho muy especifico: desarrolladores que trabajan con MLX y Metal en Apple Silicon y necesitan generar kernels GPU correctos y optimizados. No es un modelo de proposito general, sino un adaptador de especializacion sobre un modelo base del que no se dispone de especificaciones detalladas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA + controlador recurrente (looped transformer) sobre Inkling-2-Mini; profundidad variable por pasadas recurrentes |
| Parametros totales | 36.777.984 parametros entrenables en el adaptador; parametros del modelo base no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX; el modelo base se cita en 8-bit en la comparativa con Qwen4-35B-A3B, pero no se detalla el esquema del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo `adapter.safetensors` de 140 MB |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini` (revision `ed40e7da625f594fc9c4990f5f66be24873c22d7`) e introduce un esquema de transformer con bucles (looped transformer) de profundidad variable. Los grupos de parametros entrenados son `attn` (rango 32, alpha 32), `coda_attn` (rango 16, alpha 16), `controllers` (adaptadores de bucle, escalares de mezcla y RMSNorms) y `queries`. Con 3, 6 o 9 pasadas recurrentes se obtienen 36, 78 o 114 capas efectivas respectivamente, reutilizando los mismos pesos.

El entrenamiento se realizo localmente en MLX sobre memoria unificada de Apple Silicon, con 2 epocas, `grad_accum=8`, tasa de aprendizaje de 2e-5 a 2e-6 y 36 actualizaciones totales. El objetivo combina entropia cruzada multi-profundidad con la perdida LoopCD (`loopcd_loss_weight = 0.2`, `loopcd_omega = 0.5`) evaluada de forma conjunta en las profundidades 3, 6 y 9. El corpus consta de 304 ejemplos de sintesis de kernels Metal-3 y Metal-4 verificados como rapidos, mas ejemplos de reparacion iterativa con Metal X-Ray, con 24 ejemplos reservados para validacion. No se especifica el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset.

## Capacidades

- Sintesis de kernels de GPU para Metal en Apple Silicon, con verificacion de compilacion y correccion funcional.
- Optimizacion iterativa de kernels mediante el flujo Metal X-Ray, que repara kernels hasta alcanzar umbrales de velocidad (`>1.05×` sobre MPS).
- Escalado de profundidad en tiempo de inferencia: el mismo adaptador puede servirse con `--passes 3`, `--passes 6` o `--passes 9`.
- Generacion de codigo especializado en el ecosistema MLX/Metal.
- Razonamiento multi-paso implicito a traves de las pasadas recurrentes (mayor profundidad efectiva con los mismos pesos).
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingues en la informacion disponible.

## Casos de uso

- Generacion de kernels Metal para operaciones personalizadas: el adaptador produce kernels compilables y funcionalmente correctos (19/20 en compilacion y hasta 18/20 en correccion con `t=6`), lo que permite acelerar prototipado de operadores en proyectos MLX.
- Optimizacion de rendimiento de kernels existentes: el flujo Metal X-Ray repara iterativamente kernels hasta superar 1.05× respecto a MPS, con una tasa verificada del 80 % a `t=9`, adecuado para pipelines de ajuste fino de rendimiento.
- Integracion en flujos de desarrollo en Apple Silicon: al ejecutarse en MLX sobre memoria unificada, puede desplegarse en estaciones de trabajo Mac sin GPU dedicada, usando `mlx-serve` con la profundidad de pasadas deseada.
- Exploracion de arquitecturas de profundidad adaptativa: investigadores pueden comparar el comportamiento del mismo modelo a 36, 78 y 114 capas efectivas para estudiar el escalado de bucles en tiempo de prueba.
- Generacion de codigo de bajo nivel para Metal Shading Language en tareas de computo cientifico o procesamiento de imagenes sobre GPU de Apple.
- Evaluacion comparativa de modelos pequenos frente a modelos grandes: el adaptador sirve como referencia para medir la eficiencia de parametros en tareas de sintesis de kernels (80 % de tasa verificada frente al 35 % de un modelo ~11× mayor segun la model card).

## Benchmarks y rendimiento

Resultados sobre el benchmark interno Metal-4 (`val_m4_20`, n=20) segun la model card:

| Modelo / configuracion | Profundidad efectiva | Compila | Correcto | Try-1 rapido (`>1.05×` MPS) | Rapido final tras X-Ray | Aceleracion mediana |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (8-bit) | — | 19/20 | 18/20 (90 %) | 5/20 (25 %) | 7/20 (35,0 %) | 3,36× |
| Inkling-2-Mini stock (`t=3`) | 36L | 16/20 | 12/20 (60 %) | 5/20 (25 %) | 9/20 (45,0 %) | 2,65× |
| Round 4 (`t=3`) | 36L | 19/20 | 15/20 (75 %) | 10/20 (50 %) | 11/20 (55,0 %) | 6,02× |
| Round 4 (`t=6`) | 78L | 19/20 | 18/20 (90 %) | 9/20 (45 %) | 13/20 (65,0 %) | 3,40× |
| Round 4 (`t=9`) | 114L | 19/20 | 17/20 (85 %) | 14/20 (70 %) | 16/20 (80,0 %) | 5,13× |

La NLL de validacion en held-out mejora de forma monotona con la profundidad: 0,29989 (`t=3`) → 0,28606 (`t=6`) → 0,28564 (`t=9`). La model card reporta una ganancia de +25,0 puntos porcentuales atribuible solo al bucle latente y una tasa verificada 2,29× superior a la de Qwen4-35B-A3B (8-bit) en el mismo benchmark. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el adaptador ocupa 140 MB y se carga sobre los pesos del modelo base en memoria unificada.
- GPU: disenado para Apple Silicon con Metal (memoria unificada); el entrenamiento se realizo localmente en un Mac con MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo base (capacidad exacta no disponible).
- Despliegue: `mlx-serve` con `--passes 3|6|9`, o fusion mediante `varloop_metal_train.py --export-only` para generar un modelo MLX independiente.
- Latencia y throughput: no disponibles; la profundidad de pasadas (3, 6 o 9) afecta directamente al coste computacional por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Metal-4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Metal Loop Round 4 (este) | 36,8 M entrenables sobre base | no disponible | 80,0 % rapido final (`t=9`) | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini stock | no disponible | no disponible | 45,0 % rapido final (`t=3`) | no disponible | Hugging Face |
| Qwen4-35B-A3B (8-bit) | ~35B (MoE, activos no disponibles) | no disponible | 35,0 % rapido final | no disponible | no disponible |

La comparativa se limita al benchmark interno de la model card; no hay datos de benchmarks estandar que permitan una comparacion mas amplia. Las cifras de parametros y contexto de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para sintesis de kernels Metal; su rendimiento en tareas generales de lenguaje o codigo no esta documentado.
- Corpus de entrenamiento muy pequeno (304 ejemplos) y solo 36 actualizaciones, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al benchmark interno.
- Evaluacion sobre un unico benchmark propietario (`val_m4_20`, n=20) con 24 ejemplos de validacion; la significacion estadistica de las diferencias es limitada.
- Dependencia del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones, licencia e idiomas no se detallan en la informacion disponible.
- Posible riesgo de alucinacion en la generacion de codigo Metal, mitigado parcialmente por el flujo de verificacion y reparacion X-Ray, pero no eliminado.
- Requiere el repositorio `jasontitus/inkling-adaptive-loop` y herramientas MLX especificas; no es un modelo autonomo servible con vLLM, llama.cpp o TGI.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones del modelo base.
- No se documentan sesgos, cobertura idiomatica ni comportamiento fuera del dominio Metal.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de entrenamiento: https://github.com/jasontitus/inkling-adaptive-loop
- Resultados de escalado de bucles: https://github.com/jasontitus/inkling-adaptive-loop/blob/main/LOOP_SCALING_RESULTS.md
- Script de entrenamiento y fusion: https://github.com/jasontitus/inkling-adaptive-loop/blob/main/varloop_metal_train.py
