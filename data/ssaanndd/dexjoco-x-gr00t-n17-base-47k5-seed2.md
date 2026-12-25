# ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed2

## Resumen

dexjoco-x-gr00t-n17-base-47k5-seed2 es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo se ha entrenado sobre el conjunto de datos DexJoCo-X, orientado a manipulacion diestra con la mano Inspire y tres tareas con acciones de 12 dimensiones (12-D action), segun indica la model card. El checkpoint corresponde al paso 47.500 de su propia ejecucion, con un batch global de 128 y un entrenamiento realizado en una unica GPU.

La relevancia de esta ficha radica en que se trata de un modelo de robotica de tipo vision-language-action (VLA) derivado de la familia GR00T de NVIDIA, con 3.144.016.000 parametros en pesos completos (aproximadamente 3,14 mil millones) y un repositorio de 12,6 GB en formato safetensors. La variante `base` corresponde a un ajuste fino directo de GR00T-N1.7, sin el modulo SaND que aparece en otras variantes de la misma coleccion, lo que permite usarla como linea base de comparacion.

El modelo esta pensado para investigacion en manipulacion robotica diestra y no para tareas de texto general. Su licencia es la NVIDIA Open Model License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (vision-language-action, derivada de nvidia/GR00T-N1.7-3B); detalles internos no disponibles |
| Parametros totales | 3.144.016.000 (aprox. 3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

Datos adicionales del repositorio: tamano de 12,6 GB, pipeline `robotics`, etiquetas `gr00t`, `dexterous-manipulation` y `dexjoco-x`. El checkpoint incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con las rutas locales sustituidas por rutas relativas.

## Arquitectura y entrenamiento

El modelo parte de nvidia/GR00T-N1.7-3B, un modelo fundacional de robotica de NVIDIA de la familia GR00T orientado a control de robots mediante vision, lenguaje y accion. La model card no detalla la arquitectura interna del backbone (tipo de transformer, mecanismo de atencion, encoder visual o tokenizador de acciones), por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. Lo que si se indica es que el checkpoint contiene el modelo completo, es decir, backbone mas cabeza de accion (action head), y que las variantes `sand` de la coleccion requieren codigo adicional de la cabeza de accion SaND, que se publicara junto con el paper; esta variante `base` no lo necesita.

El entrenamiento consiste en un ajuste fino sobre DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones. Se uso la misma receta que la variante base-47k5, con semilla de datos 2 y una sola GPU. El numero acumulado de pasos de entrenamiento desde GR00T-N1.7-3B es de 47.500, y el checkpoint publicado es el modelo final de esa ejecucion (`checkpoint-47500`). El batch global fue de 128. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La nomenclatura de la coleccion es `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde `base` indica ajuste fino plano de GR00T-N1.7 y `sand` indica la variante con SaND. Este modelo debe compararse con las lineas base emparejadas de la misma coleccion, como `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`.

## Capacidades

- Control de robotica para manipulacion diestra: genera acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Modelo vision-language-action: integra percepcion visual y consignas para producir acciones motoras, segun la naturaleza de la familia GR00T.
- Ajuste fino sobre tareas especificas: especializado en el benchmark DexJoCo-X, no en proposito general.
- Capacidad de linea base: al ser la variante `base`, sirve como referencia frente a las variantes con SaND.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles mas alla de lo implicito en la familia GR00T.

## Casos de uso

- Investigacion en manipulacion diestra: el modelo se emplea como punto de partida o linea base para experimentos de control con la mano Inspire en las tres tareas de DexJoCo-X, comparando su rendimiento con las variantes `sand` de la misma coleccion.
- Evaluacion comparativa de metodos de ajuste: al compartir receta, semilla de datos y pasos acumulados (47.500) con otras variantes de la coleccion, permite aislar el efecto de cambios en la cabeza de accion o en el metodo de entrenamiento.
- Reproduccion de experimentos: la inclusion de `experiment_cfg/` y `processor/` con las estadisticas de normalizacion facilita reproducir la inferencia con las mismas condiciones de entrenamiento.
- Desarrollo de politicas de robot en simulacion: el modelo puede integrarse en entornos de simulacion de manipulacion para generar acciones de 12-D en tareas de agarre y manipulacion con mano antropomorfa.
- Base para ajuste fino adicional: un equipo que necesite una politica inicial para una tarea de manipulacion diestra puede partir de este checkpoint y continuar el entrenamiento con sus propios datos.
- Estudio de escalado y semillas: al existir variantes con distintas semillas de datos (por ejemplo, seed 2), permite analizar la varianza del entrenamiento en tareas de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 3,14 B parametros en safetensors (12,6 GB en el repositorio) requiere del orden de 6-7 GB en FP16/BF16 solo para los pesos, mas memoria para el encoder visual y el estado de inferencia; no se documentan mediciones reales.
- GPU recomendadas: el entrenamiento se realizo en una unica GPU, pero no se especifica el modelo. No hay recomendaciones de GPU publicadas para inferencia.
- Cabe en GPU de consumo: no disponible. Por tamano de pesos es plausible en GPUs de consumo con 16 GB o mas en BF16, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al tratarse de un modelo de robotica con cabeza de accion, el despliegue depende del stack de GR00T y de las configuraciones incluidas en `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed2 (este) | 3,14 B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5 | no disponible | no disponible | no disponible | NVIDIA Open Model License (derivado) | Hugging Face |
| ssaanndd/dexjoco-x-gr00t-n17-sand-47k5 | no disponible | no disponible | no disponible | NVIDIA Open Model License (derivado) | Hugging Face (requiere codigo SaND) |
| nvidia/GR00T-N1.7-3B (modelo base) | 3 B (segun nombre) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

La comparativa se limita a los modelos de la misma coleccion y al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado a tres tareas de DexJoCo-X con la mano Inspire y acciones de 12-D; no se documenta su generalizacion a otras tareas, manos o entornos.
- Sin datos de rendimiento: no hay benchmarks publicados, por lo que no es posible verificar su calidad frente a las lineas base o a otros modelos de robotica.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en modelos VLA el riesgo se traslada a acciones erroneas o inseguras en el robot.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la NVIDIA Open Model License condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar el modelo en produccion.
- Dependencia de configuracion: la inferencia requiere usar las configuraciones y estadisticas de normalizacion de `experiment_cfg/` y `processor/`; omitirlas puede degradar el comportamiento.
- Variantes `sand`: este checkpoint es `base`; las variantes con SaND necesitan codigo adicional que aun no se ha publicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Linea base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante con SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
