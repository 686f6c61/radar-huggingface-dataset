# sliderforthewin/inkling-2-mini-metal-loop-r6

## Resumen

`inkling-2-mini-metal-loop-r6` es un adaptador LoRA de dominio especifico publicado por el usuario `sliderforthewin` sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con profundidad recurrente ("looped transformer") en el que un mismo bloque se aplica repetidamente un numero variable de veces. El adaptador anade 36,8 millones de parametros entrenables (unos 140 MB) que especializan al modelo base en una tarea muy concreta: escribir y optimizar kernels GPU en Metal Shading Language (MSL) para GPUs de Apple Silicon (M3/M4), transformando operaciones de PyTorch/MPS en shaders C++/Metal verificados en hardware.

El interes practico del proyecto no esta en la generacion de texto general, sino en la combinacion de dos ideas: por un lado, el control de profundidad recurrente permite ejecutar el modelo con distinto numero de pasadas (`t=3, 6, 9, 12`, equivalentes a 36/78/114/156 capas efectivas); por otro, la destilacion entre profundidades (LoopCD) traslada las habilidades de optimizacion aprendidas en pasadas profundas a `t=3`, de modo que la configuracion mas rapida obtiene el mismo acierto que la mas costosa. Segun la model card, el adaptador alcanza un 80,0 % (16/20) de kernels "verified-fast" en el benchmark Metal-4 `val_m4_20` con una aceleracion mediana de 6,98x frente a PyTorch MPS, y un 66,7 % (24/36) de aciertos en el primer intento en Metal-3.

Es un artefacto experimental de investigacion (0 descargas, 0 likes en el momento de la consulta) orientado a un nicho muy estrecho: desarrolladores que trabajan con inferencia y computo en Apple Silicon y quieren automatizar la generacion de kernels Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped transformer) con adaptador LoRA y controlador de profundidad recurrente; kernel Metal/MLX |
| Parametros totales | No disponible para el adaptador; 36,8 M de parametros entrenables (LoRA + controlador recurrente), ~140 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el ejemplo de servicio usa `--ctx-size 32768` |
| Tipos de cuantizacion | No disponible en el adaptador; existe un checkpoint pre-fusionado en MLX 8 bits (`Inkling-2-Mini-Metal-Loop-R6-MLX-8bit`) |
| Idiomas soportados | No disponibles (adaptador especializado en generacion de codigo MSL) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador MLX (repo de 0,1 GB); checkpoint fusionado en MLX 8 bits |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer con profundidad recurrente: en lugar de apilar capas distintas, reutiliza un bloque de capas y lo aplica varias veces. El adaptador introduce un mecanismo de profundidad variable que permite ejecutar el modelo con `{3, 6, 9, 12}` pasadas recurrentes, lo que se traduce en 36, 78, 114 y 156 capas efectivas respectivamente. Sobre esa base se entrenan 36,8 M de parametros repartidos entre adaptadores LoRA y un controlador recurrente que modula el comportamiento segun la pasada.

El entrenamiento se realizo sobre 392 ejemplos de sintesis de kernels Metal-3 y Metal-4 verificados en hardware, de los cuales 350 eran tareas verificadas como rapidas ("verified-fast"). El procedimiento clave es LoopCD, una forma de destilacion propia que entrena conjuntamente las cuatro profundidades y transfiere las habilidades de optimizacion observadas en pasadas profundas (`t=9`, `t=12`) hacia la pasada corta (`t=3`). El bucle de entrenamiento incorpora ademas retroalimentacion de un perfilador de GPU propio, `metal-xray`, que guia la reparacion de kernels que compilan pero no rinden lo suficiente. El codigo de entrenamiento, el arnes de evaluacion y el analisis de escalado de bucle estan publicados en el repositorio `jasontitus/inkling-adaptive-loop`.

## Capacidades

- Generacion de kernels GPU en Metal Shading Language (MSL) para Apple Silicon (M3/M4), a partir de operaciones PyTorch/MPS.
- Optimizacion de rendimiento de kernels: no solo escribe codigo que compila, sino que busca aceleraciones medidas frente a la implementacion MPS de referencia.
- Reparacion guiada por perfilado: el flujo de trabajo incluye ciclos de evaluacion con `metal-xray` en los que el modelo corrige kernels ya generados a partir de metricas de hardware.
- Control de profundidad de computo: la misma tarea puede resolverse con 3, 6, 9 o 12 pasadas recurrentes, intercambiando latencia por capacidad de razonamiento.
- No es un modelo de chat general ni un asistente de codigo generico: la model card indica explicitamente que todos los pesos entrenables estan especializados en generacion de kernels Metal.
- Soporte de tool calling, agentes, vision o audio: no disponible / no documentado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Optimizacion de operadores en pipelines de ML sobre Apple Silicon: el adaptador convierte una operacion PyTorch que hoy cae en MPS en un shader MSL dedicado; en el benchmark Metal-4 la aceleracion mediana reportada es de 6,98x frente a MPS, lo que lo hace adecuado para cuellos de botella de inferencia en M3/M4.
- Generacion asistida de kernels en proyectos de computo grafico: desarrolladores que necesitan escribir shaders Metal para procesamiento de imagen, simulacion o calculo numerico pueden usar el modelo como generador de primera version y luego refinar con el perfilador.
- Reparacion automatica de kernels lentos: integrado con `metal-xray`, el modelo puede recibir metricas de ocupacion, ancho de banda o latencia y proponer versiones corregidas, reduciendo el ciclo manual de perfilado y reescritura.
- Evaluacion comparativa de modelos en tareas de codigo de bajo nivel: el arnes `val_m4_20` y `val_m3_36` permite medir de forma reproducible cuantos kernels compilan, son correctos y superan el umbral de 1,05x sobre MPS, util para investigacion en destilacion de capacidades.
- Servicio local de generacion de kernels en un Mac: el checkpoint fusionado en MLX 8 bits se sirve con `mlx-serve` en local (`--ctx-size 32768`, hasta 8 peticiones concurrentes), con un rendimiento reportado de unos 103 tok/s agregados a `t=3` y x4 de concurrencia.
- Investigacion sobre profundidad adaptativa: al exponer `{3, 6, 9, 12}` pasadas, el modelo sirve como banco de pruebas para estudiar el compromiso entre capas efectivas y calidad, y para validar tecnicas de destilacion entre profundidades como LoopCD.
- Prototipado de extensiones Metal para frameworks: equipos que mantienen backends de MLX o MPS pueden generar candidatos de kernel y filtrarlos automaticamente con el arnes de verificacion en hardware.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark Metal-4 `val_m4_20` (n=20). "Try-1 Fast" indica kernels que superan 1,05x MPS en el primer intento; "Final Fast" tras el ciclo de reparacion con Metal X-Ray.

| Modelo / profundidad | Capas efectivas | Compila | Correcto | Try-1 Fast | Final Fast | Aceleracion mediana |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (8 bits, referencia externa) | 40L | 19/20 (95 %) | 18/20 (90 %) | 5/20 (25 %) | 7/20 (35,0 %) | 3,36x |
| Inkling-2-Mini stock (t=3, base) | 36L | 18/20 (90 %) | 10/20 (50 %) | 5/20 (25 %) | 9/20 (45,0 %) | 4,84x |
| Inkling-2-Mini Round 4 (t=9) | 114L | 19/20 (95 %) | 17/20 (85 %) | 14/20 (70 %) | 16/20 (80,0 %) | 5,13x |
| Inkling-2-Mini Round 6 (t=3), este adaptador | 36L | 19/20 (95 %) | 18/20 (90 %) | 14/20 (70 %) | 16/20 (80,0 %) | 6,98x |
| Inkling-2-Mini Round 6 (t=6), este adaptador | 78L | 20/20 (100 %) | 18/20 (90 %) | 13/20 (65 %) | 13/20 (65,0 %) | 6,31x |
| Inkling-2-Mini Round 6 (t=9), este adaptador | 114L | 19/20 (95 %) | 16/20 (80 %) | 13/20 (65 %) | 14/20 (70,0 %) | 5,91x |
| Inkling-2-Mini Round 6 (t=12), este adaptador | 156L | 18/20 (90 %) | 17/20 (85 %) | 11/20 (55 %) | 14/20 (70,0 %) | 4,35x |

En el benchmark held-out Metal-3 `val_m3_36` (n=36), Round 6 a `t=3` alcanza 24/36 (66,7 %) de aciertos Try-1 Fast, 11,1 puntos porcentuales por encima del record anterior del proyecto en esa plataforma. No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entorno de ejecucion: exclusivamente Apple Silicon (M3/M4) con Metal 3 o Metal 4; el adaptador y el checkpoint fusionado estan en formato MLX y no son portables a CUDA.
- VRAM/memoria unificada: no disponible de forma explicita. El adaptador ocupa ~140 MB; el checkpoint fusionado en MLX 8 bits y el base Inkling-2-Mini determinan el consumo real, que no se detalla en la informacion proporcionada.
- GPU recomendadas: GPUs integradas de Apple Silicon de la generacion M3/M4, que son el objetivo declarado del entrenamiento y de la verificacion en hardware.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no aplica a GPUs NVIDIA/AMD.
- Despliegue: `mlx-serve` para el checkpoint pre-fusionado, con flags documentados `--ctx-size 32768`, `--max-concurrent 8`, `--warmup-full`, `--no-plugins`, `--no-vision`. Para usar el adaptador sin fusion previa hay que exportarlo con `varloop_metal_train.py export --serve-passes 3`.
- Rendimiento reportado: aproximadamente 103 tok/s agregados a `t=3` con concurrencia x4; el paso a `t=3` supone un decode 2,3x mas rapido que la configuracion profunda equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `val_m4_20` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini + adaptador Round 6 (este) | 36,8 M entrenables sobre base Mini | 32 768 en el ejemplo de servicio | 16/20 Final Fast (80,0 %), 6,98x mediana | Apache-2.0 | Hugging Face, formato MLX |
| Inkling-2-Mini stock (Round 0, t=3) | Base Mini | No disponible | 9/20 Final Fast (45,0 %), 4,84x mediana | No disponible en la informacion | Hugging Face |
| Inkling-2-Mini Round 4 (t=9) | Base Mini + adaptador previo | No disponible | 16/20 Final Fast (80,0 %), 5,13x mediana | No disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (8 bits, referencia externa) | ~35 B | No disponible | 7/20 Final Fast (35,0 %), 3,36x mediana | No disponible en la informacion | Referencia externa en la model card |

La comparativa no es homogenea: Qwen4-35B-A3B es un modelo generalista unas 11 veces mayor usado como linea base externa, mientras que los tres Inkling son la misma familia con distintos adaptadores. El dato relevante es que el adaptador Round 6 a `t=3` iguala el acierto de Round 4 a `t=9` con un tercio de las capas efectivas y una aceleracion mediana un 36 % superior.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador solo sirve para generar y optimizar kernels Metal; usarlo como asistente general o para otros lenguajes produce resultados fuera de su dominio de entrenamiento.
- Dependencia del modelo base: no es un modelo autonomo; requiere descargar y cargar `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador o el checkpoint fusionado.
- Dependencia de plataforma: requiere Apple Silicon con Metal 3/4 y la libreria MLX; no hay soporte documentado para CUDA, ROCm ni CPU.
- Datos de entrenamiento reducidos: 392 ejemplos verificados en hardware es un conjunto pequeno, por lo que la generalizacion a patrones de kernel no vistos en el conjunto de entrenamiento no esta garantizada.
- Evaluacion con muestras pequenas: los benchmarks tienen n=20 y n=36, de modo que diferencias de uno o dos casos equivalen a varios puntos porcentuales y la incertidumbre estadistica es alta.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo de codigo, puede producir shaders que compilan pero son incorrectos o inseguros; la verificacion en hardware y el perfilado con `metal-xray` son parte obligatoria del flujo.
- Sesgos y multilingue: no hay informacion sobre sesgos ni sobre capacidades en idiomas distintos del contexto de codigo.
- Licencia: Apache-2.0 permite uso comercial, pero deben revisarse tambien las condiciones del modelo base y de las herramientas asociadas.
- Madurez: repositorio con 0 descargas y 0 likes, actualizado en diciembre de 2026; es un artefacto de investigacion sin soporte comunitario documentado.
- La model card incluye avisos y ejemplos de despliegue que deben tratarse como documentacion del autor, no como instrucciones verificadas de forma independiente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint fusionado MLX 8 bits: https://huggingface.co/sliderforthewin/Inkling-2-Mini-Metal-Loop-R6-MLX-8bit
- Checkpoint Round 4: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Checkpoint Round 5: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r5
- Codigo de entrenamiento y evaluacion: https://github.com/jasontitus/inkling-adaptive-loop
- Perfilador GPU Metal X-Ray: https://github.com/jasontitus/metal-xray
- Adaptadores relacionados citados en la model card: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B, https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next, https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
