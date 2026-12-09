# primotion-ai/Yuheng

## Resumen

Yuheng es un modelo de estimacion de progreso visual orientado a robotica, desarrollado por primotion-ai y publicado en Hugging Face bajo el pipeline `robotics`. Su tarea consiste en estimar el grado de avance de una tarea a partir de una imagen de consulta, condicionada por un conjunto de imagenes de referencia a las que se les asigna un valor de progreso. Es decir, dado un estado visual observado, el modelo devuelve una estimacion numerica de en que punto del proceso se encuentra la tarea.

El repositorio contiene dos variantes: Yuheng-4B (checkpoint ICL AstraLabel 4B, step 3000, con ajuste fino completo del modelo de lenguaje y de la cabeza de progreso, manteniendo congelado el codificador visual) y Yuheng-27B (checkpoint ICL AstraLabel 27B LoRA, step 1500, con la LoRA fusionada en el backbone y la cabeza de progreso incluida). Ambas se distribuyen en formato FP32 safetensors.

La relevancia del modelo radica en su enfoque de estimacion de progreso mediante aprendizaje en contexto (ICL) con imagenes de referencia etiquetadas, un planteamiento util para supervision de tareas roboticas y evaluacion de politicas. No obstante, los pesos no son paquetes autonomos de Transformers `from_pretrained`: requieren la implementacion de inferencia especifica de Yuheng y el procesador y configuracion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje con codificador visual congelado y cabeza de progreso (layout ICL propio de Yuheng); no es un transformer estandar de Transformers |
| Parametros totales | 4B (Yuheng-4B) y 27B (Yuheng-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors FP32 (Yuheng-4B: un unico archivo; Yuheng-27B: 22 shards + index.json) |

## Arquitectura y entrenamiento

Yuheng combina un codificador visual (congelado durante el ajuste fino) con un modelo de lenguaje y una cabeza de progreso que produce la estimacion numerica. La variante 4B se entreno con ajuste fino completo del modelo de lenguaje y de la cabeza de progreso (checkpoint ICL AstraLabel 4B, step 3000). La variante 27B partio de una LoRA sobre el backbone (ICL AstraLabel 27B LoRA, step 1500), que posteriormente se fusiono en el backbone junto con la cabeza de progreso.

El modelo emplea un esquema de aprendizaje en contexto: la entrada incluye imagenes de referencia con sus valores de progreso asignados, y la consulta es una imagen cuyo progreso se quiere estimar. Los archivos usan un layout de modelo de progreso ICL personalizado de Yuheng, no el formato estandar de Transformers, por lo que requieren la implementacion de inferencia correspondiente y el procesador y configuracion del modelo base. No se incluyen estados de optimizador ni datos de entrenamiento en el repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Estimacion de progreso visual: dado un estado observado y un conjunto de referencias con valores de progreso, devuelve una estimacion del avance de la tarea.
- Aprendizaje en contexto con referencias visuales: el comportamiento se condiciona mediante ejemplos de referencia etiquetados, sin reentrenamiento.
- Procesamiento de imagenes: integra un codificador visual (congelado) para extraer representaciones del estado observado.
- Salida de progreso mediante cabeza dedicada: produce un valor de progreso continuo a partir de las representaciones del modelo de lenguaje.
- Soporte de dos escalas: variantes de 4B y 27B parametros para equilibrar coste y capacidad.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible (solo estimacion de progreso visual).

## Casos de uso

- Supervision de tareas roboticas: el modelo estima en que fase se encuentra una manipulacion observada comparando la imagen actual con referencias de progreso, lo que permite monitorizar la ejecucion de una politica.
- Evaluacion de politicas de control: dado un conjunto de imagenes de referencia con progreso conocido, se estima el avance de trayectorias generadas para comparar politicas sin etiquetado manual.
- Deteccion de estancamiento o fallo: si la estimacion de progreso no avanza entre fotogramas, el sistema puede activar una alerta o una recuperacion, usando la variante 4B por su menor coste.
- Segmentacion de demostraciones para imitation learning: asignar valores de progreso a fotogramas de videos de demostracion para construir etiquetas densas de avance.
- Control de calidad en procesos visuales: en entornos de fabricacion o ensamblaje, estimar el grado de completitud de una operacion a partir de una imagen y referencias de etapas.
- Investigacion en representaciones de progreso: la variante 27B, con mayor capacidad, sirve para estudiar como el aprendizaje en contexto con referencias visuales escala con el tamano del modelo.
- Recompensas intermedias en RL: usar la estimacion de progreso como senal de recompensa densa en entrenamiento por refuerzo de agentes roboticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, los pesos FP32 de 4B ocupan aproximadamente 16 GB y los de 27B aproximadamente 108 GB; a ello hay que sumar el codificador visual y el contexto de imagenes de referencia.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, la variante 4B en FP32 requiere al menos una GPU de 24 GB o superior (por ejemplo, RTX 4090, A100 40 GB, H100); la variante 27B en FP32 exige GPUs de 80 GB o multiples GPUs.
- Cabe en GPU de consumo: la variante 4B en FP32 es ajustada en 24 GB; no se documenta cuantizacion que reduzca el requisito.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; los pesos usan un layout ICL propio y requieren la implementacion de inferencia especifica de Yuheng con el procesador y configuracion del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de estimacion de progreso visual con el mismo enfoque ICL y layout propietario; los datos de parametros, contexto, rendimiento y licencia de alternativas no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yuheng-4B | 4B | no disponible | no disponible | Hugging Face (layout propio) |
| Yuheng-27B | 27B | no disponible | no disponible | Hugging Face (layout propio) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos no autonomos: no son paquetes `from_pretrained` de Transformers; requieren la implementacion de inferencia de Yuheng y el procesador y configuracion del modelo base.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial no esta garantizado y debe consultarse con el autor.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Sin datos de entrenamiento ni de evaluacion: no se publican dataset, tokens de entrenamiento ni benchmarks, lo que impide validar el rendimiento de forma independiente.
- Riesgo de alucinacion: al tratarse de una cabeza de progreso sobre un modelo de lenguaje, la estimacion puede ser imprecisa fuera de la distribucion de las imagenes de referencia.
- Dependencia de las referencias: la calidad de la estimacion depende de la relevancia y del etiquetado de las imagenes de referencia aportadas en contexto.
- Sin estados de optimizador: no es posible reanudar el entrenamiento desde estos pesos.
- Contexto maximo no documentado: se desconoce cuantas imagenes de referencia admite simultaneamente.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primotion-ai/Yuheng
- Pesos originales Yuheng-4B: https://huggingface.co/CarlDegio/Yuheng-4B
- Pesos originales Yuheng-27B: https://huggingface.co/CarlDegio/Yuheng-27B
