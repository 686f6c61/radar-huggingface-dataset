# ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-50k

## Resumen

`dexjoco-gr00t-n17-sand-temporal-actexp-50k` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, afinado por el usuario ssaanndd sobre el benchmark DexJoCo para manipulación diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. El modelo combina el backbone congelado de GR00T-N1.7-3B con un action expert entrenado adicionalmente durante 30k pasos mediante la técnica SaND (inverse PCA con beta 0.02 y warp `sine_soft`) y un calendario temporal sobre grupos de chunks de 4 pasos.

El checkpoint corresponde al paso 30000 de su propia ejecución, lo que suma 50k pasos acumulados desde el modelo base. Se publica en formato safetensors con el modelo completo (backbone más cabeza de acción) y un repositorio de 12,6 GB. Su relevancia radica en que documenta una receta reproducible de ajuste fino para control robótico diestro con un método de regularización de acciones (SaND) que puede compararse contra las líneas base emparejadas de la misma colección.

Al estar construido sobre GR00T-N1.7-3B, hereda la licencia NVIDIA Open Model License y está pensado para investigación y despliegue en robótica, no como modelo de propósito general de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (backbone congelado + action expert entrenable); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base sugiere 3B, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y aplica un ajuste fino en dos fases: primero una receta `base-ddp-20k` y después 30k pasos adicionales sobre el action expert con el backbone congelado. La variante `sand` introduce SaND con inverse PCA de beta 0.02, un warp `sine_soft` y un calendario temporal aplicado sobre grupos de chunks de 4 pasos, lo que suma 50k pasos acumulados desde el modelo base. El batch global utilizado es 128.

El entrenamiento se realizó sobre DexJoCo con la mano Allegro en seis tareas de un solo brazo y espacio de acción de 22 dimensiones. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización empleadas, con las rutas locales convertidas a relativas. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, que en un modelo de robótica no resultan directamente aplicables.

## Capacidades

- Control robótico de manipulación diestra en seis tareas de un solo brazo con mano Allegro y acciones de 22 dimensiones.
- Generación de trayectorias de acción en chunks de 4 pasos mediante el calendario temporal de SaND.
- Ajuste fino sobre el backbone de GR00T-N1.7-3B, lo que permite reutilizar el pipeline de inferencia y las configuraciones del modelo base.
- Capacidad de comparación directa con las líneas base `base` de la misma colección, al compartir receta y presupuesto de pasos.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Manipulación diestra en laboratorio: el checkpoint puede emplearse para ejecutar políticas de agarre y manipulación con mano Allegro en las seis tareas de DexJoCo, aprovechando que el action expert está entrenado específicamente sobre ese espacio de acción de 22 dimensiones.
- Investigación en regularización de acciones: sirve como referencia reproducible para evaluar SaND frente a las variantes `base` de la misma colección, con 50k pasos acumulados y batch 128 documentados.
- Transferencia a tareas nuevas de un solo brazo: al mantener el backbone de GR00T-N1.7-3B congelado, el checkpoint puede servir de inicialización para ajustes finos adicionales en tareas de manipulación con espacio de acción similar.
- Evaluación comparativa de checkpoints intermedios: al publicarse el paso 30000 de su propia ejecución, permite analizar la evolución del rendimiento frente a checkpoints anteriores de la misma receta.
- Integración en pipelines de simulación robótica: las configuraciones `experiment_cfg/` y `processor/` facilitan reproducir la normalización y el entorno de entrenamiento en simuladores compatibles con GR00T.
- Estudio de calendarios temporales en chunks de acción: la combinación de warp `sine_soft` y grupos de 4 pasos permite investigar cómo afecta el schedule temporal a la estabilidad del control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB, pero no se especifica el tamaño real de los pesos ni la cuantización admitida.
- GPU recomendadas: no disponibles. El modelo base GR00T-N1.7-3B está orientado a robótica, pero no se documentan GPUs concretas en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI u otros). La carga de las variantes SaND requiere el código del action head de SaND, que se publicará con el paper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-temporal-actexp-50k | No disponible (base 3B sin verificar) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| Líneas base `base` de la misma colección | No disponible | No disponible | No disponible | NVIDIA Open Model License | Misma colección del autor |
| nvidia/GR00T-N1.7-3B | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en seis tareas de DexJoCo con mano Allegro y acciones de 22 dimensiones; su uso fuera de ese dominio no está validado.
- La carga de las variantes SaND requiere el código del action head de SaND, que aún no se ha publicado y llegará con el paper, lo que bloquea su uso inmediato en producción.
- El checkpoint corresponde al paso 30000 de su propia ejecución y no al final del entrenamiento completo, por lo que puede no representar el mejor rendimiento de la receta.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe, al no ser un modelo de lenguaje.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
