# vllm-sr/mobius-1-FP8

## Resumen

MOBIUS-1 FP8 (`vllm-sr/mobius-1-FP8`) es la version cuantizada en FP8 de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0 de modelos de decision abiertos, desarrollada por vLLM-SR. A diferencia de un LLM generativo convencional, MOBIUS no produce texto: lee una vez una entrada (texto, JSON, imagen, video o PDF) y responde simultaneamente a un conjunto de preguntas devolviendo, para cada una, la etiqueta o nivel elegido junto con su probabilidad.

Esta variante FP8 aplica cuantizacion W8A8 (pesos en FP8 E4M3 con una escala por canal de salida y activaciones en FP8 por token) a las 416 proyecciones del decodificador, manteniendo en precision original las embeddings, las normalizaciones, el readout en FP32 y los modulos de vision. El resultado son 27,9 GB de pesos del modelo de lenguaje (31,7 GB de descarga con los modulos de vision) frente al modelo base BF16, lo que reduce de forma sustancial los requisitos de memoria para despliegue en servidores GPU.

Es relevante porque propone un paradigma distinto al del prompting generativo: hasta 4.096 preguntas sobre una misma entrada en una sola lectura, sin generar ni un token, con soporte de clasificacion zero-shot, extraccion de campos, verificacion de fidelidad, relaciones entre entidades, deteccion de objetos e informacion personal, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con vision tower, adaptador y readout de decision en lugar de LM head; core congelado y extensiones con adaptadores y cabezas propias |
| Parametros totales | ~28,4B con vision tower (26,51B en el modelo de lenguaje + vision tower y adaptador + readout de 1,7M); cada extension anade ~0,1B (relacion ~0,3B). Denominado 30B por su base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 posiciones (entrada y pregunta mas larga) |
| Tipos de cuantizacion | FP8 W8A8: pesos FP8 E4M3 con una escala por canal de salida, activaciones FP8 por token; 416 proyecciones del decodificador cuantizadas; embeddings, normas, readout FP32 y modulos de vision sin cuantizar. Existen builds BF16 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `compressed-tensors`, con `custom_code`) |

## Arquitectura y entrenamiento

MOBIUS-1 emplea una arquitectura multimodal compuesta por un modelo de lenguaje de 26,51B parametros, un vision tower con su adaptador y un readout de 1,7M parametros que sustituye a la LM head clasica. En lugar de decodificar tokens, el modelo realiza una unica pasada sobre la entrada y produce logits de probabilidad sobre conjuntos de opciones, niveles o etiquetas definidos en lenguaje natural. El core esta congelado y es extensible: cada capacidad adicional (Extract, Span, Verify, Relation, Box, Track) se acopla mediante un adaptador y cabezas propias sin alterar las respuestas del core.

La entrada admite texto o JSON, imagenes de hasta 1,6 megapixeles (hasta 64 por peticion), videos de hasta 10 minutos y PDF de hasta 50 paginas, en cuyo caso las paginas se leen como imagen junto con su capa de texto. El contexto alcanza 65.536 posiciones. El detalle del dataset de entrenamiento, el numero de tokens, la composicion de los datos y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion zero-shot en lenguaje natural: tipos de pregunta Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles), con probabilidad para cada opcion.
- Extraccion de campos normalizados (texto, numero o fecha) con localizacion y probabilidad.
- Etiquetado de spans: identificacion de todas las menciones de las etiquetas solicitadas, con posicion y probabilidad.
- Verificacion de respuestas contra su fuente: devuelve si esta respaldada y las palabras no soportadas (deteccion de alucinacion).
- Extraccion de relaciones entre dos entidades, con 96 tipos posibles o "ninguna".
- Deteccion de objetos (Box) descrita en lenguaje natural sobre imagenes y seguimiento (Track) en video.
- Multimodalidad completa: texto, JSON, imagen, video (hasta 10 minutos) y PDF (hasta 50 paginas, imagen + capa de texto).
- Hasta 4.096 preguntas por peticion con el runtime vLLM-SR y hasta 128 por llamada a `model.decide()`.
- Aplicaciones etiquetadas por el autor: routing de modelos, agentes y uso de herramientas, computer use, guardrails, evaluacion de IA y senales de recompensa, grounding para RAG, inteligencia documental, grafos de conocimiento, privacidad y cumplimiento, busqueda y ranking y curacion de datos.

## Casos de uso

- Routing de peticiones en infraestructura de LLM: dado un prompt, MOBIUS puede decidir a que modelo o ruta enviarlo (Choice o Score) en una sola lectura y sin generar texto, integrandose como router semantico delante de un pool de modelos.
- Guardrails y content safety: clasificacion de riesgo por niveles (Score) y preguntas Yes/No sobre politicas de contenido, con probabilidades calibradas por nivel, lo que permite fijar umbrales por caso de uso.
- Grounding para RAG y deteccion de alucinaciones: la extension Verify compara la respuesta generada con su fuente y devuelve las palabras no respaldadas, util como filtro automatico de respuestas antes de exponerlas al usuario.
- Inteligencia documental: extraccion de campos normalizados (fechas, importes, nombres) y spans etiquetados sobre PDF de hasta 50 paginas, leyendo las paginas como imagen junto con su capa de texto.
- Privacidad y cumplimiento (PII): etiquetado de spans de datos personales sobre documentos para redaccion o auditoria, un caso tipico de token classification sin entrenamiento adicional.
- Grafos de conocimiento: extraccion de relaciones entre pares de entidades con 96 tipos y probabilidad asociada, para construir o enriquecer grafos de conocimiento desde corpus documentales.
- Vision y video: deteccion de objetos descrita en lenguaje natural (Box) y seguimiento a lo largo de videos de hasta 10 minutos (Track), por ejemplo para analisis de material audiovisual o inspeccion.
- Evaluacion de IA y senales de recompensa: puntuacion de calidad o utilidad de respuestas generadas (Score) como reward model o juez automatico en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta cifras de rendimiento y memoria del build FP8: 1.024 respuestas en 2,7 s en una AMD Instinct MI325X; 27,9 GB de pesos del modelo de lenguaje; 31,7 GB de descarga total; y pico de memoria GPU, con una peticion a la vez, de 36,2 GiB en peticiones tipicas y 46,1 GiB en la mas larga (62.812 tokens).

## Requisitos de hardware

- VRAM estimada: pico de 36,2 GiB GPU para peticiones tipicas y 46,1 GiB para la peticion mas larga (62.812 tokens), con una peticion a la vez. Pesos del modelo de lenguaje: 27,9 GB; descarga completa: 31,7 GB.
- GPU con memoria suficiente: una AMD Instinct MI325X sirve de referencia para las cifras publicadas por el autor. En terminos de capacidad, una GPU con 48 GB o mas (por ejemplo A6000 o L40S) cubriria el pico maximo reportado; con 40 GB (A100 40 GB) quedaria muy justa para el caso peor.
- GPU consumer: no cabe en consumer GPU (24 GB o menos) en FP8 con los requisitos reportados. El autor ofrece un build INT4 alternativo, pero no se detallan sus requisitos de VRAM.
- Opciones de despliegue: libreria transformers (el repositorio incluye `custom_code`), runtime vLLM-SR para lotes de hasta 4.096 preguntas, y el campo `compressed-tensors` sugiere compatibilidad con el soporte de vLLM para FP8. Tambien existe una Space de demostracion y una API libre.
- Latencia y throughput: 1.024 respuestas en 2,7 s en una MI325X (una lectura, sin generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Paradigma | Licencia |
|---|---|---|---|---|---|
| vllm-sr/mobius-1-FP8 | ~28,4B (con vision) | 65.536 | texto, imagen, video, PDF | decision (sin generacion) | Apache-2.0 |
| vllm-sr/mobius-1 | ~28,4B (con vision) | 65.536 | texto, imagen, video, PDF | decision, pesos BF16 | Apache-2.0 |
| vllm-sr/mobius-1-INT4 | no disponible | no disponible | texto, imagen, video, PDF | decision, cuantizacion INT4 | Apache-2.0 |

No se dispone de datos de modelos comparables de la misma categoria (modelos de decision multimodales sin generacion) en la informacion proporcionada; la comparativa se limita a las variantes oficiales de la propia familia MOBIUS 1.0. Como alternativas funcionales en tareas concretas (verificacion, clasificacion zero-shot, extraccion) existen modelos NLI y clasificadores dedicados de terceros, pero no hay datos en la informacion disponible para compararlos con rigor.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto libre; cualquier caso de uso requiere formular opciones, niveles o etiquetas explicitas.
- Los problemas clasicos de sesgo de los modelos entrenados con datos web no estan documentados en la informacion disponible; se recomienda evaluacion especifica antes de uso sensible.
- Riesgo de alucinacion: reducido por diseno al no generar texto, pero las probabilidades del readout pueden estar mal calibradas en dominios fuera de distribucion; el propio autor incluye la extension Verify para mitigar respuestas no soportadas por la fuente.
- No hay informacion sobre idiomas soportados; no puede asumirse un multilingue uniforme.
- El contexto es de 65.536 posiciones para la entrada y la pregunta mas larga, pero la verificacion de calidad en entradas muy largas (hasta 62.812 tokens) no esta reportada.
- Licencia Apache-2.0: permite uso comercial, pero el repositorio requiere confiar en codigo personalizado (`custom_code` y `compressed-tensors`), por lo que conviene auditar el codigo antes de desplegar en produccion.
- Requiere GPU de alta gama: no es viable en consumer GPU en la variante FP8.
- El pico de memoria reportado asume una peticion a la vez; el escalado en concurrencia puede variar.

## Enlaces

- Hugging Face (modelo FP8): https://huggingface.co/vllm-sr/mobius-1-FP8
- Modelo base BF16: https://huggingface.co/vllm-sr/mobius-1
- Variante INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- API gratuita: https://app.vllm-sr.ai
- Sitio del proyecto vLLM Semantic Router: https://vllm-sr.ai/
