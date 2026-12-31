# ssaanndd/dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k

## Resumen

`dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, ajustado por el usuario `ssaanndd` sobre el benchmark DexJoCo (mano Allegro, 6 tareas de brazo único con acciones de 22 dimensiones). El modelo está orientado a manipulación diestra y se distribuye como un modelo completo (backbone más cabeza de acción) en formato safetensors, con los ficheros de configuración y estadísticas de normalización de GR00T incluidos en el repositorio.

El ajuste parte de un checkpoint intermedio (`base-ddp-20k`) en el que se congela el backbone y se entrena únicamente el action expert durante 30 000 pasos adicionales, hasta un total acumulado de 50 000 pasos desde el modelo base. La variante emplea SaND con PCA inversa de beta 0.02 y una planificación temporal sobre grupos de chunks de 4 pasos, con una deformación polinómica de quinto orden sin restricciones conjuntas ni temporales. Es relevante porque documenta una receta reproducible de fine-tuning de un modelo fundacional de robótica sobre un benchmark concreto y permite comparar la variante SaND frente a baselines emparejados de la misma colección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica con backbone y action expert); detalles internos no disponibles |
| Parametros totales | 3B segun el modelo base (nvidia/GR00T-N1.7-3B); recuento de parametros del checkpoint no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

Otros datos tecnicos: tamano del repositorio 12.6 GB; pipeline `robotics`; tarea DexJoCo con mano Allegro, 6 tareas de brazo unico y acciones de 22 dimensiones; batch global de entrenamiento 128; checkpoint final `checkpoint-30000` de su propia ejecucion (50k pasos acumulados desde GR00T-N1.7-3B).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica que combina un backbone congelado con una cabeza de accion (action expert) entrenable. En este ajuste el backbone permanece congelado y solo se entrena el action expert, lo que reduce el coste computacional y preserva las representaciones aprendidas en el modelo base.

El entrenamiento parte de `base-ddp-20k` y anade 30 000 pasos con la receta SaND (PCA inversa con beta 0.02) y una planificacion temporal sobre grupos de chunks de 4 pasos. La particularidad de esta variante es que la deformacion aplicada es un polinomio de quinto orden sin las restricciones conjuntas y temporales presentes en la variante `sand-temporal-actexp-50k`. El batch global es de 128 y el checkpoint publicado corresponde al paso 30 000 de esta ejecucion. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion diestra: salida de acciones continuas de 22 dimensiones para la mano Allegro en 6 tareas de brazo unico del benchmark DexJoCo.
- Control de politica (policy) para robótica: el modelo actua como politica de imitacion, no como generador de texto.
- Ajuste sobre tareas especificas: el checkpoint esta especializado en las tareas de DexJoCo incluidas en el entrenamiento.
- Compatibilidad con el ecosistema GR00T: incluye `experiment_cfg/` y `processor/` con configuraciones y estadisticas de normalizacion.
- Carga condicionada: las variantes SaND requieren el codigo del action head de SaND, que se publicara junto con el paper.
- Capacidades de texto, vision, tool calling, agentes o multilingues: no disponibles; el modelo no esta orientado a esas tareas.

## Casos de uso

- Evaluacion comparativa de metodos de ajuste: el checkpoint sirve para comparar la receta SaND con deformacion polinomica de quinto orden frente a los baselines emparejados de la misma coleccion, usando la misma configuracion y estadisticas de normalizacion.
- Investigacion en manipulacion diestra: permite reproducir experimentos de politicas de imitacion con mano Allegro y acciones de 22 dimensiones sobre las 6 tareas de DexJoCo.
- Punto de partida para fine-tuning adicional: al estar congelado el backbone, el action expert puede reentrenarse sobre nuevas tareas manteniendo las representaciones del modelo base.
- Estudio del efecto de las restricciones en la deformacion: al eliminar las restricciones conjuntas y temporales, este checkpoint permite aislar el impacto de dichas restricciones frente a la variante `sand-temporal-actexp-50k`.
- Integracion en pipelines de simulacion: los ficheros `experiment_cfg/` y `processor/` con rutas relativas facilitan su carga en entornos de evaluacion reproducibles.
- Analisis de estabilidad de politicas: la comparacion entre variantes con y sin restricciones ayuda a estudiar el comportamiento de la politica en tareas de contacto diestro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 12.6 GB en safetensors, pero no se especifica el regimen de cuantizacion ni los requisitos de ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); la carga requiere el ecosistema GR00T y, para las variantes SaND, el codigo del action head de SaND.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k | 3B (modelo base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Variante `sand-temporal-actexp-50k` (misma coleccion) | 3B (modelo base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd), segun la model card |
| Variantes `base` y `faster`/`molmoact2` (misma coleccion) | 3B (modelo base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd), segun la model card |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto; el riesgo relevante es el fallo de la politica en tareas fuera de la distribucion de entrenamiento, no cuantificado.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural de forma documentada.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar sus terminos para uso comercial y redistribucion.
- Dependencia de codigo externo: las variantes SaND requieren el codigo del action head de SaND, que aun no se ha publicado (se liberara con el paper).
- Alcance limitado: el checkpoint esta especializado en 6 tareas de DexJoCo con mano Allegro y acciones de 22 dimensiones; no se documenta generalizacion a otras tareas o morfologias.
- Checkpoint intermedio: corresponde al paso 30 000 de su propia ejecucion (50k acumulados), no necesariamente al mejor punto de la curva de entrenamiento.
- Ausencia de benchmarks: no hay resultados publicados que permitan validar el rendimiento frente a los baselines.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
