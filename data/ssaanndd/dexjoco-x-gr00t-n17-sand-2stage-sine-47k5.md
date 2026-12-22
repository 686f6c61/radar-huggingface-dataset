# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-sine-47k5` es un ajuste fino (fine-tuning) del modelo base `nvidia/GR00T-N1.7-3B` de NVIDIA, orientado a manipulacion robotica diestra (dexterous manipulation). Lo publica el usuario `ssaanndd` en Hugging Face como parte de una coleccion de experimentos sobre el benchmark DexJoCo-X, con la mano Inspire y tres tareas de accion de 12 dimensiones.

El checkpoint corresponde a un entrenamiento en dos etapas con la receta SaND (stage 2, partiendo de `sand-st1-27k5`, con el backbone congelado, inverse PCA beta 0.02 y deformacion `sine_soft` durante 20k pasos). El total acumulado de pasos desde GR00T-N1.7-3B es de 47k5, con un batch global de 128. El modelo incluye backbone y cabeza de accion completos en formato safetensors, junto con los directorios `experiment_cfg/` y `processor/` con configuraciones y estadisticas de normalizacion.

Su relevancia es acotada: se trata de un artefacto de investigacion con 17 descargas y 0 likes, pensado para comparar la receta SaND frente a baselines emparejados del mismo autor, no para despliegue general. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de nvidia/GR00T-N1.7-3B, modelo de robotica/vision-lenguaje-accion) |
| Parametros totales | No disponible (el recuento no esta verificado; el nombre del base indica 3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |

Otros datos del repositorio: tamano del repo de 6.9 GB, pipeline `robotics`, tags `Gr00tN1d7`, `gr00t`, `dexterous-manipulation`, `dexjoco-x`, region `us`, creado el 2026-12-21 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/GR00T-N1.7-3B`, un modelo de robotica de NVIDIA. La model card no detalla la arquitectura interna del backbone ni la composicion del dataset de preentrenamiento, por lo que esos datos figuran como no disponibles.

El ajuste fino se realizo sobre DexJoCo-X con la mano Inspire y tres tareas de 12-D de accion. La receta es un entrenamiento en dos etapas SaND: la etapa 2 parte del checkpoint `sand-st1-27k5`, congela el backbone y aplica inverse PCA con beta 0.02 junto con una deformacion `sine_soft` durante 20k pasos. El batch global es de 128 y el total acumulado desde el modelo base es de 47k5 pasos. El checkpoint publicado es el `checkpoint-20000` final de su propia ejecucion. No se indica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Manipulacion robotica diestra: el modelo genera acciones de 12 dimensiones para la mano Inspire en las tareas de DexJoCo-X.
- Prediccion de acciones a partir de observaciones, en el marco del pipeline `robotics` de Hugging Face.
- Fine-tuning especifico sobre tres tareas del benchmark DexJoCo-X; no se documentan capacidades fuera de ese dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la model card.

## Casos de uso

- Evaluacion comparativa de recetas de ajuste fino: el checkpoint sirve para medir el efecto de la etapa 2 SaND (backbone congelado, inverse PCA beta 0.02, `sine_soft`) frente a los baselines emparejados `dexjoco-x-gr00t-n17-base-47k5` y `dexjoco-x-gr00t-n17-sand-47k5` del mismo autor.
- Investigacion en manipulacion diestra: permite reproducir experimentos de control de la mano Inspire con acciones de 12 dimensiones sobre las tres tareas de DexJoCo-X.
- Punto de partida para nuevos ajustes finos: al incluir backbone y cabeza de accion completos en safetensors, puede usarse como inicializacion para entrenamientos posteriores en el mismo benchmark.
- Analisis de estabilidad de entrenamiento: la deformacion `sine_soft` y el congelado del backbone son variables que se pueden aislar comparando este checkpoint con las variantes `base` y `sand`.
- Reproduccion de pipelines de robotica: los directorios `experiment_cfg/` y `processor/` aportan configuraciones y estadisticas de normalizacion con rutas relativas, utiles para replicar el entorno de entrenamiento.
- Referencia academica: el checkpoint esta pensado para acompanar la publicacion del paper de SaND, cuyo codigo de cabeza de accion se liberara junto con el.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 6.9 GB en safetensors, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la model card). La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, pendiente de publicacion con el paper.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-47k5` (este) | No disponible (base 3B) | No disponible | No disponible | nvidia-open-model-license | Publico en HF, 17 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible (base 3B) | No disponible | No disponible | nvidia-open-model-license | Baseline emparejado, mismo autor |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible (base 3B) | No disponible | No disponible | nvidia-open-model-license | Baseline emparejado, mismo autor |
| `nvidia/GR00T-N1.7-3B` | 3B (segun nombre) | No disponible | No disponible | nvidia-open-model-license | Modelo base de NVIDIA |

Los tres checkpoints del autor comparten benchmark (DexJoCo-X), mano (Inspire) y pasos acumulados (47k5), diferenciandose por la receta de ajuste fino. No hay datos de rendimiento publicados para ninguno en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa a un modelo de accion, pero no hay evaluacion publicada de fiabilidad.
- Limitaciones de contexto o idioma: no disponibles; el modelo esta especializado en tres tareas de DexJoCo-X y no se documenta generalizacion fuera de ellas.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, con terminos adicionales respecto a licencias permisivas; revisar antes de cualquier uso comercial.
- Dependencia de codigo externo: cargar las variantes SaND exige el codigo de la cabeza de accion SaND, que aun no se ha publicado.
- Artefacto de investigacion: 17 descargas y 0 likes; sin benchmarks ni validacion independiente documentada.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado (base): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline emparejado (sand): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
