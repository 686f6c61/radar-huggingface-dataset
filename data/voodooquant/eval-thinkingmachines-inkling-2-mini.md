# voodooquant/Eval-thinkingmachines-Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-thinkingmachines-Inkling-2-Mini`, es una copia de evaluacion que fija los pesos del lanzamiento original del editor para una comparacion experimental (PTQR). No se trata de un modelo nuevo ni de un fine-tuning, sino de un checkpoint congelado del modelo base `thinkingmachines/Inkling-2-Mini`.

El modelo declara 26.388.646.440 parametros totales segun los metadatos de safetensors y un tamano de repositorio de 20,2 GB, lo que es coherente con pesos cuantizados a 8 bits. La model card menciona expertos enrutados (routed experts) en formato NVFP4 y MXFP8, lo que apunta a una arquitectura de mezcla de expertos (MoE) con cuantizacion de precision reducida en las capas de expertos.

La relevancia de esta publicacion es acotada: sirve como referencia reproducible para experimentos de evaluacion comparativa, no como distribucion principal del modelo. Para uso en produccion conviene acudir al repositorio original de Thinking Machines Lab, que contiene la model card completa y los pesos canonicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados en NVFP4 y MXFP8; pipeline image-text-to-text |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta del repo); expertos enrutados en NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a la politica de uso aceptable del editor) |
| Formato de pesos | safetensors (un unico archivo: `model-00001-of-00001.safetensors`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la referencia a expertos enrutados cuantizados en NVFP4 y MXFP8, lo que confirma un diseno de mezcla de expertos con cuantizacion de baja precision en las capas de expertos. El pipeline declarado es image-text-to-text, por lo que el modelo procesa imagenes y texto de forma conjunta. No se especifican el numero de parametros activos por token, el numero de expertos, la dimension oculta ni la estrategia de enrutamiento.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Esta copia, ademas, es un checkpoint de evaluacion: preserva nombres de archivo y contenido del original, sin reentrenamiento ni modificacion de pesos mas alla de la cuantizacion ya presente en el lanzamiento del editor.

## Capacidades

- Generacion de texto conversacional a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Procesamiento de imagenes junto con instrucciones en lenguaje natural, propio de un modelo vision-lenguaje.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de modelos cuantizados: esta copia esta pensada para fijar los pesos del editor y compararlos en el registro de experimentos PTQR; se usaria como referencia reproducible en pruebas de calidad frente a otras variantes de cuantizacion.
- Descripcion automatica de imagenes en catalogos: al ser un modelo image-text-to-text, puede generar descripciones y metadatos a partir de fotografias de producto, integrado en un pipeline de ingesta.
- Asistencia conversacional con soporte visual: atencion a usuarios que adjuntan capturas o imagenes en un chat multi-turno, aprovechando la etiqueta `conversational`.
- Moderacion de contenido multimodal: clasificacion y resumen de imagenes acompanadas de texto en flujos de revision, siempre que se validen las capacidades reales del modelo en pruebas propias.
- Extraccion de informacion de documentos escaneados: lectura de facturas o formularios con texto e imagen combinados, como paso previo a un sistema de extraccion estructurada.
- Prototipado e investigacion: servir como checkpoint de referencia en experimentos academicos sobre cuantizacion de expertos (NVFP4/MXFP8) y su impacto en la calidad, dado su caracter de copia de evaluacion.
- Despliegue en endpoints compatibles: al declarar compatibilidad con endpoints, puede integrarse en servicios de inferencia gestionados para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en safetensors a 8 bits, por lo que se necesita al menos ese margen de memoria para cargar los pesos, mas overhead de activaciones y cache KV (tipicamente varios GB adicionales segun contexto y batch).
- GPU recomendadas: no disponible de forma especifica; por el volumen de pesos, una GPU con 24 GB o mas (por ejemplo, RTX 4090, L40S, A100 40 GB, H100) es el punto de partida razonable.
- Cabe en GPU de consumo: probablemente en tarjetas de 24 GB con cuantizacion de 8 bits, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: la libreria declarada es transformers; vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible. La etiqueta `endpoints_compatible` sugiere integracion con servicios de inferencia gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (esta copia, voodooquant) | 26,4 B | no disponible | Apache 2.0 | Hugging Face, copia de evaluacion |
| thinkingmachines/Inkling-2-Mini (original) | 26,4 B | no disponible | Apache 2.0 | Hugging Face, distribucion canonica |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros editores en la documentacion proporcionada.

## Limitaciones y advertencias

- Esta publicacion es una copia de evaluacion, no la distribucion oficial; para produccion debe usarse el repositorio original de Thinking Machines Lab.
- No hay datos publicados sobre sesgos, tasas de alucinacion o evaluaciones de seguridad en la informacion disponible.
- Se desconoce la longitud de contexto soportada, lo que impide garantizar el rendimiento en documentos o conversaciones largas.
- No se confirman los idiomas soportados; el uso en castellano requiere validacion previa.
- La licencia Apache 2.0 se complementa con la politica de uso aceptable del editor, que puede imponer restricciones adicionales al uso comercial.
- El modelo esta cuantizado a 8 bits con expertos en NVFP4/MXFP8; puede haber perdida de calidad frente a los pesos originales en precision completa, sin que se hayan publicado metricas que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-05, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/voodooquant/Eval-thinkingmachines-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card del editor (commit fijado): https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9/README.md
- Archivos originales (commit fcd43a4241): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
