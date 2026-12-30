# vllm-sr/mobius-1-INT4

## Resumen

MOBIUS-1-INT4 es la version cuantizada a 4 bits de MOBIUS-1 (30B), un "modelo de decision" multimodal desarrollado por vllm-sr que en lugar de generar texto devuelve probabilidades sobre preguntas planteadas en lenguaje natural. En una sola lectura de la entrada (texto, JSON, imagenes, video o PDF) el modelo puede responder hasta 4.096 preguntas simultaneas con su nivel de confianza, sin emitir ni una palabra: clasificacion zero-shot, preguntas de si/no, puntuaciones por niveles, extraccion de campos, etiquetado de spans, verificacion de afirmaciones contra su fuente, relaciones entre entidades, bounding boxes y seguimiento en video.

El modelo base tiene 65.536 posiciones de contexto, acepta imagenes de hasta 1,6 megapixeles (hasta 64 por peticion), videos de hasta 10 minutos y PDF de hasta 50 paginas (leidos como imagenes junto con su capa de texto). La variante INT4 reduce los pesos del modelo de lenguaje a 15,7 GB (19,5 GB de descarga con los modulos de vision) y permite inferencia con picos de 20,7 GiB de VRAM en peticiones tipicas y 26,0 GiB en la peticion mas larga documentada (62.812 tokens), lo que la hace desplegable en GPUs de 24-32 GB.

Su relevancia radica en un cambio de paradigma para tareas de enrutamiento, guardrails, evaluacion, grounding de RAG y document AI: sustituye la generacion autoregresiva y el parseo de salidas por predicciones calibradas de probabilidad, reduce la latencia frente a generar respuestas largas y evita la alucinacion de etiquetas. Se publica bajo licencia Apache-2.0 y dispone de runtime propio (vLLM-SR) con compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (language model + vision tower con adapter) con readout de 1,7M parametros en lugar de LM head; 416 proyecciones del decoder cuantizadas; extensiones con adapters y cabezas propios. Se mencionan `custom_code` y `compressed-tensors`, pero no se detalla si el backbone es denso o MoE |
| Parametros totales | Aproximadamente 28,4B con la torre de vision (26,51B de lenguaje, torre de vision y adapter, readout de 1,7M); cada extension anade unos 0,1B (relacion ~0,3B). Denominado 30B por su base |
| Parametros activos | No disponible (no se especifica si el backbone es MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta mas larga |
| Tipos de cuantizacion | INT4 W4A16: pesos en 4 bits, grupos de 128, simetrico (GPTQ), activaciones en BF16; embeddings, normas, readout FP32 y modulos de vision sin cuantizar. Formatos disponibles: BF16, FP8 e INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con `transformers`, `compressed-tensors`, `endpoints_compatible`) |

## Arquitectura y entrenamiento

MOBIUS-1 se compone de un modelo de lenguaje de 26,51B parametros, una torre de vision con su adapter y un modulo de readout de 1,7M parametros que sustituye a la cabeza de generacion clasica. La salida no se genera token a token: el modelo lee la entrada una vez y produce, para cada pregunta, la distribucion de probabilidad sobre las opciones, niveles o etiquetas definidas en el prompt. La arquitectura es extensible: el nucleo permanece congelado y las nuevas capacidades se conectan como extensiones con su propio adapter y cabezas, de modo que las respuestas del nucleo no cambian. Las extensiones incluidas son Extract, Span, Verify, Relation (96 tipos de relacion), Box y Track.

La variante INT4 aplica cuantizacion GPTQ W4A16 (grupos de 128, simetrica) a las 416 proyecciones del decoder, dejando en precision original el embedding de tokens, todas las normas, el readout en FP32 y los modulos de vision. Entradas admitidas: texto o JSON, imagenes de hasta 1,6 megapixeles (hasta 64 por peticion), videos de hasta 10 minutos y PDF de hasta 50 paginas, cuyas paginas se procesan como imagenes junto con su capa de texto. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en los datos proporcionados.

## Capacidades

- Clasificacion zero-shot en una sola pasada: hasta 255 opciones por pregunta (Choice), preguntas booleanas (Yes/No) y escalas de hasta 10 niveles (Score), cada una con su probabilidad.
- Hasta 4.096 preguntas por peticion con el runtime vLLM-SR y hasta 128 por llamada a `model.decide()`, sin generar texto.
- Extraccion de campos (Extract) con normalizacion a texto, numero o fecha, acompanado de su localizacion y probabilidad.
- Etiquetado de spans (Span): todas las menciones de las etiquetas especificadas con posicion y probabilidad.
- Verificacion (Verify): comprobacion de si una respuesta esta respaldada por su fuente y devolucion de las palabras no soportadas, util para deteccion de alucinaciones.
- Relacion de entidades (Relation) con 96 tipos predefinidos, o ninguno, con su probabilidad.
- Vision: localizacion de objetos descritos (Box) en imagenes y seguimiento (Track) en video, hasta 10 minutos.
- Procesamiento de documentos: PDF de hasta 50 paginas, combinando capa de texto e imagenes de pagina.
- Aplicaciones declaradas: deteccion de PII, seguridad de contenido, extraccion de informacion, clasificacion de tokens, objetos y relaciones.
- Multilingue: no confirmado; los idiomas soportados no estan disponibles en la informacion.

## Casos de uso

- Enrutamiento entre modelos: el modelo evalua en una sola lectura cual de hasta 255 opciones (modelo, nivel de complejidad, dominio) encaja mejor con la peticion, devolviendo la probabilidad de cada opcion; encaja directamente en frameworks de routing como vLLM Semantic Router sin fase de generacion.
- Guardrails y seguridad de contenido: preguntas de tipo Yes/No y Score (hasta 10 niveles de riesgo o urgencia) sobre la entrada de usuario en una pasada, con umbral configurable a partir de la probabilidad devuelta, reduciendo la latencia frente a un modelo generativo.
- Grounding de RAG y evaluacion de respuestas: Verify comprueba si cada afirmacion del modelo esta soportada por los documentos recuperados y devuelve las palabras no soportadas; es un esquema de evaluacion y senal de recompensa determinista.
- Document AI: lectura de PDF de hasta 50 paginas para extraer campos normalizados (fechas, importes, numeros), etiquetar spans relevantes y ligar entidades con uno de los 96 tipos de relacion, todo con nivel de confianza por salida.
- Cumplimiento y privacidad: deteccion de PII mediante Span sobre texto o PDF, con umbrales por etiqueta, util para pipelines de redactado o auditoria previa a almacenamiento.
- Vision y video: Box localiza en imagen un objeto descrito en lenguaje natural; Track lo sigue en videos de hasta 10 minutos, aprovechable en analisis de grabaciones o inventario visual.
- Curacion de datos e informacion estructurada: clasificacion masiva de registros en JSON con Choice y Score, y construccion de grafos de conocimiento mediante Relation, sin plantillas de prompt ni parseo de salida.
- Agentes y computer use: Yes/No y Choice sobre capturas de pantalla o frames permiten al agente evaluar el estado de la interfaz y decidir la siguiente accion con una probabilidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de resultados enlazada, pero no se incluyen cifras comparativas (tipo MMLU, HumanEval o GSM8K); ademas, se trata de un modelo de decision, por lo que las metricas aplicables serian de calibracion, F1, AUC o precision/recall por tarea, no benchmarks generativos.

## Requisitos de hardware

- VRAM estimada: con pesos mochila empaquetados y una peticion cada vez, 20,7 GiB en peticiones tipicas y 26,0 GiB en la peticion mas larga documentada (62.812 tokens). Los pesos del modelo de lenguaje en INT4 ocupan 15,7 GB; la descarga completa, con modulos de vision, es de 19,5 GB.
- GPUs recomendadas: cualquier GPU con al menos 32 GB de VRAM (A100 40GB, H100, L40S) para maxima holgura con peticiones largas; el modelo cabe en GPUs de 24 GB solo con peticiones cortas y con concurrencia 1, segun los picos indicados.
- GPUs de consumo: candidatas por memorias de 24-32 GB (RTX 4090 24GB, RTX 5090 32GB); con 24 GB no hay margen para el peor caso de 26,0 GiB documentado. No se dispone de datos de VRAM para cuantizaciones GGUF adicionales.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` (`custom_code`, `compressed-tensors`, `endpoints_compatible`), un runtime propio vLLM-SR para hasta 4.096 preguntas por peticion y una API gratuita en `app.vllm-sr.ai`. No se menciona soporte explicito de llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras; la ventaja estructural es que no se genera ningun token, por lo que la latencia escala con la longitud de la entrada y no con la de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vllm-sr/mobius-1-INT4 | ~28,4B (con torre de vision), INT4 W4A16, 15,7 GB de pesos de LM | 65.536 | Decisiones con probabilidad, sin generacion; 4.096 preguntas por peticion | Apache-2.0 | Hugging Face, API vllm-sr.ai, Space |
| vllm-sr/mobius-1 (BF16) | ~28,4B, BF16 | 65.536 | El mismo esquema de decision | Apache-2.0 | Hugging Face |
| vllm-sr/mobius-1-FP8 | ~28,4B, FP8 | 65.536 | El mismo esquema de decision | Apache-2.0 | Hugging Face |
| Alternativas a modelos de clasificacion cero-shot encoder-only (por ejemplo, familia DeBERTa-NLI) | Decenas a cientos de millones | No disponible | Clasificacion texto a texto, sin vision ni video | No disponible | No disponible |

Los tres formatos de MOBIUS-1 comparten arquitectura, contexto y licencia; la diferencia es el compromiso de memoria y precision. No se dispone de datos de benchmarks para comparar rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Es un modelo de decision, no de generacion general: no produce texto libre, razonamiento explicito ni codigo; cualquier tarea de generacion queda fuera de su ambito.
- Idiomas y sesgos: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas. Tampoco se documentan sesgos conocidos.
- Riesgo de alucinacion: el mecanismo de salida son probabilidades sobre opciones; el modelo no inventa texto, pero si puede asignar alta probabilidad a opciones incorrectas. Las probabilidades no deben interpretarse como garantia de calibracion sin evaluacion propia en el dominio.
- Formato de salida: requiere el runtime vLLM-SR o la llamada `model.decide()`; el limite de 128 preguntas por llamada frente a las 4.096 del runtime implica trabajo adicional de orquestacion para el caso masivo.
- Entradas: los videos se limitan a 10 minutos, los PDF a 50 paginas y las imagenes a 1,6 megapixeles y 64 por peticion; entradas mayores deben segmentarse.
- Cuantizacion: la INT4 degrada la precision relativa al BF16 y FP8; para tareas sensibles, conviene comparar contra el original.
- Extensiones: cada una anade parametros (0,1B; Relation ~0,3B) y habria que verificar su comportamiento bajo cuantizacion, ya que la model card no detalla como se cuantizan los adapters de extensiones.
- Licencia: Apache-2.0 permite uso comercial sin restricciones relevantes, pero la cuantizacion y las dependencias de `custom_code` exigen revisar el repositorio antes de desplegar en produccion.
- Estado del modelo: creado el 22 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con 367 descargas y 10 likes; es un lanzamiento reciente sin historial amplio de validacion en produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/vllm-sr/mobius-1-INT4
- Model card completa (BF16): https://huggingface.co/vllm-sr/mobius-1
- Version FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Demo en el Space: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- vLLM Semantic Router: https://vllm-sr.ai/
