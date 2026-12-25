# scrapegoat/Mountain-Goat-Decide-DualTrack-v1

## Resumen

Mountain-Goat Decide DualTrack-v1 es un modelo de decision "System One" desarrollado por ScrapeGoat, disenado para responder preguntas estructuradas de tipo Choice, Noul (si/no) y Score (ordinal) con probabilidades calibradas y sin generar texto. Con 2,49 B de parametros en total (322 M en la pista de texto y 2,17 B en la pista multimodal con representaciones congeladas, mas 3.015.941 parametros de fusion entrenados), resuelve el problema de obtener decisiones maquina-legibles y probabilisticas en una sola llamada, en lugar de prompts generativos dificiles de calibrar.

El modelo acepta estado en texto o JSON, imagenes JPEG/PNG y audio WAV, y soporta mas de 100 idiomas a traves de su pista de texto multilingue, con soporte explicito de ingles, hindi y nepalI. Se distribuye principalmente como API gestionada en backrub.cloud (endpoints `/v1/decide`, `/v1/systemone` y `/v1/chat/completions`), con pesos de fusion entrenados incluidos en el repositorio (`weights/trainable.safetensors`).

Su relevancia radica en la combinacion de salida tipada con probabilidades calibradas, cero tokens generados (coste de salida nulo) y capacidad de enrutado y clasificacion multimodal en una unica peticion, lo que simplifica pipelines de decision en produccion frente a modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-track (pista de texto + pista multimodal con representaciones congeladas) con capa de fusion entrenada; no generativa |
| Parametros totales | 2,49 B (322 M pista de texto + 2,17 B pista multimodal) |
| Parametros activos | 3.015.941 parametros de fusion entrenados en la release activa (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se ofrece como API gestionada; no se documentan formatos cuantizados) |
| Idiomas soportados | 100+ idiomas mediante la pista de texto multilingue; ingles, hindi y nepalI soportados explicitamente |
| Licencia | scrapegoat-api-terms (licencia "other", enlace: https://backrub.cloud/) |
| Formato de pesos | safetensors (`weights/trainable.safetensors`, solo pesos de fusion entrenados) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos pistas ("DualTrack"): una pista de texto de 322 M de parametros y una pista multimodal de 2,17 B de parametros con representaciones congeladas. Sobre ambas se entrena una capa de fusion de 3.015.941 parametros, que es la unica parte entrenada en la release activa (`2027.01.1-dt-v1`). El modelo es no generativo: produce respuestas tipadas (distribuciones de probabilidad, valores si/no y puntuaciones ordinales) en lugar de tokens de texto.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que las salidas son probabilidades calibradas y que el modelo acepta estado en texto o JSON, imagenes JPEG/PNG y audio WAV (decodificado en servidor y remuestreado a 16 kHz mono). La capa de fusion es el componente entrenado que combina las representaciones de ambas pistas.

## Capacidades

- Choice: devuelve una distribucion de probabilidad completa sobre un conjunto de claves de opcion y la opcion seleccionada; optimizado para conjuntos de unas 20 opciones o menos en modo zero-shot.
- Noul: responde preguntas precisas de si/no con una probabilidad y un valor de confianza.
- Score: puntua un elemento sobre niveles ordenados, devolviendo una probabilidad por nivel y una puntuacion ordinal esperada.
- Estado estructurado: acepta estado en texto o JSON junto con instrucciones de pregunta y criterios en una sola llamada.
- Texto multilingue: mas de 100 idiomas mediante la pista de texto; ingles, hindi y nepalI soportados explicitamente.
- Contexto de imagen: acepta una imagen JPEG o PNG como data URL junto al estado de texto.
- Contexto de audio: acepta un clip WAV como data URL; el audio se decodifica en servidor y se remuestrea a 16 kHz mono.
- Endpoints System One: `/v1/decide` (nativo), `/v1/systemone` (alias) y `/v1/chat/completions` (wrapper), con una unica clave y base URL (`https://backrub.cloud/v1`).
- Salida tipada: JSON maquina-legible con probabilidades y cero tokens generados.
- No soporta generacion de texto libre, tool calling ni razonamiento multi-paso agentico segun la documentacion disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta Choice con las categorias (facturacion, tecnico, cuenta); devuelve la opcion seleccionada y la distribucion de probabilidad, lo que permite umbralizar y escalar casos de baja confianza.
- Clasificacion de solicitudes de reembolso: con una pregunta Noul ("¿el remitente pide dinero de vuelta?"), se obtiene una probabilidad calibrada que puede alimentar reglas automaticas de aprobacion o revision manual.
- Moderacion de contenido multimodal: usando la pista de imagen o audio, el modelo puede puntuar con Score la gravedad de un contenido sobre niveles ordenados, devolviendo puntuacion ordinal esperada para priorizar revisiones.
- Triaje de formularios y estado JSON: al aceptar estado estructurado en JSON, encaja en pipelines que ya tienen datos serializados y necesitan decisiones tipadas sin parsear texto generado.
- Atencion multilingue en mercados de India y Nepal: con soporte explicito de hindi y nepalI y mas de 100 idiomas en la pista de texto, permite clasificar y decidir en el idioma del usuario sin traduccion previa.
- Analisis de llamadas o notas de voz: con entrada WAV remuestreada a 16 kHz mono en servidor, se pueden obtener decisiones (por ejemplo, intencion o sentimiento en niveles) directamente desde audio.
- Evaluacion de calidad y scoring ordinal: con preguntas Score se pueden calificar respuestas, productos o casos sobre escalas ordenadas con una probabilidad por nivel, util en ranking y control de calidad.
- Enrutado por imagen en inspeccion o soporte visual: usando la entrada JPEG/PNG junto al estado de texto, se pueden clasificar incidencias visuales (por ejemplo, tipo de defecto) con una distribucion de probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se ofrece como API gestionada en backrub.cloud; no hay requisitos de VRAM publicados para inferencia local.
- Los pesos incluidos en el repositorio son solo los de fusion entrenados (`weights/trainable.safetensors`); el tamano del repo es de 0,0 GB, por lo que no contiene los 2,49 B de parametros completos.
- No se documentan GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo.
- Opciones de despliegue documentadas: API gestionada con endpoints `/v1/decide`, `/v1/systemone` y `/v1/chat/completions`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Se indica que la salida tiene cero tokens generados (`output_tokens: 0` en el ejemplo de uso), lo que elimina el coste de decodificacion generativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mountain-Goat Decide DualTrack-v1 | 2,49 B (3.015.941 de fusion entrenados) | no disponible | Probabilidades tipadas (Choice, Noul, Score); sin texto generado | scrapegoat-api-terms | API gestionada en backrub.cloud + pesos de fusion en HF |
| Modelos de clasificacion de texto tipo BERT/RoBERTa | No disponible en la informacion proporcionada | No disponible | Etiquetas de clase | No disponible | No disponible |
| Modelos generativos tipo LLM para enrutado | No disponible en la informacion proporcionada | No disponible | Texto generado | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto libre, por lo que no sirve para generacion, resumen ni conversacion abierta; solo para decisiones estructuradas.
- Choice esta optimizado para conjuntos de opciones pequenos (aproximadamente 20 o menos en zero-shot); con conjuntos mayores la calidad de la distribucion puede degradarse.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con estados o instrucciones muy largos.
- Una sola pieza de media por peticion: solo se acepta un tipo de media (texto, imagen o audio) por llamada; no se combinan imagen y audio en la misma peticion.
- Audio limitado a WAV y remuestreado a 16 kHz mono en servidor; no se documentan otros formatos.
- Licencia "scrapegoat-api-terms": el uso comercial y las condiciones estan sujetos a los terminos del proveedor en https://backrub.cloud/; conviene revisarlos antes de integrar en produccion.
- Dependencia de API gestionada: el repositorio solo incluye pesos de fusion, no el modelo completo, por lo que la inferencia local no esta documentada.
- Calibracion: aunque se anuncia como "calibrated", no hay benchmarks publicados que verifiquen la calibracion en dominios concretos; se recomienda validar con datos propios antes de usar umbrales automaticos.
- Riesgo de sesgo y alucinacion: no se documentan evaluaciones de sesgo; al devolver probabilidades sobre opciones, un desajuste entre criterios y datos puede producir decisiones erroneas con alta confianza.
- Idiomas: aunque se afirma soporte de mas de 100 idiomas, solo ingles, hindi y nepalI estan explicitamente soportados; el rendimiento en otros idiomas no esta verificado.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/scrapegoat/Mountain-Goat-Decide-DualTrack-v1
- Terminos de licencia / API: https://backrub.cloud/
- Claves de API: https://backrub.cloud/keys/
- Contacto: operations@backrub.cloud
- Pesos de fusion entrenados: `weights/trainable.safetensors` (en el repositorio del modelo)
