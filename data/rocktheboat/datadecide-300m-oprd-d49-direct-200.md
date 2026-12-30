# RockTheBoat/DataDecide-300M-OPRD-D49-direct-200

## Resumen

DataDecide-300M-OPRD-D49-direct-200 es un checkpoint experimental publicado por el usuario RockTheBoat el 30 de diciembre de 2026. Se trata de un modelo base de tipo Llama de aproximadamente 371,5 millones de parametros obtenido por destilacion de conocimiento (etiqueta `oprd`, knowledge distillation) sobre el modelo allenai/DataDecide-dolma1_7-300M. El identificador indica una ejecucion `d49_direct` partida del checkpoint `step42500-seed-default` y destilada desde un profesor `step45787-seed-default`.

El modelo no resuelve una tarea de producto concreta: es una pieza de investigacion dentro de la familia DataDecide (AllenAI), disenada para estudiar como escalan las recetas de datos y, en este caso, el efecto de la destilacion sobre un modelo de 300 M de parametros. Su relevancia es metodologica: la model card reporta una mejora medible en la perdida de validacion sobre Dolma, de 2,3569 a 2,3607, lo que permite evaluar si la destilacion directa mejora la receta base a ese tamano.

No hay informacion publicada sobre licencia, idiomas, contexto o cuantizaciones; todo ello debe considerarse no disponible a partir de los metadatos del Hub y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only); pesos convertidos a arquitectura Llama |
| Parametros totales | 371.491.840 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamano del repositorio | 0,7 GB |
| Descargas / likes | 0 / 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Llama a la que el autor convirtio los pesos del checkpoint original de DataDecide. Tiene 371,5 millones de parametros totales y un unico tamano de inferencia (modelo denso, no MoE). El contexto maximo no aparece en la model card ni en los metadatos, por lo que no puede confirmarse.

El entrenamiento corresponde a una ejecucion experimental `d49_direct` con destilacion de conocimiento: el checkpoint de partida es `step42500-seed-default` y el profesor es `step45787-seed-default`, presumiblemente un checkpoint mayor de la misma familia. Se uso batch de 64 y un pico de learning rate de 5e-06. La model card indica que el checkpoint publicado corresponde al paso 200 y que la perdida (NLL) en el conjunto de validacion de Dolma evoluciona de 2,3606719 en el modelo inicial a 2,3568827 en este checkpoint. No se detallan el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o etapas posteriores de alineamiento. El codigo de entrenamiento esta enlazado en un repositorio de GitHub (rama `5ed524e`, directorio `olmicro`) bajo el proyecto OPRD-Link.

## Capacidades

- Generacion de texto autoregresiva en formato modelo base: no es un modelo instruct y no esta alineado para seguir instrucciones conversacionales.
- Razonamiento y modelado de lenguaje general heredados de la familia DataDecide; su volumen de parametros (371 M) limita la profundidad del razonamiento.
- Capacidad de codigo y matematicas: no documentada en la model card; cabe esperar solo un nivel superficial, coherente con el tamano y con la ausencia de instrucciones en el dataset de Dolma.
- Tool calling / function calling: no disponible; no se ha entrenado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no hay listado de idiomas ni evaluacion especifica.
- Capacidad especial: destilacion de conocimiento supervisada por un profesor de la misma familia, documentada en la model card.

## Casos de uso

- Estudio de destilacion en modelos pequenos: comparar este checkpoint con el `step42500-seed-default` original sobre el mismo conjunto de evaluacion (NLL en Dolma) para medir el beneficio de 200 pasos de destilacion directa con batch 64 y LR 5e-06.
- Punto de partida para fine-tuning academico: con 371,5 M de parametros cabe en una GPU de consumo, y puede adaptarse a tareas especificas de investigacion con conjuntos pequenos.
- Evaluacion de recetas de datos en la familia DataDecide: usar el checkpoint como una semilla adicional de 300 M en experimentos de scaling laws o comparaciones de datasets (Dolma frente a otros corpus).
- Base para experimentos de clasificacion y encuadernacion (embedding de frases): el modelo base puede fine-tunearse para tareas de clasificacion de texto o extraccion de informacion en entornos con recursos limitados.
- Reproducibility de pipelines de destilacion: el repo enlaza el codigo `olmicro` de OPRD-Link, por lo que puede utilizarse como referencia para validar una implementacion de destilacion paso a paso (incluyendo la conversion a arquitectura Llama).
- Investigacion sobre sesgos y toxicidad a baja escala: su tamano permite ejecutar evaluaciones exhaustivas sobre un modelo de lenguaje pequeno entrenado con Dolma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo informa de la NLL de validacion en Dolma:

| Metrica | Modelo de partida (step42500-seed-default) | Este checkpoint (D49-direct, paso 200) |
|---|---|---|
| NLL en validacion Dolma | 2,3606719 | 2,3568827 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,5 GB de pesos mas la cache de trabajo; en torno a 2-3 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4-0,5 GB de pesos, y algo mas con la cache de atencion.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, etc.). Cabe holgadamente en RTX 3090, RTX 4090, A10, A100 o H100.
- Cabe en consumer GPU: si, en todas las GPU de consumo modernas con 4 GB o mas; tambien puede ejecutarse en CPU mediante llama.cpp si se convierte a GGUF.
- Opciones de despliegue: los pesos estan en safetensors con arquitectura Llama, por lo que son compatibles con vLLM, TGI, llama.cpp (via conversion a GGUF), Ollama y transformers. No hay repositorios GGUF publicados por el autor.
- Latencia y throughput estimados: no disponibles. Por el tamano (371,5 M), en una GPU consumer cabria esperar un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D49-direct-200 | 371,5 M | no disponible | no disponible | safetensors en Hugging Face |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300 M (nominal) | no disponible | no disponible en esta informacion | safetensors en Hugging Face |
| allenai/DataDecide-300M (variantes DataDecide) | ~300 M | no disponible | no disponible en esta informacion | safetensors en Hugging Face |

No se dispone de datos de rendimiento publicados para estos modelos que permitan comparar metricas mas alla de la NLL. La comparativa mas directa es frente al checkpoint de partida `step42500-seed-default`, con la mejora de NLL documentada en la model card.

## Limitaciones y advertencias

- Es un modelo base experimental, no instruct; no debe usarse en produccion para conversacion, agentes ni tool calling sin un fine-tuning previo.
- No hay informacion sobre licencia en la model card ni en los metadatos del Hub. Cualquier uso comercial debe aclararse antes de manera expresa, dado que la licencia del modelo base de AllenAI (allenai/DataDecide-dolma1_7-300M) tampoco consta en los datos disponibles.
- Riesgo de alucinacion alto por tamano reducido (371,5 M) y por la ausencia de alineamiento; la generacion es poco fiable en tareas factuales.
- Sesgos no documentados: al entrenarse sobre Dolma, hereda los sesgos del corpus; no se han publicado evaluaciones de sesgo o toxicidad.
- Limitaciones de idioma: no hay listado de idiomas; el desempeno multilingue es desconocido y probablemente limitado.
- La model card no detalla la longitud de contexto; no se debe asumir un maximo concreto sin comprobarlo en los ficheros de configuracion del repositorio.
- El checkpoint corresponde al paso 200 de una ejecucion experimental concreta; no hay garantia de que sea el mejor estado de la serie ni de que este alineado con el resto de la familia DataDecide.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D49-direct-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
