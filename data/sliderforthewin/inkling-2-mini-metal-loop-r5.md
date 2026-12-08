# sliderforthewin/inkling-2-mini-metal-loop-r5

## Resumen

Inkling-2-Mini Metal Loop Adapter (Round 5) es un adaptador LoRA con controlador recurrente de profundidad variable entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario sliderforthewin y esta orientado especificamente a la sintesis de kernels GPU para Metal-3 y Metal-4 en Apple Silicon, asi como a la optimizacion iterativa mediante un mecanismo denominado X-Ray. El adaptador anade 36,8 millones de parametros entrenables (140 MB) sobre el modelo base y se distribuye en formato MLX safetensors.

La propuesta tecnica se apoya en un transformer con profundidad recurrente (looped transformer): el mismo bloque se ejecuta un numero variable de pasadas (t=3, t=6 o t=9) segun la exportacion, lo que permite intercambiar coste computacional por calidad de generacion sin cambiar los pesos. El adaptador incorpora un controlador recurrente que modula el estado entre pasadas, ademas de las matrices LoRA propiamente dichas.

Es relevante ahora porque aborda un nicho poco cubierto: la generacion y reparacion automatica de kernels Metal verificados en hardware real, con un corpus de 356 ejemplos verificados y una mejora documentada del 55% al 80% en la metrica val_m4_20 entre las rondas 3 y 4. La ronda 5 anade compactacion segura de contexto en el primer turno y una asignacion mas robusta de trayectorias multi-pasada para profundidades 6p y 9p.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) y adaptador LoRA + controlador recurrente sobre Inkling-2-Mini |
| Parametros totales | No disponible para el adaptador (36,8 M entrenables); el modelo base no especifica cifra en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio con mlx-serve (ctx-size 32768) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (adapter.safetensors, 140 MB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre thinkingmachines/Inkling-2-Mini y anade dos componentes: matrices LoRA de bajo rango y un controlador recurrente que gestiona el estado entre pasadas del bloque repetido. La profundidad de bucle es configurable en la exportacion (t=3, t=6 o t=9), de modo que un mismo conjunto de pesos puede desplegarse con distinto coste de inferencia. El entrenamiento se realizo en MLX sobre memoria unificada de Apple Silicon con 2 epocas, grad_accum=8, learning rate de 1,5e-5 con decaimiento a 2e-6, 36 actualizaciones totales, loopcd_loss_weight=0,2 y loopcd_omega=0,5, alcanzando un pico de memoria de 83,4-90,7 GiB (frente a 108,1 GiB en la ronda 4).

El corpus de entrenamiento son 356 ejemplos verificados en hardware Metal-3 y Metal-4 (frente a 304 en la ronda 4), incluyendo kernels con cero victorias recien desbloqueados y trazas de reparacion X-Ray. La ronda 5 introduce una asignacion multipasada endurecida: el 75% de las trayectorias de reparacion de 2 turnos con etiqueta `::xray_opt` se dirigen a t=6 y t=9, con topes de longitud de 4480 tokens para 6p y 3584 para 9p. Tambien incorpora compactacion MSL del primer turno identica en entrenamiento y evaluacion, y guias explicitas de reescritura algoritmica para kernels lentos pero correctos (por debajo de 0,95x de velocidad). Las metricas de validacion NLL reportadas son 0,3030 para t=3, 0,2894 para t=6 y 0,2907 para t=9.

## Capacidades

- Generacion de kernels GPU en Metal Shading Language para Metal-3 y Metal-4 sobre Apple Silicon.
- Reparacion iterativa de kernels mediante trayectorias X-Ray de dos turnos con etiquetas `::xray_opt`.
- Optimizacion de velocidad: reescritura algoritmica guiada para kernels correctos pero lentos (por debajo de 0,95x).
- Profundidad de computo variable: el mismo adaptador puede exportarse a t=3, t=6 o t=9 pasadas segun el equilibrio calidad/coste deseado.
- Decodificacion por lotes: el ejemplo de servicio con mlx-serve usa max-concurrent 4 y reporta +48,6% de tokens por segundo agregados frente a concurrencia 1.
- Compactacion de contexto segura para el lexer en el primer turno, pensada para mantener la validez sintactica del codigo MSL.
- Capacidades generales heredadas del modelo base Inkling-2-Mini: no disponibles en detalle en la informacion proporcionada.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Sintesis de kernels Metal en produccion: el adaptador genera kernels MSL para Metal-3 y Metal-4 entrenados sobre ejemplos verificados en hardware, lo que reduce el ciclo de prueba y error al partir de patrones que ya compilaron y ejecutaron correctamente.
- Reparacion automatica de kernels fallidos: las trayectorias X-Ray de dos turnos permiten al modelo diagnosticar un kernel que no compila o no pasa validacion y reescribirlo en un segundo turno, con topes de longitud calibrados para no truncar el contexto de reparacion.
- Optimizacion de rendimiento de kernels correctos: cuando un kernel funciona pero rinde por debajo de 0,95x, el adaptador aplica guias de reescritura algoritmica para sustituir la implementacion por una mas eficiente.
- Pipeline de CI para shaders en proyectos Apple: el adaptador puede integrarse en un flujo que compile, valide y mida kernels automaticamente, usando la exportacion a t=3 para iteraciones rapidas y a t=9 para la version final.
- Asistente de desarrollo en Xcode o editores con backend MLX: al ejecutarse en Apple Silicon con memoria unificada, el adaptador puede servirse localmente con mlx-serve y dar sugerencias de kernels sin salir del equipo del desarrollador.
- Investigacion sobre transformers recurrentes: el controlador de profundidad y las metricas NLL por profundidad (t=3, t=6, t=9) permiten estudiar el compromiso entre pasadas y calidad en una tarea concreta de generacion de codigo.
- Servicio por lotes en un Mac Studio: con decodificacion concurrente x4 y +48,6% de throughput agregado, es viable atender varias peticiones de generacion de kernels en paralelo en una sola maquina.

## Benchmarks y rendimiento

| Metrica | t=3 | t=6 | t=9 |
|---|---|---|---|
| NLL de validacion | 0,3030 | 0,2894 | 0,2907 |

| Metrica | Ronda 3 | Ronda 4 | Ronda 5 |
|---|---|---|---|
| val_m4_20 | 55% | 65% (80% en la referencia del campeon verificado) | No disponible |
| Ejemplos de entrenamiento | No disponible | 304 | 356 |
| Pico de memoria de entrenamiento | No disponible | 108,1 GiB | 83,4-90,7 GiB |

| Metrica de servicio | Valor |
|---|---|
| Aceleracion con decodificacion por lotes x4 | +48,6% tokens/s agregados frente a concurrencia 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el adaptador pesa 140 MB, pero requiere cargar el modelo base Inkling-2-Mini completo; la cifra del modelo base no esta disponible en la informacion proporcionada.
- Entrenamiento verificado en Apple Silicon con memoria unificada, con pico de 83,4-90,7 GiB, lo que implica equipos de gama alta tipo Mac Studio con 96 GB o mas.
- Inferencia sobre Apple Silicon mediante MLX y kernels Metal; no se documenta soporte para GPU NVIDIA en esta informacion.
- Opciones de despliegue: mlx-serve con ctx-size 32768, max-concurrent 4 y warmup-full; exportacion previa del pack fusionado con varloop_metal_train.py a la profundidad deseada (t=3, t=6 o t=9).
- Cabe en GPU de consumo: no disponible; el requisito de memoria unificada para entrenamiento excluye equipos de consumo, y para inferencia depende del modelo base.
- Latencia y throughput: solo se reporta la mejora relativa del +48,6% con decodificacion por lotes x4; valores absolutos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Metal Loop Adapter r5 | 36,8 M entrenables sobre Inkling-2-Mini | 32.768 tokens (configuracion de servicio) | LoRA con profundidad recurrente para kernels Metal | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini Metal Loop Adapter r4 | No disponible | No disponible | Igual, ronda anterior con 304 ejemplos | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Modelo base sin adaptador | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en kernels Metal para Apple Silicon; su utilidad fuera de ese dominio no esta documentada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-08), por lo que no hay validacion independiente de la comunidad.
- El modelo base Inkling-2-Mini no expone en esta informacion sus especificaciones de parametros, contexto nativo ni licencia, lo que impide evaluar el coste real de despliegue.
- Los benchmarks reportados son internos (val_m4_20, NLL por profundidad) y no comparables con evaluaciones estandar; no hay datos de MMLU, HumanEval ni GSM8K.
- El entrenamiento se realizo con solo 36 actualizaciones y 2 epocas sobre 356 ejemplos, un regimen muy corto que puede limitar la generalizacion fuera de los patrones del corpus.
- El pico de memoria de entrenamiento de 83,4-90,7 GiB restringe el reentrenamiento a equipos Apple de gama alta.
- Riesgo de alucinacion en la generacion de kernels: el modelo puede producir codigo MSL sintacticamente plausible pero no verificado; se recomienda validacion en hardware antes de produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base, no disponible en esta informacion.
- El ejemplo de servicio fija ctx-size 32768; contextos mayores no estan documentados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ronda 4 verificada: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r4
- Codigo y benchmarks: https://github.com/jasontitus/inkling-adaptive-loop
- Resultados de escalado de bucle: LOOP_SCALING_RESULTS.md dentro del repositorio anterior
