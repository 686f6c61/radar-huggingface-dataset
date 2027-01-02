# RockTheBoat/DataDecide-300M-FUNCTIONAL-D70-A-200-20270101-211258

## Resumen

DataDecide-300M-FUNCTIONAL-D70-A-200 es un checkpoint experimental de un modelo de lenguaje de tipo estudiante obtenido mediante destilacion de conocimiento (*knowledge distillation*) sobre el modelo base `allenai/DataDecide-dolma1_7-300M`, publicado por el usuario RockTheBoat. El modelo tiene 371.491.840 parametros almacenados en safetensors y una arquitectura de la familia Llama, lo que lo situa en la categoria de modelos pequenos (en torno a 300M) pensados para experimentacion e investigacion sobre tecnicas de destilacion y curricula de datos.

Forma parte del conjunto de experimentos DataDecide de AllenAI, cuyo objetivo es cuantificar como influyen las decisiones sobre datos de entrenamiento (seleccion, mezcla y cantidad) en el rendimiento de modelos de distintos tamanos. Este checkpoint concreto corresponde a un ajuste funcional adicional de 200 pasos de entrenamiento de destilacion sobre un estudiante preentrenado, identificado como `FUNCTIONAL-D70-A-200`, y reporta una perdida NLL en retencion sobre Dolma de 2,4323748.

La relevancia actual es metodologica: sirve como referencia reproducible para estudiar la destilacion de modelos de 300M y comparar checkpoints intermedios con la misma configuracion de datos. No es un modelo listo para produccion ni incluye informacion sobre licencia, idiomas o capacidades de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama`), derivada de `allenai/DataDecide-dolma1_7-300M` |
| Parametros totales | 371.491.840 (pesos completos en el Hub) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tipo de ajuste | Destilacion de conocimiento (student checkpoint) |
| Pasos de entrenamiento | 200 |
| Perdida NLL (held-out Dolma) | 2,4323748 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El checkpoint es un estudiante de destilacion con arquitectura transformer de tipo Llama, heredada del modelo base `allenai/DataDecide-dolma1_7-300M` (perteneciente a la familia DataDecide de AllenAI, entrenada sobre corpus Dolma). Los parametros totales publicados en el Hub (371.491.840) son algo superiores a los 300M nominales del nombre, lo que suele deberse a embeddings de vocabulario amplio propios de Llama. No se dispone de datos sobre numero de capas, dimensiones de atencion o ventana de contexto en la informacion proporcionada.

El entrenamiento corresponde a una fase de destilacion de conocimiento a partir de un profesor identificado en la model card (checkpoint `4b1b42ff7c5224a077c4f5624824dd7c8bbe98d7`) hacia el estudiante `e8b07659747686d1cc234e7434b0c9b81b811256`. Se ejecutaron 200 pasos de optimizacion segun la propia model card, con una perdida NLL de 2,4323748 sobre el conjunto de retencion Dolma. El codigo de entrenamiento esta disponible en el repositorio `adamo1139/OPRD-Link` (subdirectorio `olmicro`). No se detalla si hubo RLHF, DPO, SFT adicionales o innovaciones como decodificacion especulativa o atencion lineal; no hay informacion al respecto.

## Capacidades

- Generacion de texto autoregresiva (capacidad base por arquitectura Llama).
- No se documenta soporte explicito de tool calling / function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no hay informacion de idiomas en los metadatos.
- Capacidades de vision, audio o modo *thinking*: no disponibles.
- Capacidad de produccion de representaciones internas util para tareas de destilacion y evaluacion academica.
- Propiedades de instruccion: no constan; el modelo aparece como checkpoint base/experimental sin pipeline asignado.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: sirve como estudiante de referencia de 300M para comparar tecnicas de destilacion frente a entrenamiento directo, ya que se reporta NLL concreta sobre Dolma en retencion y el codigo de entrenamiento es publico.
- Estudio de curriculas de datos (DataDecide): permite analizar como la seleccion y mezcla de datos afecta a la perdida en el dominio objetivo, usando la NLL 2,4323748 como linea base comparativa.
- Ablaciones academicas de pasos de entrenamiento: con 200 pasos documentados y checkpoint identificado, se puede reproducir y extender el experimento con distinto numero de pasos o distintos profesores.
- Evaluacion de infraestructura de entrenamiento distribuido: el modelo y el codigo de `olmicro` sirven para validar pipelines de entrenamiento y destilacion en GPUs de gama media.
- Prototipado de modelos pequenos en entornos de recursos limitados: con 0,7 GB en safetensors, es viable ejecutarlo en una GPU consumer para pruebas de inferencia basica (aunque no se garantiza calidad en tareas abiertas).
- Base para ajuste posterior (fine-tuning) en tareas especificas de investigacion, partiendo de un checkpoint ya adaptado mediante destilacion.
- Pruebas de regresion de pipelines de evaluacion de modelos pequenos: usar el checkpoint como punto fijo para validar benchmarks internos y herramientas de evaluacion NLL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida NLL en retencion sobre Dolma:

| Metrica | Valor |
|---|---|
| Held-out Dolma NLL | 2,4323748 |
| Pasos de entrenamiento | 200 |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,75 GB solo de pesos, unos 1,5-2 GB contando activaciones y cache de contexto para secuencias cortas.
- VRAM en int8: aproximadamente 0,4 GB de pesos; en int4 aproximadamente 0,2 GB (requiere cuantizacion manual, no publicada).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para experimentacion; modelos como RTX 3060 (12 GB), RTX 4090 (24 GB) o superiores sobran. En entornos de servidor, A100 o H100 son utiles solo si se ejecutan lotes grandes o experimentos paralelos.
- Cabe con holgura en GPU consumer, incluidas GPU integradas con memoria compartida suficiente.
- Opciones de despliegue: posible con `transformers` (cargando los safetensors), `vLLM`, `llama.cpp` o `Ollama` tras conversion a GGUF; no se publican variantes cuantizadas oficiales.
- Latencia y throughput estimados: no disponibles. Para un modelo de 300M en RTX 4090, cabria esperar decenas de miles de tokens por segundo en generacion, pero es una estimacion general no verificada en este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-FUNCTIONAL-D70-A-200 | 371.491.840 | no disponible | NLL Dolma 2,4323748 | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M | ~300M (familia DataDecide) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (AllenAI) |
| Pythia-410M (EleutherAI) | ~410M | 2.048 tokens | benchmarks publicados | Apache 2.0 (fuera de esta ficha) | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | benchmarks publicados | MIT (fuera de esta ficha) | Hugging Face |

Nota: los datos de Pythia-410M y GPT-2 small se incluyen como referencia de categoria; no provienen de la informacion proporcionada en esta ficha y pueden requerir verificacion. Dentro de la informacion disponible, el unico comparable directo es el modelo base `allenai/DataDecide-dolma1_7-300M`.

## Limitaciones y advertencias

- Checkpoint experimental: etiquetado como `experimental` en tags; no esta pensado para uso en produccion.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar la licencia del modelo base `allenai/DataDecide-dolma1_7-300M` y del corpus Dolma antes de reutilizarlo.
- Sin informacion de idiomas: se desconoce el soporte multilingue y la calidad en castellano.
- Sin informacion de contexto: se desconoce la ventana de contexto soportada; no asumir longitudes superiores a las del modelo base.
- Riesgo de alucinacion: al ser un modelo pequeno de 300M sin ajuste de instrucciones documentado, es esperable una tasa alta de generacion incoherente o erronea.
- Sin pipeline asignado ni informacion de chat template: no es adecuado para uso conversacional directo.
- Datos de rendimiento minimos: solo se publica una NLL de retencion; no hay evaluaciones de seguridad, sesgo ni toxicidad.
- Sesgos conocidos: no disponibles; al entrenarse sobre Dolma, hereda los sesgos y limitaciones de ese corpus (no cuantificados aqui).
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni soporte; la reproducibilidad depende del codigo externo en `adamo1139/OPRD-Link`.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-FUNCTIONAL-D70-A-200-20270101-211258
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/main/olmicro
- Paper/familia DataDecide de AllenAI: no disponible en la informacion proporcionada.
