# voodooquant/Eval-unsloth-Inkling-2-Mini-unsloth-bnb-4bit

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant, es una copia de evaluacion de la version cuantizada a 4 bits en formato bitsandbytes NF4 realizada por Unsloth, fijada a un commit concreto para experimentos de comparacion (registro PTQR). No se trata de una publicacion oficial del autor original, sino de un artefacto de evaluacion que preserva los pesos y nombres de fichero del checkpoint de Unsloth.

El modelo cuenta con aproximadamente 26.390 millones de parametros totales (26.388.641.280 segun los safetensors) y un repositorio de 15,6 GB, coherente con una cuantizacion de 4 bits de ese numero de parametros. La pipeline declarada es image-text-to-text, lo que indica capacidad de procesar imagenes y texto de entrada y generar texto. La etiqueta de arquitectura `inkling2_loop` sugiere un diseno con mecanismos de bucle o iteracion interna, aunque no se dispone de documentacion tecnica detallada en la informacion proporcionada.

La relevancia de esta ficha es acotada: sirve como referencia reproducible para comparativas de cuantizacion (PTQR) y como ejemplo de despliegue de un modelo multimodal de ~26B en 4 bits, pero no debe confundirse con la publicacion canonica. Para uso en produccion conviene remitirse al modelo original de Thinking Machines Lab. La licencia declarada es Apache 2.0, sujeta ademas a la politica de uso aceptable del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `inkling2_loop`); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits bitsandbytes NF4 (esta copia); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la politica de uso aceptable del modelo original) |
| Formato de pesos | safetensors (4 shards: `model-00001-of-00004.safetensors` a `model-00004-of-00004.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo multimodal image-text-to-text con etiqueta de arquitectura `inkling2_loop`, lo que apunta a un transformer con algun mecanismo de iteracion o bucle interno. No se dispone de datos sobre numero de capas, dimension oculta, mecanismo de atencion, tipo de tokenizador ni sobre el encoder visual empleado.

Respecto al entrenamiento, no hay informacion en la documentacion proporcionada sobre volumen de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. Esta copia concreta es una cuantizacion post-entrenamiento a 4 bits NF4 realizada por Unsloth sobre el checkpoint original de Thinking Machines Lab, sin reentrenamiento adicional segun lo indicado. Cualquier afirmacion sobre el proceso de entrenamiento original queda fuera del alcance de esta ficha.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes combinadas con instrucciones en lenguaje natural.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Carga mediante la libreria transformers.
- Capacidades de tool calling, agentes, razonamiento multi-paso, thinking mode, audio o matematicas: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Evaluacion comparativa de cuantizacion: esta copia esta pensada para el registro de experimentos PTQR, de modo que sirve para medir el impacto de la cuantizacion NF4 frente a los pesos originales en tareas de vision-lenguaje.
- Despliegue de bajo coste de un modelo multimodal de ~26B: al ocupar 15,6 GB en disco en 4 bits, permite probar un modelo image-text-to-text grande en hardware con VRAM limitada frente a la version en precision completa.
- Prototipado de asistentes que describen imagenes: se puede usar para generar descripciones o responder preguntas sobre imagenes en entornos de desarrollo, siempre validando la calidad frente al modelo original.
- Investigacion sobre robustez de cuantizacion: util para estudiar como afecta NF4 a tareas multimodales concretas, comparando salidas con el checkpoint de Unsloth sin cuantizar.
- Integracion en pipelines de transformers: al ser compatible con la libreria transformers y con endpoints, se puede incorporar en servicios de inferencia existentes para pruebas controladas.
- Docencia y experimentacion: sirve como ejemplo reproducible de un checkpoint multimodal cuantizado con licencia permisiva para ejercicios de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 4 bits NF4 con ~26,4B parametros, los pesos ocupan aproximadamente 13-14 GB; con overhead de activaciones y cache KV conviene prever al menos 16-20 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la cuantizacion 4 bits; GPUs con menos de 16 GB probablemente no sean viables.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contextos ajustados; en GPUs de 16 GB el margen es muy justo.
- Opciones de despliegue: transformers con bitsandbytes (formato nativo de esta copia); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint concreto y requeririan conversion o soporte especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta copia, 4 bits NF4) | ~26,4B | no disponible | safetensors 4 bits | Apache 2.0 | Copia de evaluacion de Unsloth publicada por voodooquant |
| unsloth/Inkling-2-Mini-unsloth-bnb-4bit | ~26,4B | no disponible | safetensors 4 bits | Apache 2.0 | Checkpoint de origen de esta copia |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Publicacion original de Thinking Machines Lab |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Esta ficha no es la publicacion oficial: es una copia de evaluacion de un tercero (voodooquant) sobre una cuantizacion de Unsloth; para produccion debe preferirse el modelo original de Thinking Machines Lab.
- La cuantizacion NF4 a 4 bits puede degradar la calidad respecto a los pesos en precision completa, especialmente en tareas multimodales sensibles.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad para este checkpoint.
- Cobertura de idiomas no documentada; no se puede garantizar un rendimiento adecuado en castellano sin validacion previa.
- Longitud de contexto no disponible, lo que impide planificar cargas con ventanas largas.
- Aunque la licencia es Apache 2.0, se aplica la politica de uso aceptable del modelo original de Thinking Machines Lab; es responsabilidad del usuario revisarla antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se confirma soporte en motores de inferencia distintos de transformers + bitsandbytes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voodooquant/Eval-unsloth-Inkling-2-Mini-unsloth-bnb-4bit
- Modelo base (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Model card del publicador (commit fijado): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit/blob/22035f8bf3fd71a588d78591f8b3ec45c0994524/README.md
- Ficheros originales en el commit: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit/tree/22035f8bf3fd71a588d78591f8b3ec45c0994524
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
