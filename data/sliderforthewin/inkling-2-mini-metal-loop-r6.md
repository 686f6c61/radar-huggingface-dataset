# sliderforthewin/inkling-2-mini-metal-loop-r6

## Resumen

Inkling-2-Mini Metal Loop Adapter (Round 6) es un adaptador LoRA con controlador recurrente entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario `sliderforthewin` y su proposito es dotar al modelo base de profundidad recurrente variable: el adaptador permite ejecutar el transformer con 3, 6, 9 o 12 pasadas recurrentes, lo que equivale a 36, 78, 114 o 156 capas efectivas, segun el esfuerzo de computo que se quiera invertir en cada generacion.

El adaptador tiene 36,8 millones de parametros entrenables (140 MB en formato safetensors de MLX) y esta especializado en la sintesis de kernels de GPU para Metal 3 y Metal 4, incluyendo reparacion de kernels mediante una tecnica denominada Metal X-Ray. Se entreno sobre 392 ejemplos verificados en hardware, de los cuales 350 son tareas verificadas como rapidas.

La relevancia de esta version (Round 6) radica en que la autodestilacion desde las pasadas profundas hacia la configuracion `t=3` (36 capas efectivas) permite igualar el mejor registro historico del autor en Metal 4 (80,0% de kernels finales rapidos, 16/20) con una decodificacion aproximadamente 2,3 veces mas rapida. El adaptador esta publicado bajo licencia Apache 2.0 y se ejecuta exclusivamente sobre el stack MLX/Metal de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA + controlador recurrente sobre transformer con profundidad recurrente variable (modelo base Inkling-2-Mini) |
| Parametros totales | 36,8 M entrenables en el adaptador (140 MB); parametros del modelo base no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servido documentada (`--ctx-size 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante LoRA y anade un controlador recurrente que permite variar el numero de pasadas del transformer en tiempo de inferencia: 3, 6, 9 o 12 pasadas, correspondientes a 36, 78, 114 y 156 capas efectivas. El entrenamiento se realizo de forma conjunta sobre las cuatro profundidades, de modo que un unico adaptador puede exportarse a cualquiera de ellas con el flag `--serve-passes` de la herramienta `varloop_metal_train.py`.

La innovacion central es LoopCD (Loop Consistency Distillation), una autodestilacion que transfiere los comportamientos de optimizacion aprendidos en las pasadas profundas (hasta `t=12`) hacia la configuracion superficial `t=3`. El conjunto de entrenamiento consta de 392 ejemplos de sintesis de kernels para Metal 3 y Metal 4 verificados en hardware, con 350 tareas verificadas como rapidas, incluyendo ejemplos de reparacion de kernels con Metal X-Ray. Los metadatos de validacion (`adapter.json`) reportan NLL de 0,3043 en `t=3`, 0,2906 en `t=6`, 0,2916 en `t=9` y 0,2919 en `t=12`. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion y sintesis de codigo de kernels de GPU para Metal 3 y Metal 4, con verificacion en hardware.
- Reparacion de kernels fallidos mediante el flujo Metal X-Ray del autor.
- Razonamiento iterativo con profundidad de computo configurable: mas pasadas recurrentes implican mayor esfuerzo de razonamiento por token.
- Autodestilacion funcional: la configuracion `t=3` reproduce gran parte del rendimiento de las configuraciones profundas.
- Servido como endpoint compatible con el stack `mlx-serve`, con soporte de hasta 4 peticiones concurrentes en la configuracion documentada.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Sintesis de kernels Metal en produccion: el adaptador genera kernels personalizados para Metal 3 y Metal 4 y los valida contra hardware real; en la evaluacion retenida alcanza un 95% de compilacion correcta en `t=3` y un 100% en `t=6`.
- Reparacion automatizada de kernels: el flujo Metal X-Ray permite tomar un kernel que falla y regenerarlo hasta obtener una version correcta y rapida, con una tasa final de exito del 80% en Metal 4 a `t=3`.
- Optimizacion de rendimiento en pipelines de ML: con una mediana de aceleracion de 6,98x sobre los kernels resueltos, el modelo es adecuado para sustituir implementaciones lentas en etapas de preprocesado o postprocesado sobre Apple Silicon.
- Despliegue local en Mac con MLX: el adaptador se sirve con `mlx-serve` sobre Apple Silicon con contexto de 32.768 tokens, lo que permite integrarlo en herramientas de desarrollo locales sin dependencia de la nube.
- Ajuste del coste computo-calidad: al poder exportar el mismo adaptador a `t=3`, `t=6`, `t=9` o `t=12`, un equipo puede elegir la profundidad segun el presupuesto de latencia, por ejemplo `t=3` para generacion interactiva y `t=6` para maxima tasa de compilacion.
- Investigacion sobre profundidad recurrente: el adaptador y el repositorio asociado permiten reproducir los experimentos de escalado de pasadas y estudiar el efecto de LoopCD sobre modelos transformer pequenos.

## Benchmarks y rendimiento

Resultados en el conjunto retenido Metal 4 (`val_m4_20`, n=20) publicados en la model card:

| Modelo / profundidad | Capas efectivas | Compila | Correcto | Rapido a la primera | Rapido final (tras X-Ray) | Aceleracion mediana |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (8-bit) | 40L | 19/20 (95%) | 18/20 (90%) | 5/20 (25%) | 7/20 (35,0%) | 3,36x |
| Round 0 stock (`t=3`) | 36L | 18/20 (90%) | 10/20 (50%) | 5/20 (25%) | 9/20 (45,0%) | 4,84x |
| Round 4 (`t=9`) | 114L | 19/20 (95%) | 17/20 (85%) | 14/20 (70%) | 16/20 (80,0%) | 5,13x |
| Round 6 (`t=3`), este adaptador | 36L | 19/20 (95%) | 18/20 (90%) | 14/20 (70%) | 16/20 (80,0%) | 6,98x |
| Round 6 (`t=6`), este adaptador | 78L | 20/20 (100%) | 18/20 (90%) | 13/20 (65%) | 13/20 (65,0%) | 6,31x |
| Round 6 (`t=9`), este adaptador | 114L | 19/20 (95%) | 16/20 (80%) | 13/20 (65%) | 14/20 (70,0%) | 5,91x |
| Round 6 (`t=12`), este adaptador | 156L | 18/20 (90%) | 17/20 (85%) | 11/20 (55%) | 14/20 (70,0%) | 4,35x |

En el conjunto retenido Metal 3 (`val_m3_36`, n=36) la configuracion `t=3` alcanza 24/36 (66,7%) de kernels rapidos a la primera, 11,1 puntos porcentuales por encima del registro historico anterior del autor. La evaluacion de la segunda vuelta de Metal 3 figura como en curso en la model card. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el adaptador ocupa 140 MB y el modelo base completo debe residir en memoria unificada. El repo tiene un tamano total de 0,1 GB.
- GPU: exclusivamente Apple Silicon con soporte Metal 3 o Metal 4; no hay soporte documentado para GPU NVIDIA o AMD.
- GPU de consumo: el despliegue esta pensado para Mac con memoria unificada; no se especifican modelos concretos de chip ni minimos de memoria.
- Despliegue: `mlx-serve` con el exportador `varloop_metal_train.py` del repositorio `jasontitus/inkling-adaptive-loop`; comandos documentados con `--ctx-size 32768`, `--max-concurrent 4`, `--warmup-full`, `--no-plugins` y `--no-vision`.
- Latencia y throughput: aproximadamente 103 tok/s agregados a `t=3` con 4 peticiones concurrentes; la decodificacion es unas 2,3 veces mas rapida que en `t=9`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Metal 4 (rapido final) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Metal Loop R6 (`t=3`) | 36,8 M entrenables (adaptador) | 32.768 tokens | 16/20 (80,0%), 6,98x | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini Metal Loop R4 (`t=9`) | adaptador de la ronda 4 | no disponible | 16/20 (80,0%), 5,13x | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini stock (`t=3`) | modelo base sin adaptador | no disponible | 9/20 (45,0%), 4,84x | no disponible | Hugging Face |
| Qwen4-35B-A3B (8-bit) | 35 B totales (MoE) | no disponible | 7/20 (35,0%), 3,36x | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros adaptadores de sintesis de kernels Metal para ampliar la tabla.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado unicamente para sintesis y reparacion de kernels Metal 3 y Metal 4; su rendimiento en tareas generales de texto o codigo no esta documentado.
- Dependencia del modelo base: requiere `thinkingmachines/Inkling-2-Mini` y el stack MLX; no es un modelo autonomo ni funciona fuera de Apple Silicon.
- Sesgo de evaluacion: los conjuntos retenidos son pequenos (n=20 en Metal 4, n=36 en Metal 3) y proceden del mismo dominio de entrenamiento, por lo que la extrapolacion a otros tipos de kernels es incierta.
- Riesgo de alucinacion en codigo: como todo generador de codigo, puede producir kernels sintacticamente validos pero semanticamente incorrectos; la model card asume verificacion en hardware como parte del flujo.
- Idioma: no se documentan capacidades multilingues ni el comportamiento en castellano.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la evaluacion de la segunda vuelta de Metal 3 esta en curso; conviene tratar los resultados como preliminares.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no figura en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint Round 4: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Checkpoint Round 5: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r5
- Repositorio con codigo, resultados y graficas: https://github.com/jasontitus/inkling-adaptive-loop
- Resultados de escalado de pasadas: `LOOP_SCALING_RESULTS.md` en el repositorio anterior
