# x-square-robot/Wall-Brain-9B-0930

## Resumen

Wall-Brain-9B-0930 es un modelo de vision-lenguaje (VLM) de 9.409.813.744 parametros desarrollado por el equipo de X Square Robot, especializado en percepcion robotica, comprension de acciones y monitorizacion de tareas. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B, publicado bajo licencia Apache 2.0 y disponible en formato safetensors para la libreria transformers.

El modelo aborda el problema de dotar a robots manipuladores de capacidad de percepcion visual y razonamiento espacial: reconoce objetos y sus atributos, razona sobre relaciones espaciales, identifica puntos de agarre especificos de la tarea y, combinando vistas de camara sincronizadas, infiere estados de objetos incluso cuando estan parcialmente ocluidos. En video, rastrea trayectorias de objetos, describe acciones y segmenta demostraciones en subtareas; durante la ejecucion compara las acciones observadas con la instruccion para verificar el progreso y localizar errores.

Su relevancia actual radica en que, segun la model card, promedia 73.1 puntos en 27 benchmarks, a menos de medio punto de GPT 6 Astra (73.5), y lidera en percepcion visual con 91.3. Ademas, la familia incluye una variante de 27B que ocupa el primer puesto en promedio de benchmarks (76.4) y de capacidades (79.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (tag `qwen3_5`); detalle interno no disponible |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 18,9 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que Wall-Brain-9B-0930 es un fine-tuning de Qwen/Qwen3.5-9B (relacion `finetune`), con pipeline `image-text-to-text` y arquitectura etiquetada como `qwen3_5`. No se detalla en la model card la arquitectura interna (tipo de atencion, vision encoder, mecanismos de fusion multimodal), ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO.

Las capacidades declaradas (grounding visual, comprension multi-vista, comprension de video, planificacion de tareas y monitorizacion de ejecucion) sugieren un entrenamiento orientado a datos de robotica y embodied AI, pero no se publican detalles del proceso de entrenamiento ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y video.
- Percepcion visual: reconocimiento de objetos y atributos (lider en BLINK con 92.7).
- Razonamiento espacial y multi-vista: inferencia de relaciones espaciales y estados de objetos combinando camaras sincronizadas, incluso con oclusion parcial.
- Grounding espacial y affordances: identificacion de puntos de agarre y lugares donde colocar objetos (lidera en Part-Affordance y Where2Place).
- Comprension de video: seguimiento de trayectorias de objetos, descripcion de acciones y segmentacion de demostraciones en subtareas.
- Razonamiento de trayectorias (trajectory reasoning).
- Planificacion de tareas embodied y monitorizacion de ejecucion: comparacion de acciones observadas con la instruccion, verificacion de subtareas y deteccion y localizacion de errores.
- Capacidades conversacionales (tag `conversational`).
- Soporte multilingue limitado a chino e ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de tareas de manipulacion robotica: el modelo compara la accion observada en camara con la instruccion y verifica si cada subtarea se ha completado, detectando y localizando errores durante la ejecucion.
- Seleccion de puntos de agarre: dado un objeto (por ejemplo, una espatula), el modelo identifica la zona de agarre adecuada gracias a sus capacidades de affordance y grounding espacial.
- Prediccion de colisiones y seguridad en entornos reales: a partir de vistas sincronizadas, infiere relaciones espaciales y anticipa colisiones durante la manipulacion.
- Comprension multi-vista con oclusion: cuando el gripper tapa parcialmente un objeto (por ejemplo, un bloque rojo), la combinacion de camaras permite inferir su estado y posicion.
- Segmentacion y analisis de demostraciones en video: divide una demostracion de dos brazos o una tarea de almacenamiento en subtareas y verifica el orden de ejecucion (por ejemplo, comprobar que seis capas de sandwich se apilaron en orden).
- Verificacion de calidad en tareas de ensamblaje: comprueba el resultado final de una tarea estructurada frente a la instruccion original, util en control de calidad industrial.
- Planificacion de tareas embodied: razona sobre el estado del entorno para generar planes de accion en entornos simulados o reales (benchmarks de planificacion como RoboVQA, donde obtiene 74.5).

## Benchmarks y rendimiento

Segun la model card, Wall-Brain-9B-0930 promedia 73.1 en 27 benchmarks (frente a 73.5 de GPT 6 Astra) y 77.0 en la media de capacidades. Lidera en 3 de los 27 benchmarks y obtiene 91.3 en percepcion visual.

| Benchmark / metrica | Wall-Brain-9B-0930 | Referencia citada |
|---|---|---|
| Media en 27 benchmarks | 73.1 | GPT 6 Astra: 73.5 |
| Media de capacidades | 77.0 | Wall-Brain-27B-0930: 79.5 |
| Percepcion visual (media) | 91.3 | Lider de la comparativa |
| BLINK | 92.7 | +4.8 puntos sobre PhysBrain 1.5 8B |
| RoboVQA | 74.5 | PhysBrain 1.5 8B: 61.5 |
| VSI-Bench | No disponible en detalle | +8.1 puntos sobre el mejor baseline |
| Part-Affordance | Lider | No disponible en detalle |
| Where2Place | Lider | No disponible en detalle |

Notas: la model card indica que la variante de 27B lidera en 12 de los 27 benchmarks y en las categorias de razonamiento espacial (72.0), razonamiento y planificacion embodied (70.1) y grounding espacial (79.5). Varios resultados exactos solo aparecen en graficas no transcritas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~9,4B en bf16 requiere aproximadamente 19 GB solo para pesos, mas overhead de activaciones y vision encoder; en cuantizacion de 8 bits rondaria 10-12 GB y en 4 bits 6-8 GB (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de 24 GB (por ejemplo, RTX 4090) en cuantizacion, y en A100/H100 en precision completa.
- Cabe en GPU consumer: previsiblemente si, en GPUs de 24 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: transformers 5.6.2 con accelerate (segun el Quick Start de la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wall-Brain-9B-0930 | ~9,4B | No disponible | Media 73.1 en 27 benchmarks; 91.3 en percepcion visual | Apache 2.0 | Hugging Face |
| Wall-Brain-27B-0930 | 27B (segun nombre) | No disponible | Media 76.4; capacidades 79.5; lider en 12/27 benchmarks | No disponible | Misma familia |
| PhysBrain 1.5 8B | 8B | No disponible | BLINK 4.8 puntos por debajo de Wall-Brain-9B; RoboVQA 61.5 | No disponible | Baseline de la comparativa |
| Embodied-R1.5 8B | 8B | No disponible | Lider en VABench-Visual-Trace (92.3) | No disponible | Baseline de la comparativa |
| GPT 6 Astra | No disponible | No disponible | Media 73.5 en 27 benchmarks | Propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se evalua explicitamente en la model card; como VLM generativo es un riesgo a considerar en tareas de verificacion.
- Idiomas: solo chino e ingles; no se declara soporte de castellano.
- Contexto: la longitud de ventana no esta publicada, lo que dificulta planificar tareas con historiales largos de video o multi-turno.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.5-9B) tiene sus propios terminos que conviene revisar.
- Uso en produccion: el modelo esta orientado a robotica; los resultados de benchmarks se presentan mayoritariamente en graficas y no todos los numeros exactos estan transcritos. El modelo tiene 0 descargas y 1 like en el momento del registro, lo que indica una adopcion practicamente nula y poca validacion externa.
- La model card contiene instrucciones de inferencia incompletas ("Save the initial and curr..."), por lo que habria que consultar la version completa antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/x-square-robot/Wall-Brain-9B-0930
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Graficas de benchmarks (referenciadas en la model card):
  - https://huggingface.co/x-square-robot/Wall-Brain-9B-0930/resolve/main/assets/benchmarks/visual-perception.png
  - https://huggingface.co/x-square-robot/Wall-Brain-9B-0930/resolve/main/assets/benchmarks/spatial-reasoning.png
  - https://huggingface.co/x-square-robot/Wall-Brain-9B-0930/resolve/main/assets/benchmarks/embodied-reasoning.png
  - https://huggingface.co/x-square-robot/Wall-Brain-9B-0930/resolve/main/assets/benchmarks/grounding.png
  - https://huggingface.co/x-square-robot/Wall-Brain-9B-0930/resolve/main/assets/benchmarks/trajectory.png
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
