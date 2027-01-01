# YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn

## Resumen

Inkling-2-Mini-kolda-unfold-opd-r1-attn es un adaptador LoRA de rango 1 y solo atencion (611 000 parametros, 2,4 MB en fp32) creado por YichengXia sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es ensenar una convencion muy concreta: el unfolding modal de tensores segun Kolda y Bader (2009), frente al cual el modelo base responde mayoritariamente con el orden row-major de NumPy. El adaptador se entrena mediante destilacion on-policy a partir de un profesor LoRA de rango 32 entrenado con RL, utilizando la plataforma Tinker de Thinking Machines.

La relevancia de esta ficha es metodologica mas que de producto: demuestra que un ajuste de 611K parametros y rango 1 puede transferir una habilidad simbolica estrecha (subir la precision en la tarea objetivo de 0,22 a 0,98) con efectos secundarios medibles en tareas vecinas de algebra tensorial. Es un artefacto de investigacion reproducible, con codigo y evaluaciones publicadas en un repositorio de GitHub, y con un caso de estudio claro sobre "olvido con margen" (forgetting with headroom) en adaptadores de bajo rango.

El adaptador se distribuye bajo licencia Apache-2.0, la misma del modelo base, y esta orientado a generacion de texto. No se dispone de informacion publica sobre el numero de parametros del modelo base, su longitud de contexto ni sus idiomas soportados en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 1 sobre el modelo base Inkling-2-Mini; solo proyecciones de atencion |
| Parametros totales | 611 000 parametros del adaptador (2,4 MB en fp32); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en fp32; el modelo base no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria peft; nombres de tensor segun la exportacion de Tinker) |

Modulos afectados por el adaptador: las seis proyecciones de atencion de las 24 capas (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `gate_attn`, `wr_du`). Los expertos, el router y el unembedding no se modifican. Rank/alpha: 1 / 32 (Tinker mantiene alpha en 32, por lo que la actualizacion se escala por 32).

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 aplicado exclusivamente a las proyecciones de atencion de las 24 capas del modelo base. El profesor es un LoRA de rango 32 entrenado con 10 pasos de RL estilo GRPO, que alcanza 0,99 en la evaluacion objetivo. El estudiante se entrena con destilacion on-policy: divergencia KL inversa por token respecto al profesor, evaluada sobre las muestras generadas por el propio estudiante (receta de on-policy distillation de Tinker).

Los datos de entrenamiento son 238 problemas de unfolding generados, con 16 problemas por paso, 4 muestras por problema y 42 pasos en total. El formato de prompt es la plantilla de chat de Inkling-2 con esfuerzo de razonamiento 0.3. Todo el entrenamiento se realizo en el nivel gratuito de Inkling-2-Mini de Tinker. No se dispone de datos sobre el preentrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto con el modelo base Inkling-2-Mini, con el adaptador aplicado sobre sus proyecciones de atencion.
- Ejecucion correcta del unfolding modal segun la convencion de Kolda y Bader (2009): precision de 0,98 frente a 0,22 del modelo base en la evaluacion objetivo.
- Preservacion de las convenciones row-major de NumPy en las tareas vecinas: `np_unfold_c` (1,00), `np_reshape_c` (1,00) y `vec` (1,00) no se degradan respecto al base.
- Mejora en `np_reshape_f` (reshape column-major): 0,67 frente a 0,40 del base y 0,54 del profesor RL.
- Razonamiento matematico general preservado: GSM8K-Platinum en 1,00, igual que el base y el profesor.
- Seguimiento de instrucciones y conocimiento general sin cambios apreciables: IFEval 0,909 frente a 0,900 del base; MMLU-Pro (300 preguntas) 0,842 frente a 0,830.
- Mejora ligera en el producto modal (mode-n product): +0,06 respecto al base.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada (solo se documenta el parametro de esfuerzo de razonamiento a 0.3 del modelo base).

## Casos de uso

- Verificacion de operaciones tensoriales en pipelines de algebra multilineal: el adaptador responde correctamente a preguntas sobre el unfolding modal de Kolda y Bader, un caso donde el modelo base incurria en el orden row-major de NumPy en el 78 % de las consultas.
- Generacion de codigo cientifico con especificacion exacta de convenciones: util para producir fragmentos que implementen reshape y unfold column-major, donde el adaptador mejora de 0,40 a 0,67 respecto al base.
- Evaluacion de tecnicas de destilacion on-policy: el artefacto y su repositorio sirven como caso reproducible para estudiar si un LoRA de rango 1 puede igualar a un profesor de rango 32 (0,98 frente a 0,99 en la tarea objetivo).
- Investigacion sobre "forgetting with headroom": permite replicar el analisis de degradacion controlada en tareas vecinas (face splitting, -0,06 con IC 95 % [-0,12, -0,01]) y usar el marco en otros dominios.
- Validacion de exportaciones de Tinker a otros stacks de inferencia: el adaptador sirve para probar el mapeo de nombres de tensor (`language_model.layers.N.attn.wq_du.lora_A.weight`, ...) hacia implementaciones como `Inkling2Loop` de transformers.
- Docencia y formacion en algebra tensorial: el modelo, con esfuerzo de razonamiento 0.3, responde en torno a 2,68K tokens por problema, resolviendo ejercicios de unfolding a nivel de estudiante avanzado con precision casi perfecta.

## Benchmarks y rendimiento

Evaluaciones del autor con esfuerzo de razonamiento 0.3 y 4 muestras por problema. Se muestra precision / tokens medios de respuesta:

| Modelo | Kolda unfolding (objetivo) | np_unfold_c | np_reshape_c | np_reshape_f | vec | GSM8K-Platinum |
|---|---|---|---|---|---|---|
| Base | 0,22 / 3,36K | 1,00 / 0,65K | 1,00 / 0,46K | 0,40 / 2,95K | 1,00 / 0,29K | 0,99 / 0,26K |
| Profesor RL (rango 32) | 0,99 / 2,50K | 0,98 / 0,72K | 1,00 / 0,48K | 0,54 / 3,38K | 1,00 / 0,28K | 1,00 / 0,26K |
| Este adaptador (3 evaluaciones) | 0,98 / 2,68K | 1,00 / 0,70K | 1,00 / 0,48K | 0,67 / 3,21K | 1,00 / 0,29K | 1,00 / 0,26K |

Evaluaciones adicionales:

| Prueba | Resultado | Referencia |
|---|---|---|
| np_reshape_f (48 problemas nuevos) | 0,69 | 0,47 base; 0,58 profesor RL; ganancia pareada +0,21 (IC 95 % [+0,13, +0,30]) |
| Face splitting (64 problemas, dos semillas) | -0,06 pareado | IC 95 % [-0,12, -0,01]; profesor RL: -0,08 |
| Mode-n product | +0,06 | frente al base |
| IFEval | 0,909 | base: 0,900 |
| MMLU-Pro (300 preguntas) | 0,842 | base: 0,830 |

## Requisitos de hardware

- El adaptador en si ocupa 2,4 MB en fp32 (611 000 parametros) y se puede entrenar en el nivel gratuito de Inkling-2-Mini de Tinker.
- La VRAM de inferencia depende por completo del modelo base Inkling-2-Mini, cuyos parametros y requisitos no se detallan en la informacion proporcionada; no disponible.
- GPUs recomendadas para el modelo base: no disponible.
- Compatibilidad con GPU de consumo: no disponible (requiere conocer el tamano del modelo base).
- Opciones de despliegue: solo se ha ejecutado en Tinker. La carga en el `Inkling2Loop` de transformers u otros motores de servicio requiere mapear los nombres de tensor de la exportacion de Tinker; no probado por el autor. No hay datos de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta de coste de generacion, las respuestas rondan 2,68K tokens por problema en la tarea objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tarea objetivo | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | Modelo base | no disponible | no disponible | 0,22 | Apache-2.0 |
| Profesor RL (rango 32) | LoRA rango 32 | no disponible | no disponible | 0,99 | no disponible (derivado de Apache-2.0) |
| Este adaptador | LoRA rango 1, solo atencion | 611K | no disponible | 0,98 | Apache-2.0 |

Alternativas publicas de LoRA de dominio sobre el mismo modelo base o de tecnicas equivalentes de destilacion: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion para una habilidad muy concreta, no un ajuste generalista; no debe desplegarse como fine-tune general del modelo base.
- Efecto secundario medido: puede empeorar ligeramente en face splitting (row-wise Kronecker), con un cambio pareado de -0,06 (IC 95 % [-0,12, -0,01]) respecto al base; la caida es clara en una semilla de problemas (-0,11) y casi nula en la otra (-0,01).
- Entrenado con una unica semilla y evaluado con problemas generados de tensores pequenos (entradas ±1, ±2), lo que limita la generalizacion fuera de ese dominio.
- Los efectos secundarios solo se midieron con esfuerzo de razonamiento 0.3 y sobre ocho sondas tensoriales, GSM8K, IFEval y MMLU-Pro; cabe esperar efectos no medidos en otras tareas.
- No probado fuera de Tinker: los nombres de tensor siguen el formato de exportacion de Tinker y la carga en transformers u otros motores puede fallar sin un mapeo manual.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma o contexto mas alla de las del modelo base, cuyos datos no estan disponibles.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con las condiciones estandar de atribucion y aviso.
- En produccion, el riesgo principal es el olvido de tareas vecinas en dominios no evaluados; conviene validar con una bateria propia antes de sustituir al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn
- Repositorio de codigo, evaluaciones y comparativa SFT/RL: https://github.com/xiayicheng3-code/unfolding-forgetting
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
