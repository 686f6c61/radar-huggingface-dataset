# strangelab/Laya-Multilingual-Q8-mixed-GGUF

## Resumen

Laya-Multilingual-Q8-mixed-GGUF es una cuantizacion en formato GGUF del modelo base convaiinnovations/laya-multilingual, publicada por el usuario strangelab. No se trata de un modelo generativo, sino de un clasificador de intenciones (intent classification) disenado para enrutamiento multilingue de decisiones, con 321.710.593 parametros totales y un peso de repositorio de 0,3 GB. Su proposito es resolver la clasificacion de intenciones en nueve idiomas (en, es, de, ja, ar, hi, fr, pt, tr) sobre dominios concretos como la programacion de citas, emitiendo una eleccion entre un conjunto cerrado de clases.

La relevancia de esta publicacion radica en su estrategia de cuantizacion mixta: combina capas en Q8_0 con embeddings en Q5_K para reducir el tamano del fichero a 283.138.496 bytes (un 20,7% menos que la version integra en Q8_0, que ocupa 356.866.496 bytes), manteniendo un rendimiento de clasificacion practicamente identico al modelo en F16. Segun los datos declarados por el autor, la version mixta acierta 412 de 810 elecciones de nueve vias, frente a 405 de la version Q8_0 integra y 407 de la F16.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp (probado con la build b13171 sobre Apple M4). No es un modelo de chat ni de generacion de texto libre: su salida es una decision de clasificacion sobre etiquetas predefinidas, lo que lo hace adecuado para pipelines de enrutamiento de bajo coste y baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de clasificacion de intenciones; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 321.710.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta Q8_0 / Q5_K (embeddings en Q5_K); tambien disponible Q8_0 integra y F16 |
| Idiomas soportados | multilingual, en, es, de, ja, ar, hi, fr, pt, tr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base convaiinnovations/laya-multilingual en la informacion proporcionada. Los metadatos indican que se trata de un modelo de clasificacion de texto (pipeline text-classification) con 321.710.593 parametros, orientado a la clasificacion de intenciones y al enrutamiento multilingue de decisiones. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion mixta: se mantienen los embeddings en Q5_K mientras el resto de capas se integran en Q8_0, logrando un fichero de 283.138.496 bytes frente a los 356.866.496 bytes de la version Q8_0 integra y los 658.414.048 bytes de la F16. Segun los datos del autor, esta mezcla preserva la calidad de clasificacion (412 aciertos de 810 frente a 405 en Q8_0 y 407 en F16) y coincide con la version integra en 783 de 810 elecciones (Q8_0) y 778 de 810 (F16). El modelo se evaluo con llama.cpp build b13171 sobre un Apple M4.

## Capacidades

- Clasificacion de intenciones multilingue sobre un conjunto cerrado de clases (nueve intenciones de programacion de citas en las evaluaciones declaradas).
- Enrutamiento de decisiones (decision-model) para seleccionar una accion entre varias opciones.
- Soporte de nueve idiomas: ingles, espanol, aleman, japones, arabe, hindi, frances, portugues y turco.
- Extraccion de caracteristicas (tag feature-extraction en los metadatos del Hub).
- Clasificacion de pares de preguntas y de atributos concretos (objeto y accion) segun las metricas declaradas.
- Inferencia de baja latencia mediante llama.cpp (mediana de 23,79 ms por pregunta simple en la configuracion mixta sobre Apple M4).
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat: el modelo clasifica la peticion del usuario en una de las nueve intenciones de programacion y deriva la conversacion al flujo correspondiente, con latencias de decenas de milisegundos.
- Clasificacion de tickets de soporte multilingue: permite etiquetar solicitudes entrantes en nueve idiomas sin desplegar un modelo por idioma, reduciendo el coste de infraestructura.
- Preprocesado en pipelines de agentes: actua como primer clasificador que decide que herramienta o subflujo activar antes de invocar un LLM generativo, abaratando el coste total.
- Moderacion y triaje de formularios: clasifica el proposito de un mensaje de usuario en aplicaciones de reservas, agenda o atencion al cliente.
- Despliegue en dispositivos de borde: con 283 MB en la version mixta, cabe en moviles, Raspberry Pi o portatiles sin GPU dedicada mediante llama.cpp.
- Investigacion en eficiencia de cuantizacion: sirve como caso de estudio de cuantizacion mixta (Q8_0 + Q5_K) para comparar perdida de calidad frente a tamano de fichero.
- Enrutamiento de bajo coste en produccion: al no requerir GPU de gama alta, puede ejecutarse en CPU con throughput suficiente para clasificacion por lotes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el dataset AmazonScience/massive, con llama.cpp b13171 en Apple M4. Las metricas "correct" indican aciertos sobre el total de elecciones; Brier es el error cuadratico medio de probabilidad sumada.

| Prueba | Metrica | Mixta Q8_0/Q5_K | Q8_0 integra | F16 integra |
|---|---|---|---|---|
| Seis locales iniciales, 9 intenciones | Aciertos / 810 | 412 | 405 | 407 |
| Seis locales iniciales, 9 intenciones | Brier | 0,641787 | 0,642681 | 0,640865 |
| Seis locales iniciales, 9 intenciones | Bytes del fichero | 283.138.496 | 356.866.496 | 658.414.048 |
| Tres locales de confirmacion, 9 intenciones | Aciertos / 405 | 224 | 223 | 226 |
| Tres locales de confirmacion, 9 intenciones | Brier | 0,584504 | 0,582428 | 0,576497 |
| Primeros 135 IDs compartidos, 9 locales | Eleccion simple correcta / 1215 | 636 | 628 | no disponible |
| Primeros 135 IDs compartidos, 9 locales | Ambos pares correctos / 1215 | 773 | 776 | no disponible |
| Primeros 135 IDs compartidos, 9 locales | Atributo (objeto) correcto / 1215 | 1030 | 1034 | no disponible |
| Primeros 135 IDs compartidos, 9 locales | Accion correcta / 1215 | 911 | 909 | no disponible |
| Primeros 135 IDs compartidos, 9 locales | Mediana ms pregunta simple | 23,79 | 23,66 | no disponible |
| Primeros 135 IDs compartidos, 9 locales | Mediana ms par de preguntas | 33,64 | 35,12 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Eleccion simple correcta / 486 | 235 | 236 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Ambos pares correctos / 486 | 284 | 284 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Atributo (objeto) correcto / 486 | 416 | 413 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Accion correcta / 486 | 328 | 331 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Mediana ms pregunta simple | 25,3 | 25,2 | no disponible |
| 54 IDs compartidos adicionales, 9 locales | Mediana ms par de preguntas | 34,39 | 34,13 | no disponible |
| Coincidencia mixta vs Q8_0 integra | Elecciones coincidentes / 810 | 783 | — | — |
| Coincidencia mixta vs F16 integra | Elecciones coincidentes / 810 | 778 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del fichero (283 MB en la version mixta, 357 MB en Q8_0, 658 MB en F16), la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: no se especifican; el autor evaluo sobre Apple M4 (CPU/GPU integrada). Cualquier GPU moderna (RTX 3060 en adelante) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual e incluso en dispositivos de borde.
- Opciones de despliegue: llama.cpp (build b13171 o superior, segun la evaluacion del autor); tambien es compatible con Ollama y otros runners basados en GGUF.
- Latencia y throughput estimados: mediana de 23,79 ms por pregunta simple y 33,64 ms por par de preguntas en la version mixta sobre Apple M4 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Laya-Multilingual-Q8-mixed-GGUF | 321.710.593 | no disponible | GGUF mixto Q8_0/Q5_K | apache-2.0 | Version mixta de 283 MB, 412/810 aciertos declarados |
| convaiinnovations/laya-multilingual (base) | 321.710.593 | no disponible | safetensors (no confirmado) | no disponible | Modelo original sin cuantizar |
| Version Q8_0 integra del mismo modelo | 321.710.593 | no disponible | GGUF Q8_0 | apache-2.0 | 357 MB, 405/810 aciertos declarados |
| Version F16 integra del mismo modelo | 321.710.593 | no disponible | GGUF F16 | apache-2.0 | 658 MB, 407/810 aciertos declarados |

No se dispone de informacion sobre modelos alternativos de la misma categoria (clasificacion de intenciones multilingue cuantizada) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de clasificacion cerrada: no genera texto libre, no soporta tool calling ni razonamiento multi-paso; su uso esta limitado a etiquetar entre clases predefinidas.
- Rendimiento modesto en la tarea evaluada: 412 aciertos de 810 (aproximadamente el 50,9%) en la prueba principal de nueve vias, lo que indica que la tarea es dificil y que el modelo no es fiable para decisiones criticas sin supervision.
- Metricas no verificadas: todos los resultados del model-index estan marcados como `verified: false`; no han sido validados de forma independiente.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos por idioma o dominio.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en asignaciones erroneas de clase con alta confianza; el Brier de 0,64 sugiere una calibracion mejorable.
- Cobertura de idiomas limitada a los nueve declarados; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada: no se especifica el maximo de tokens de entrada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base convaiinnovations/laya-multilingual, que no se detalla en la informacion disponible.
- Repositorio sin descargas ni likes (0/0) y creado en 2026-12-14: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Laya-Multilingual-Q8-mixed-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/AmazonScience/massive
- llama.cpp: https://github.com/ggml-org/llama.cpp
