# Synth-NLP/laya-multilingual-massive-sint-v1-D2

## Resumen

Laya multilingual massive sint v1 D2 es un ajuste fino del checkpoint multilingual de Laya, un modelo de la familia desarrollada por Convai Innovations orientada a la seleccion de intenciones (intent classification) en conversaciones. Este brazo concreto, publicado por Synth-NLP, forma parte de un experimento controlado que compara el efecto de entrenar con datos sinteticos generados por una pipeline agentica frente a datos reales, usando como referencia el modelo hermano `laya-multilingual-massive-real`.

El modelo resuelve una tarea acotada: dada una frase de usuario en portugues de Brasil y un conjunto de opciones de intencion, devolver la opcion correcta. No es un modelo generativo de proposito general, sino un clasificador especializado que se invoca mediante la libreria `laya` con una estructura de pregunta tipo `choice`. Su relevancia actual es metodologica: permite medir hasta que punto los datos sinteticos pueden sustituir a los reales en tareas de comprension de intenciones, con resultados muy cercanos a la referencia real.

El checkpoint tiene 321.908.998 parametros (aproximadamente 322 millones), un tamano contenido que lo situa en la gama de modelos pequenos desplegables en hardware modesto. El repositorio ocupa 0,7 GB en formato safetensors y la licencia es Apache 2.0. El estado declarado por el autor es de investigacion y resultado en curso, con el repositorio marcado como privado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya; familia orientada a seleccion de intenciones, detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | portugues de Brasil (pt-br); el checkpoint base es multilingual, pero el ajuste se limita al portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | `laya` (version de referencia en entrenamiento: `laya.train.finetune` 0.4.14) |
| Tarea (pipeline) | text-classification (intent classification) |
| Modelo base | convaiinnovations/laya (checkpoint multilingual) |
| Datasets de entrenamiento | Synth-NLP/massive-pt-br-sintetico-v1 (fichero `train_laya_D2.jsonl`) |
| Dataset de evaluacion | Synth-NLP/massive-pt-br-avaliacao |
| Descargas / likes | 2 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Laya (no se especifica si es un transformer denso, un encoder clasificador ni la configuracion de capas y atencion). Lo que si se documenta es el procedimiento de ajuste fino: se parte del checkpoint multilingual de Laya y se entrena sobre el fichero `train_laya_D2.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v1`, que combina datos reales con datos sinteticos correspondientes a 30 intenciones nuevas generadas por una pipeline agentica.

La configuracion de entrenamiento usa los valores por defecto de `laya.train.finetune` 0.4.14: 4 epocas, lote efectivo de 64, objetivo `rlcd`, semilla 0, mas la opcion `shuffle_options=("choice",)`, que baraja las opciones de respuesta para evitar que el modelo aprenda sesgos posicionales. Los datos sinteticos fueron generados con Gemma 4 12B y Qwen3.5-9B, y los brazos D incluyen frases derivadas del corpus MASSIVE (Amazon, CC BY 4.0). El autor indica que los pesos del primer entrenamiento de este brazo no se conservaron y que el checkpoint publicado es un reentrenamiento con los mismos datos y configuracion; las metricas reportadas corresponden a este segundo entrenamiento y coinciden con las del original.

## Capacidades

- Clasificacion de intenciones en portugues de Brasil: dado un enunciado y un conjunto de opciones de intencion, devuelve la etiqueta seleccionada mediante el formato de pregunta `choice` de la libreria `laya`.
- Seleccion entre opciones dinamicas: las opciones se pasan en tiempo de inferencia dentro del campo `criteria`, por lo que el conjunto de intenciones no esta fijado en los pesos.
- Robustez ante barajado de opciones: el entrenamiento con `shuffle_options=("choice",)` busca que la prediccion no dependa del orden de las alternativas.
- Generalizacion a escenarios no vistos: el conjunto `nao_vistas` contiene escenarios reservados que nunca se usaron en la generacion de datos sinteticos, y el modelo mantiene un rendimiento alto en ellos.
- Generacion de texto abierta: no documentada; el pipeline declarado es text-classification y el uso previsto es la seleccion de intenciones.
- Tool calling / function calling: no disponible como capacidad documentada.
- Razonamiento multi-paso y agentes: no disponible; el modelo se usa como componente de clasificacion dentro de un agente, no como planificador.
- Vision, audio y modo thinking: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo recibe la frase del usuario y la lista de intenciones disponibles del sistema (por ejemplo, consultar clima, consultar agenda, encender luz) y devuelve la accion correcta, lo que permite dirigir la peticion al handler adecuado en un backend de dialogos.
- Sustitucion de clasificadores basados en reglas o embeddings: con 322 millones de parametros y una licencia Apache 2.0, puede desplegarse como clasificador semantico alli donde un sistema de expresiones regulares o un modelo de similitud coseno no alcanza la precision necesaria en portugues.
- Evaluacion de pipelines de datos sinteticos: sirve como brazo de control en experimentos que miden si los datos sinteticos igualan a los reales; su comparacion directa con `laya-multilingual-massive-real` permite cuantificar la brecha (0,891 frente a 0,889 en `vistas`, 0,727 frente a 0,728 en `nao_vistas`).
- Prototipado rapido de asistentes de voz o texto en portugues: al ser un modelo pequeno, se puede integrar en un servicio de baja latencia que clasifique la intencion antes de invocar un LLM generativo mas costoso, reduciendo el coste por peticion.
- Clasificacion de tickets o mensajes entrantes: aplicable a la categorizacion de solicitudes de soporte en portugues cuando el conjunto de categorias se define en tiempo de ejecucion y cambia con frecuencia.
- Investigacion en comprension de lenguaje en portugues: util como linea base reproducible para estudiar el efecto de datos sinteticos en tareas de NLU de dominio publico derivadas de MASSIVE.
- Filtrado previo en sistemas de moderacion o triaje: clasificar la intencion de un mensaje para decidir si requiere revision humana, siempre que las categorias se ajusten al esquema de opciones soportado.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2 (el azar se situa en 0,050). La columna final reproduce el entrenamiento original, que coincide con el reentrenamiento publicado.

| Conjunto | Acurácia | Macro-F1 | Acurácia (entrenamiento original) |
|---|---:|---:|---:|
| `vistas` | 0,891 | 0,855 | 0,891 |
| `nao_vistas` | 0,727 | 0,679 | 0,727 |

Referencia del modelo entrenado con datos reales: 0,889 en `vistas` y 0,728 en `nao_vistas`. La diferencia entre ambos brazos es de 0,002 puntos en `vistas` y 0,001 en `nao_vistas`, es decir, practicamente nula dentro del margen de redondeo reportado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parametros, en fp32 los pesos ocupan aproximadamente 1,29 GB; en fp16/bf16, unos 0,64 GB; en int8, unos 0,32 GB. A ello hay que sumar el coste de activaciones y del contexto, no documentado.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para fp16; una RTX 3060, RTX 4060, RTX 4090 o superior cubre el modelo con holgura. Para despliegue en servidor, una T4, L4, A10G, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: la via documentada es la libreria `laya` (`laya.load` y `agente.predict`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede confirmar su compatibilidad con esas herramientas.
- Latencia y throughput: no disponibles. Por el tamano del modelo y la tarea de clasificacion, se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Resultado en `vistas` / `nao_vistas` |
|---|---|---|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v1-D2 | 321,9 M | no disponible | Clasificacion de intenciones pt-br | Apache 2.0 | 0,891 / 0,727 |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | Clasificacion de intenciones pt-br | no disponible | 0,889 / 0,728 |
| convaiinnovations/laya (checkpoint multilingual base) | no disponible | no disponible | Modelo base para seleccion de intenciones | no disponible | no disponible |

La comparacion mas relevante es interna al experimento: el brazo sintetico D2 y el brazo real obtienen resultados indistinguibles en la metrica reportada, lo que constituye el hallazgo principal del trabajo. No se dispone de datos de otros clasificadores de intenciones en portugues (por ejemplo, variantes de BERTimbau o modelos derivados de MASSIVE) dentro de la informacion proporcionada, por lo que no se puede establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo declara explicitamente como resultado en curso y el repositorio figura como privado en la model card; no debe tratarse como un artefacto listo para produccion.
- Ambito linguistico restringido: aunque el checkpoint base sea multilingual, el ajuste se ha realizado unicamente sobre portugues de Brasil; el rendimiento en portugues europeo u otros idiomas no esta evaluado.
- Tarea acotada: no es un modelo generativo ni un asistente; solo selecciona entre opciones de intencion proporcionadas en la llamada. Usarlo fuera de ese esquema no esta soportado.
- Dependencia de la libreria `laya`: el formato de invocacion (`type: choice`, `criteria`, `answers`) es especifico de esa libreria, lo que limita la portabilidad a otros stacks de inferencia.
- Riesgo de alucinacion: en esta tarea el riesgo se traduce en seleccionar una intencion incorrecta o no contemplada, especialmente en escenarios alejados de la distribucion de entrenamiento; la caida de 0,891 a 0,727 entre `vistas` y `nao_vistas` cuantifica esa brecha de generalizacion.
- Sesgos: no documentados por el autor. Al derivarse de MASSIVE y de datos sinteticos generados por Gemma 4 12B y Qwen3.5-9B, puede heredar sesgos de esos corpus y generadores, sin que se haya realizado una auditoria especifica.
- Reproducibilidad parcial: los pesos del primer entrenamiento se perdieron y el checkpoint publicado es un reentrenamiento; aunque las metricas coinciden, no es posible verificar el artefacto original.
- Licencia: Apache 2.0 permite uso comercial, pero la atribucion a Convai Innovations (modelo base) y a Amazon (frases derivadas de MASSIVE, CC BY 4.0) debe mantenerse segun indica el autor.
- Sin datos de cuantizacion ni de contexto: no se puede planificar un despliegue en entornos con restricciones de memoria o de longitud de entrada sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v1-D2
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de comparacion con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
