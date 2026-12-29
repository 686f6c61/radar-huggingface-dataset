# YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn

## Resumen

Inkling-2-Mini-kolda-unfold-opd-r1-attn es un adaptador LoRA de rango 1 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario YichengXia. Su objetivo es ensenar una convencion muy concreta de algebra tensorial: el unfolding de modo-n segun Kolda y Bader (2009), frente al criterio row-major de NumPy que el modelo base aplica por defecto. El adaptador tiene 611.000 parametros y ocupa 2,4 MB en fp32.

El entrenamiento se realizo mediante destilacion on-policy desde un profesor LoRA de rango 32 previamente entrenado con 10 pasos de RL estilo GRPO, usando la plataforma Tinker de Thinking Machines. El adaptador se limita a las seis proyecciones de atencion de las 24 capas del modelo base; los expertos, el router y el unembedding no se tocan. La evaluacion declara una precision del 0,98 en la tarea objetivo (Kolda unfolding) frente al 0,22 del modelo base, manteniendo sin cambios las tareas donde NumPy row-major es correcto.

Es relevante como ejemplo reproducible de destilacion on-policy sobre un adaptador diminuto para corregir un comportamiento puntual sin degradar capacidades generales, aunque se trata de un artefacto de investigacion muy acotado y no de un fine-tune de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rank-1 sobre modelo base Inkling-2-Mini (adaptador PEFT) |
| Parametros totales | 611.000 parametros del adaptador (modelo base: no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en fp32, 2,4 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con alpha 32 (en Tinker alpha se mantiene en 32, de modo que la actualizacion se escala por 32). Se aplica unicamente a las seis proyecciones de atencion de las 24 capas del modelo base (wq_du, wk_dv, wv_dv, wo_ud, gate_attn y wr_du); expertos, router y unembedding quedan intactos, lo que indica que el modelo base es de arquitectura MoE.

El entrenamiento consistio en destilacion on-policy: se optimiza la KL inversa por token frente a un profesor LoRA de rango 32 ya entrenado con 10 pasos de RL estilo GRPO (que alcanza 0,99 en la evaluacion objetivo), usando muestras generadas por el propio estudiante. Los datos son 238 problemas de unfolding generados, con 16 por paso, 4 muestras por problema y 42 pasos totales. El formato de prompt emplea la plantilla de chat de Inkling-2 con reasoning effort 0.3. Todo el entrenamiento se ejecuto en el tier gratuito de Inkling-2-Mini de Tinker.

## Capacidades

- Generacion de texto sobre el modelo base Inkling-2-Mini, orientada a tareas de algebra tensorial.
- Ejecucion correcta del unfolding de modo-n segun Kolda y Bader (2009), con precision reportada de 0,98.
- Mantenimiento de tareas vecinas donde el criterio row-major de NumPy es correcto (np_unfold_c, np_reshape_c, vec) y de evaluacion general (GSM8K-Platinum, 1,00).
- Razonamiento con control de esfuerzo (reasoning effort 0.3 en el formato de chat de Inkling-2).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni multilingue especificas del adaptador.

## Casos de uso

- Generacion de codigo de algebra tensorial: el adaptador corrige la salida del modelo base para que implemente el unfolding de modo-n segun Kolda y Bader en lugar de aplicar el row-major por defecto de NumPy.
- Investigacion en destilacion on-policy: sirve como caso reproducible para estudiar como un LoRA de rango 1 puede transferir una convencion concreta desde un profesor RL sin tocar los expertos ni el resto de pesos.
- Evaluacion de forgetting tras fine-tuning: el modelo permite medir si un adaptador diminuto conserva cinco sondas de indexado tensorial y 48 items de GSM8K-Platinum.
- Pipelines de verificacion de algebras numericas: se puede integrar como componente que transforma especificaciones de reshaping en codigo consistente con la convencion Kolda.
- Docencia y material didactico sobre tensor decomposition: el modelo puede explicar y generar ejemplos de unfolding de modo-n en foros o notebooks.
- Experimentos de transferencia de convenciones entre tareas: al mantener el rendimiento en np_reshape_f (0,69 frente a 0,47 del base), resulta util para probar cuantos cambios de convencion comparte una misma representacion.
- Plataforma de pruebas en Tinker: como adaptador exportado por tinker checkpoint push-hf, sirve para validar flujos de carga y exportacion en esa infraestructura.

## Benchmarks y rendimiento

Evaluacion con reasoning effort 0.3 y 4 muestras por problema. Formato: precision / tokens medios de respuesta.

| Modelo | Kolda unfolding (objetivo) | np_unfold_c | np_reshape_c | np_reshape_f | vec | GSM8K-Platinum |
|---|---|---|---|---|---|---|
| Base | 0,22 / 3,36K | 1,00 / 0,65K | 1,00 / 0,46K | 0,40 / 2,95K | 1,00 / 0,29K | 0,99 / 0,26K |
| Profesor RL | 0,99 / 2,50K | 0,98 / 0,72K | 1,00 / 0,48K | 0,54 / 3,38K | 1,00 / 0,28K | 1,00 / 0,26K |
| Este adaptador (3 evals) | 0,98 / 2,68K | 1,00 / 0,70K | 1,00 / 0,48K | 0,67 / 3,21K | 1,00 / 0,29K | 1,00 / 0,26K |

En 48 problemas nuevos de np_reshape_f (column-major reshape), el adaptador obtiene 0,69 frente a 0,47 del base y 0,58 de su propio profesor, con longitudes de respuesta equivalentes. El incremento emparejado sobre el base es de +0,21 con intervalo de confianza al 95% de [+0,13, +0,30].

## Requisitos de hardware

- No se especifican requisitos de VRAM del adaptador; este ocupa 2,4 MB en fp32 y requiere cargar el modelo base Inkling-2-Mini, cuyas dimensiones y requisitos de memoria no estan disponibles en la informacion proporcionada.
- No hay datos sobre GPU recomendadas ni si cabe en GPU de consumo.
- Despliegue verificado unicamente en Tinker; la exportacion usa nombres de tensor propios de Tinker (p. ej. language_model.layers.N.attn.wq_du.lora_A.weight) que no se han probado en Inkling2Loop de transformers ni en otros servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-kolda-unfold-opd-r1-attn | LoRA rank-1 sobre MoE | 611.000 (adaptador) | no disponible | Kolda unfolding 0,98 | Apache-2.0 | Hugging Face (0 descargas) |
| Profesor RL (rank-32) | LoRA rank-32 sobre Inkling-2-Mini | no disponible | no disponible | Kolda unfolding 0,99 | Apache-2.0 | solo referencia en model card |
| Inkling-2-Mini | Modelo base MoE | no disponible | no disponible | Kolda unfolding 0,22; GSM8K-Platinum 0,99 | Apache-2.0 | Hugging Face (thinkingmachines) |

No se dispone de informacion sobre modelos alternativos de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- Objeto de investigacion para una habilidad muy concreta; no es un fine-tune de proposito general.
- Entrenado con una sola semilla y evaluado con problemas generados de tensores pequenos (entradas ±1, ±2).
- La afirmacion de "no forgetting" solo se ha medido con cinco sondas de indexado tensorial y 48 items de GSM8K.
- Solo se ha ejecutado en Tinker; la carga en transformers (Inkling2Loop) u otros stacks requiere mapear los nombres de los tensores y no ha sido probada.
- Riesgo de alucinacion en tareas fuera del ambito del adaptador no evaluado de forma especifica.
- Advertencia de licencia: el adaptador y el modelo base son Apache-2.0, pero el modelo base puede tener condiciones adicionales no detalladas aqui; no hay datos de idiomas soportados.
- Cero descargas y cero likes en el momento de la ficha, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio con codigo y evaluaciones: https://github.com/xiayicheng3-code/unfolding-forgetting
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
