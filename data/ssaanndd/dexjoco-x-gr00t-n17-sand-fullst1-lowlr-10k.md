# ssaanndd/dexjoco-x-gr00t-n17-sand-fullst1-lowlr-10k

## Resumen

`dexjoco-x-gr00t-n17-sand-fullst1-lowlr-10k` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el conjunto de datos DexJoCo-X, empleando la mano Inspire y un espacio de acciones de 12 dimensiones repartido en tres tareas. Su pipeline es `robotics` y los pesos se distribuyen en formato safetensors con un total de 3.150.144.676 parametros (aproximadamente 3,15 mil millones).

La relevancia de este checkpoint radica en que documenta una receta experimental concreta: un ajuste fino completo en dos etapas con el metodo SaND (etapa 1 con tau independiente de 0,5 y decaimiento coseno del learning rate hasta cero durante 10.000 pasos), con un tamano de lote global de 128. Se trata de un modelo de investigacion orientado a evaluar tecnicas de entrenamiento para politicas roboticas, no de un modelo de lenguaje generalista.

Al estar derivado de GR00T-N1.7-3B, hereda la arquitectura y las limitaciones del modelo base de NVIDIA, y su uso queda sujeto a la NVIDIA Open Model License. El repositorio ocupa 12,6 GB e incluye las configuraciones de experimento y las estadisticas de normalizacion del procesador utilizadas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robotica GR00T-N1.7 (arquitectura del modelo base NVIDIA GR00T-N1.7-3B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.150.144.676 (aproximadamente 3,15 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de 3,15 mil millones de parametros. El checkpoint publicado es el resultado de un ajuste fino completo (backbone y cabeza de accion) sobre el conjunto de datos DexJoCo-X, que emplea la mano Inspire y define tres tareas con un espacio de acciones de 12 dimensiones. La informacion disponible no detalla la arquitectura interna del backbone (tipo de transformer, mecanismos de atencion o integracion multimodal), por lo que ese nivel de detalle queda como no disponible.

La receta de entrenamiento es un ajuste en dos etapas con el metodo SaND: la etapa 1 usa un tau independiente de 0,5 y un learning rate con decaimiento coseno hasta cero, durante 10.000 pasos, con un tamano de lote global de 128. El checkpoint corresponde al paso 10.000 de su propia ejecucion (`checkpoint-10000`) y acumula 10.000 pasos de entrenamiento desde GR00T-N1.7-3B. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con las rutas locales sustituidas por rutas relativas. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que segun la model card se publicara junto con el articulo.

## Capacidades

- Generacion de politicas de manipulacion diestra para robotica: el modelo produce acciones de 12 dimensiones para las tres tareas de DexJoCo-X con la mano Inspire.
- Control de manipulacion con mano diestra (dexterous manipulation), segun las etiquetas del repositorio.
- Ajuste fino completo sobre el modelo base GR00T-N1.7-3B, lo que permite comparar su comportamiento frente a las variantes `base` (sin SaND) de la misma coleccion.
- Compatibilidad con el ecosistema GR00T: incluye configuraciones de experimento y estadisticas de normalizacion del procesador.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision o audio; al ser un modelo de robotica, estas capacidades no aplican o no estan documentadas.

## Casos de uso

- Evaluacion de recetas de entrenamiento en robotica: el checkpoint sirve como referencia para comparar el metodo SaND (tau independiente de 0,5, decaimiento coseno, 10.000 pasos) frente a los baselines `base` de la misma coleccion, permitiendo medir el efecto del metodo en las tareas de DexJoCo-X.
- Investigacion en manipulacion diestra con la mano Inspire: el modelo esta entrenado especificamente para un espacio de acciones de 12 dimensiones en tres tareas, lo que lo hace adecuado para experimentos controlados de control diestro en simulacion o en bancos de prueba compatibles con DexJoCo-X.
- Reproduccion de experimentos: al incluir `experiment_cfg/` y `processor/` con las estadisticas de normalizacion, el repositorio facilita reproducir la inferencia y el preprocesado del entrenamiento en un entorno GR00T.
- Punto de partida para nuevos ajustes finos: al ser un modelo completo (backbone + cabeza de accion) en safetensors, puede servir como inicializacion para experimentos posteriores con otras tareas o configuraciones de mano.
- Analisis de politicas roboticas en pipelines de evaluacion: el modelo puede integrarse en un bucle de evaluacion que compare checkpoints de la misma coleccion con el mismo protocolo de tareas.
- Estudio de la cabeza de accion SaND: el checkpoint permite inspeccionar el comportamiento de la cabeza de accion SaND una vez disponible el codigo asociado, comparando sus salidas con las de la cabeza estandar de GR00T-N1.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 3,15 mil millones de parametros en safetensors ocupa aproximadamente 12,6 GB en el repositorio (pesos completos); la VRAM necesaria en inferencia dependera de la precision y del codigo de carga de GR00T, que no se detalla.
- GPU recomendadas: no disponible. La informacion no especifica GPU de referencia para inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en GPU de consumo ni en cuales.
- Opciones de despliegue: no disponible. La model card solo menciona la carga mediante el ecosistema GR00T y que las variantes SaND requieren el codigo de la cabeza de accion SaND (pendiente de publicacion con el articulo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-fullst1-lowlr-10k | 3.150.144.676 | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (repo `ssaanndd/dexjoco-x-gr00t-n17-sand-fullst1-lowlr-10k`) |
| nvidia/GR00T-N1.7-3B (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado como `base_model`) |
| Variantes `base` de la misma coleccion (ajuste fino de GR00T-N1.7 sin SaND) | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivadas) | Hugging Face (mencionadas en la model card, sin identificadores concretos) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La informacion no documenta sesgos del modelo ni del conjunto de datos DexJoCo-X.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; al ser una politica robotica, el riesgo relevante es el fallo de la politica en tareas fuera de la distribucion de entrenamiento, que no esta cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo no es de lenguaje y no se documenta ventana de contexto.
- Restricciones de licencia: el uso esta sujeto a la NVIDIA Open Model License, enlazada en la model card. Debe revisarse el texto completo de la licencia antes de cualquier uso comercial o redistribucion.
- Dependencia de codigo externo: la carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que segun la model card se publicara con el articulo; hasta entonces la reproducibilidad completa no esta garantizada.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros.
- Las rutas locales de `experiment_cfg/` y `processor/` fueron sustituidas por rutas relativas, por lo que puede ser necesario ajustar la configuracion al entorno local.
- No se documentan requisitos de hardware, latencia ni precision, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-fullst1-lowlr-10k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
