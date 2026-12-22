# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-poly-47k5

## Resumen

`ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-poly-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo-X, empleando la mano Inspire y un espacio de accion de 12 dimensiones repartido en tres tareas. Su pipeline declarado es `robotics` y el repo pesa 6,9 GB en formato safetensors.

El entrenamiento sigue una receta denominada SaND en dos etapas: la etapa 2 parte del checkpoint `sand-st1-27k5`, congela el backbone y aplica una transformacion de PCA inversa con beta 0,02 y un `polynomial warp` durante 20.000 pasos adicionales. El total acumulado desde GR00T-N1.7-3B es de 47.500 pasos (47k5), con un tamano de batch global de 128. El checkpoint publicado corresponde al paso 20.000 de su propia ejecucion e incluye backbone y cabeza de accion completos.

La relevancia de este modelo radica en que documenta una variante experimental concreta (SaND con warp polinomico) pensada para compararse contra las lineas base del mismo autor (`dexjoco-x-gr00t-n17-base-47k5` y `dexjoco-x-gr00t-n17-sand-47k5`) dentro de una coleccion de experimentos. No es un modelo de proposito general, sino una pieza de investigacion reproducible para evaluar el efecto de la receta SaND en politicas de manipulacion diestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (backbone + cabeza de accion), ajuste fino del modelo base NVIDIA GR00T-N1.7-3B |
| Parametros totales | No disponible de forma verificada; el modelo base se denomina GR00T-N1.7-3B (3B indicado en el nombre, no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No aplica / no disponible (modelo de robotica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |
| Tamano del repositorio | 6,9 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T-N1.7-3B de NVIDIA, un modelo fundacional para robotica que combina un backbone de tipo transformer con una cabeza de accion especifica para control motor. La ficha del autor no detalla la arquitectura interna del backbone ni el numero exacto de capas, dimensiones o mecanismos de atencion; solo indica que el checkpoint publicado contiene el modelo completo (backbone mas cabeza de accion) en safetensors.

El ajuste fino se realizo sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas que comparten un espacio de accion de 12 dimensiones. La receta SaND se aplica en dos etapas: la etapa 1 produce el checkpoint `sand-st1-27k5`, y la etapa 2 parte de el, congela el backbone y entrena la cabeza de accion con PCA inversa (beta 0,02) y un `polynomial warp` durante 20.000 pasos. El total acumulado desde el modelo base es de 47.500 pasos con batch global de 128. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el paper; sin ese codigo, el checkpoint no es directamente cargable con el flujo estandar de GR00T.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra en robotica (politica de control, no generacion de texto).
- Control en un espacio de accion de 12 dimensiones asociado a la mano Inspire.
- Ejecucion de tres tareas del benchmark DexJoCo-X.
- Ajuste fino sobre un backbone fundacional de robotica (GR00T-N1.7-3B), lo que permite transferencia desde el modelo base.
- No se documentan capacidades de lenguaje, vision general, tool calling, agentes ni razonamiento multi-paso; el pipeline es exclusivamente `robotics`.
- No se documenta modo de pensamiento (`thinking mode`) ni etiquetas think.

## Casos de uso

- Evaluacion comparativa de recetas de ajuste fino: el checkpoint sirve para medir el efecto de la etapa 2 de SaND (PCA inversa + warp polinomico) frente a las lineas base `dexjoco-x-gr00t-n17-base-47k5` y `dexjoco-x-gr00t-n17-sand-47k5` en el mismo benchmark y con el mismo presupuesto de pasos (47k5).
- Manipulacion diestra en simulacion: integrado en el entorno DexJoCo-X con la mano Inspire para ejecutar las tres tareas del benchmark y obtener metricas de exito por tarea.
- Investigacion en politicas de accion: al congelar el backbone en la etapa 2, el modelo permite estudiar como cambia la cabeza de accion cuando se aplica una transformacion de PCA inversa con warp polinomico, aislando el efecto de la cabeza respecto al backbone.
- Transferencia a robots con manos de varios dedos: el espacio de accion de 12 dimensiones y la mano Inspire lo hacen candidato para experimentos de control diestro en plataformas con dedos articulados, siempre que se disponga del codigo SaND.
- Reproducibilidad de experimentos: el repo incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en entrenamiento (con rutas relativas), lo que facilita reproducir la inferencia y el preprocesado.
- Punto de partida para nuevos ajustes finos: al ser un checkpoint completo (backbone + cabeza), puede usarse como inicializacion para otras tareas de manipulacion diestra dentro de la misma familia de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor no incluye tasas de exito, metricas de DexJoCo-X ni comparativas numericas con las lineas base; solo describe la receta de entrenamiento y remite a los checkpoints emparejados de la misma coleccion para comparar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo pesa 6,9 GB en safetensors (aproximadamente 6,4 GiB de pesos en precision de almacenamiento), lo que da una cota inferior orientativa, pero el autor advierte que el recuento de parametros no esta verificado y no se debe inferir VRAM a partir del tamano del repo.
- GPU recomendadas: no disponible. Al tratarse de un modelo de robotica de la familia GR00T-N1.7-3B, el modelo base se asocia habitualmente a GPUs de datacenter (A100, H100) para entrenamiento, pero la ficha no especifica requisitos de inferencia.
- Cabe en GPU consumer: no disponible; no se documenta.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). La carga requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara con el paper, ademas de las configuraciones en `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-poly-47k5` (este) | No verificado (base 3B) | No disponible | No publicado | NVIDIA Open Model License | Hugging Face, 15 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No verificado (base 3B) | No disponible | No publicado | NVIDIA Open Model License | Hugging Face (linea base sin SaND) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No verificado (base 3B) | No disponible | No publicado | NVIDIA Open Model License | Hugging Face (variante SaND de una etapa) |
| `nvidia/GR00T-N1.7-3B` | 3B (segun nombre) | No disponible | No disponible en esta ficha | NVIDIA Open Model License | Hugging Face (modelo base) |

Las tres variantes de ssaanndd comparten benchmark (DexJoCo-X), mano (Inspire), espacio de accion (12-D) y presupuesto acumulado (47k5), por lo que la comparativa es directa en terminos de receta de entrenamiento. No hay datos de rendimiento publicados para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint requiere el codigo de la cabeza de accion SaND para cargarse; el autor indica que se publicara con el paper, por lo que hoy no es directamente utilizable con el flujo estandar de GR00T.
- El recuento de parametros no esta verificado; el nombre del modelo base sugiere 3B, pero no se debe inferir tamano de pesos ni VRAM a partir del repo.
- No hay resultados de benchmarks publicados, por lo que no se puede afirmar que la receta SaND con warp polinomico mejore a las lineas base.
- El modelo esta especializado en tres tareas de un unico benchmark (DexJoCo-X) con una mano concreta (Inspire); la generalizacion a otras manos, tareas o robots no esta documentada.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es de lenguaje; las advertencias aplicables son de dominio robotico (validez en simulacion frente a mundo real, sensibilidad a las estadisticas de normalizacion incluidas en `processor/`).
- La licencia es NVIDIA Open Model License, no una licencia open source estandar; el uso comercial y la redistribucion estan sujetos a los terminos de NVIDIA, que deben revisarse antes de produccion.
- El modelo deriva de NVIDIA GR00T-N1.7-3B y hereda sus restricciones de licencia.
- El repo tiene 15 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-poly-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Linea base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
