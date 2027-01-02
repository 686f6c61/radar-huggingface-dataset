# vllm-sr/mobius-1-INT4

## Resumen

MOBIUS-1-INT4 (`vllm-sr/mobius-1-INT4`) es la compilacion en 4 bits de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0 de modelos de decision de proposito general, desarrollada por vllm-sr y publicada bajo licencia Apache-2.0. No es un modelo generativo convencional: en lugar de producir texto token a token, lee una entrada (texto o JSON, imagenes, video o PDF) una sola vez y responde simultaneamente hasta 4.096 preguntas, devolviendo para cada una la respuesta y su probabilidad sin generar una sola palabra.

La arquitectura conserva el nucleo del modelo base de 26,51B parametros del lenguaje, una torre de vision con su adaptador y un modulo de lectura (readout) de 1,7M parametros que sustituye a la cabeza LM habitual, lo que da unos 28,4B parametros totales. Sobre ese nucleo congelado se enchufan extensiones con sus propios adaptadores y cabezas (Extract, Span, Verify, Relation, Box, Track), de modo que anadir capacidades no altera las respuestas del nucleo.

Su relevancia actual radica en que cubre tareas que normalmente exigen pipelines distintos y modelos separados (clasificacion zero-shot, extraccion de informacion, deteccion de PII, verificacion de alucinaciones, grounding para RAG, deteccion de objetos y seguimiento en video) con una unica pasada de inferencia, lo que reduce latencia y coste en produccion. Esta variante INT4 rebaja los pesos del modelo de lenguaje a 15,7 GB y permite ejecutarlo en una sola GPU de 24 GB con memoria pico de 20,7 GiB en peticiones tipicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de vision + adaptador) con readout de decision en lugar de cabeza LM; codigo personalizado (`muse_glimmer`, `custom_code`) |
| Parametros totales | Aproximadamente 28,4B con la torre de vision (lenguaje: 26,51B; readout: 1,7M; cada extension anade unos 0,1B, la de relacion unos 0,3B). El nombre "30B" proviene del modelo base |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta mas larga |
| Tipos de cuantizacion | INT4 W4A16: pesos en 4 bits en grupos de 128, simetricos (GPTQ), activaciones en BF16; se cuantizan las 416 proyecciones del decodificador y se mantienen sin cuantizar los embeddings de tokens, las normalizaciones, el readout en FP32 y los modulos de vision. Existen tambien variantes BF16 y FP8 del modelo base |
| Idiomas soportados | No disponible (el campo de idiomas no aparece informado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con `compressed-tensors` y con el ecosistema transformers) |

## Arquitectura y entrenamiento

MOBIUS-1 se organiza en torno a un nucleo congelado de lenguaje (26,51B parametros) mas una torre de vision con adaptador que codifica imagenes, fotogramas de video y paginas de PDF (leidas como imagen junto a su capa de texto). En lugar de la cabeza de lenguaje habitual incorpora un readout de 1,7M parametros en FP32 que emite probabilidades sobre las opciones planteadas en cada pregunta. Las extensiones (Extract, Span, Verify, Relation, Box, Track) se acoplan al nucleo congelado mediante adaptadores y cabezas propias, de forma que la incorporacion de una extension no modifica las respuestas del nucleo.

El modelo admite cuatro modalidades de entrada (texto o JSON, imagenes de hasta 1,6 megapixeles y hasta 64 por peticion, video de hasta 10 minutos y PDF de hasta 50 paginas) y seis tipos de pregunta en el nucleo y las extensiones: Choice (hasta 255 opciones), Yes/No, Score (hasta 10 niveles), Extract, Span, Verify, Relation (96 tipos de relacion) y Box/Track. Cada pregunta devuelve la respuesta junto a su probabilidad y, en su caso, la posicion del span o la caja delimitadora. Con el runtime vLLM-SR se pueden hacer hasta 4.096 preguntas por peticion; con `model.decide()` hasta 128.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion, ya que la model card proporcionada no detalla el procedimiento de entrenamiento.

## Capacidades

- Toma de decisiones en una sola pasada: responde hasta 4.096 preguntas sobre una misma entrada (texto, imagen, fotogramas de video o PDF) sin generacion autoregresiva.
- Preguntas de tipo Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles) con distribucion de probabilidad completa sobre las opciones.
- Extension Extract: extrae el valor de un campo normalizado (texto, numero o fecha) con su posicion y probabilidad.
- Extension Span: etiquetado de menciones con etiquetas personalizadas, equivalente a NER, token classification y extraccion de PII.
- Extension Verify: comprobacion de si una respuesta esta respaldada por su fuente y devolucion de las palabras no soportadas (deteccion de alucinaciones, grounding).
- Extension Relation: clasificacion de la relacion entre dos entidades en 96 tipos, con opcion de "ninguna".
- Extension Box: localizacion de un objeto descrito en texto dentro de una imagen (deteccion de objetos open-vocabulary).
- Extension Track: seguimiento de un objeto descrito en texto a lo largo de un video.
- Entradas multimodales y documentales: imagen, video de hasta 10 minutos, PDF de hasta 50 paginas con capa de texto y hasta 64 imagenes por peticion (maximo 1,6 MP por imagen).
- Clasificacion zero-shot con etiquetas descritas en lenguaje natural, sin fine-tuning, plantillas de prompt ni parseo de salida.
- Compatible con endpoints y ecosistema transformers (`endpoints_compatible`); el runtime vLLM-SR amplia a 4.096 preguntas por peticion.
- No dispone de generacion de texto libre: no es un modelo de chat ni de completado autoregresivo.

## Casos de uso

- Guardrails y contenido seguro: clasificacion zero-shot de interacciones de usuario frente a categorias de riesgo definidas en lenguaje natural, con la probabilidad asociada a cada categoria para permitir umbrales configurables.
- Grounding en pipelines RAG: la extension Verify comprueba si la respuesta generada por otro modelo esta respaldada por los fragmentos recuperados y devuelve las palabras no soportadas, util como filtro antes de mostrar la respuesta al usuario.
- Extraccion documental de facturas, contratos y formularios: la extension Extract lee valores normalizados (fechas, importes, identificadores) de PDF de hasta 50 paginas y devuelve su posicion y probabilidad, sin plantillas de parseo.
- Enrutado de modelos (model routing): con preguntas Choice sobre las capacidades de distintos modelos o rutas disponibles y su probabilidad, se decide adonde enviar cada peticion antes de invocar un modelo generativo costoso.
- Deteccion de PII y cumplimiento: la extension Span localiza menciones de entidades sensibles con etiquetas definidas por el equipo y devuelve todos los spans con su posicion, lo que permite redactar o enmascarar antes de almacenar.
- Analisis de video para vigilancia o seguimiento: la extension Track sigue a lo largo de videos de hasta 10 minutos un objeto descrito en texto, y Box localiza objetos en imagenes de hasta 1,6 MP, sin necesitar modelos especializados por clase.
- Evaluacion automatica y reward signals: preguntas Yes/No o Score sobre respuestas candidatas, con distribucion de probabilidad entre niveles, para construir senales de recompensa o criterios de evaluacion reproducibles.
- Grafo de conocimiento y relation extraction: extraccion de relaciones tipadas (96 tipos) entre entidades de documentos, util para construir grafos y enlazar entidades.
- Busqueda y ranking: clasificacion zero-shot de relevancia de documentos o fragmentos frente a una consulta descrita en lenguaje natural, con probabilidades para ordenar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos del modelo de lenguaje en 15,7 GB en INT4 (19,5 GB de descarga incluyendo los modulos de vision). Memoria pico de GPU con los pesos empaquetados y una peticion a la vez: 20,7 GiB en peticiones tipicas y 26,0 GiB en la peticion mas larga (62.812 tokens).
- GPUs recomendadas: no consta una lista oficial, pero por memoria pico cabe en una GPU de 24 GB en peticiones tipicas y requiere al menos 32 GB (por ejemplo, A100 40GB, H100 o GPU equivalentes) para el caso de maxima longitud de 62.812 tokens con los pesos empaquetados.
- Consumer GPU: cabe en tarjetas de 24 GB (RTX 4090 / RTX 3090) para peticiones tipicas; no cabe en GPUs de 16 GB o menos por el tamano de los pesos INT4.
- Opciones de despliegue: ecosistema transformers (formato safetensors, `compressed-tensors`, codigo personalizado con `trust_remote_code`), runtime vLLM-SR para lotes de hasta 4.096 preguntas por peticion y API hospedada en app.vllm-sr.ai. No se informa compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El fabricante indica que una peticion consume el modelo una sola vez para todas las preguntas, pero no publica cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparado, y MOBIUS-1 ocupa una categoria propia (modelo de decision sin generacion) frente a modelos generativos multimodales o clasificadores especializados. La comparativa se limita a caracteristicas verificables:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| mobius-1-INT4 (este) | ~28,4B (INT4) | 65.536 | Decision multimodal sin generacion, hasta 4.096 preguntas por pasada | Apache-2.0 |
| mobius-1 (BF16) | ~28,4B | 65.536 | Mismo modelo en BF16 | Apache-2.0 |
| mobius-1-FP8 | ~28,4B | 65.536 | Mismo modelo en FP8 | Apache-2.0 |

Los tres modelos de la tabla pertenecen a la misma familia y solo difieren en la cuantizacion. No se indican en la informacion disponible modelos de terceros comparables con la misma arquitectura de decision sin generacion.

## Limitaciones y advertencias

- El modelo no genera texto libre; no sirve para tareas de chat, redaccion o completado. Solo responde preguntas estructuradas (Choice, Yes/No, Score y las extensiones).
- El campo de idiomas no esta informado en la model card, por lo que el comportamiento multilingue no esta documentado; conviene validar el rendimiento en castellano antes de produccion.
- Los parametros citados estan marcados como no verificados por el recuento automatico de Hugging Face; el tamano de 30B es una etiqueta del modelo base.
- La cuantizacion INT4 (GPTQ, W4A16) introduce perdida de precision respecto a BF16 y FP8; no se publican comparativas de exactitud entre variantes.
- La memoria pico declarada (20,7 GiB tipica, 26,0 GiB en la peticion mas larga de 62.812 tokens) asume una peticion a la vez; no se documenta el comportamiento en lotes concurrentes.
- El modelo requiere codigo personalizado (`custom_code`, `trust_remote_code`), lo que implica ejecutar codigo de terceros en el entorno de inferencia y revisar la cadena de suministro.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el cumplimiento de notificacion de licencia y las dependencias del codigo personalizado.
- No se publican benchmarks ni cifras de latencia, por lo que las afirmaciones sobre su rendimiento en cada tarea deben validarse en el dominio de uso propio.
- Existe un riesgo de calibracion de las probabilidades devueltas en tareas no vistas durante el entrenamiento; el uso como guardrail o filtro debe acompanarse de umbrales validados.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/mobius-1-INT4
- Tarjeta completa de MOBIUS-1: https://huggingface.co/vllm-sr/mobius-1
- Variante BF16: https://huggingface.co/vllm-sr/mobius-1
- Variante FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Demo (Space): https://huggingface.co/spaces/vllm-sr/mobius-1
- API: https://app.vllm-sr.ai
