# scar-ai/vera-large-3o

## Resumen

vera-large-3o es un modelo multimodal de tipo any-to-any desarrollado por scar-ai, construido como un fine-tuning sobre Qwen/Qwen3.8-27B. A diferencia de los modelos generativos convencionales, no produce texto: recibe texto, imagenes, video y audio junto con preguntas tipadas y devuelve respuestas estructuradas (decisiones, valores, fragmentos, cajas delimitadoras e intervalos temporales) en una sola pasada hacia delante, cada una acompanada de una probabilidad calibrada.

El modelo se enmarca en la familia "vera" y se etiqueta como "system-one" y "decision-model", lo que indica un diseno orientado a inferencia rapida y de bajo coste para tareas de extraccion y clasificacion, en contraste con los modelos de razonamiento multi-paso. Con 25.686.134.277 parametros (unos 25,7 mil millones) y un repositorio de 59,8 GB en safetensors, se posiciona como un primitivo multimodal reutilizable para pipelines de extraccion de informacion, deteccion de PII, grounding visual y temporal, y lectura verbatim de documentos.

Su relevancia actual radica en la propuesta de interfaz: una unica llamada `POST /v1/systemone` (compatible con el formato de Jev) que combina modalidades opcionales (varias imagenes o un video, mas un audio) con texto, codificando cada medio una sola vez por peticion para responder multiples preguntas sobre el. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de Qwen/Qwen3.8-27B; tags: multimodal, any-to-any) |
| Parametros totales | 25.686.134.277 (~25,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que deriva de Qwen/Qwen3.8-27B y de que se trata de un modelo multimodal any-to-any con codificadores para texto, imagen, video y audio. La model card describe el comportamiento funcional: cada medio se codifica una vez por peticion y se comparte entre todas las preguntas de esa peticion, y cada pregunta se responde en una unica pasada hacia delante sin generacion de texto. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

El rasgo tecnico diferencial es la calibracion de las probabilidades de salida y el uso de tipos de respuesta cerrados (`choice`, `score`, `number` con rango p10-p90, `text`, `date`, `spans`, `box`/`boxes`, `when`/`moments`). Las salidas de lectura, spans, cajas y tiempos incluyen un campo `found`, de modo que por debajo de 0,5 el modelo declara que el elemento solicitado no esta presente. Los spans se expresan como desplazamientos en puntos de codigo Unicode sobre el texto enviado (fin excluido), lo que permite enmascararlos directamente.

## Capacidades

- Decisiones tipadas: seleccion unica (`choice`), seleccion multiple, puntuacion (`score`) y si/no.
- Estimaciones numericas con mediana e intervalo p10-p90 (por ejemplo, numero de objetos o de hablantes).
- Lectura verbatim de valores: `text`, `number` con unidad y `date` en ISO 8601.
- Extraccion de fragmentos (`spans`) con desplazamientos de caracteres exactos, orientada a deteccion de PII (nombres, IBAN, telefonos, clausulas).
- Localizacion visual: `box` para un objeto descrito y `boxes` para todos los coincidentes, con recuento.
- Grounding temporal en video y audio: `when` (inicio y fin de un momento, o que nunca ocurre) y `moments` (cada aparicion, con inicio y duracion).
- Procesamiento conjunto de texto, varias imagenes o un video, y un audio por peticion.
- Decisiones sobre audio, incluidas peticiones habladas en varios idiomas.
- No genera texto: todas las respuestas son estructuradas y calibradas.
- Compatibilidad de formato de cable con Jev (`POST /v1/systemone`).

## Casos de uso

- Deteccion y enmascaramiento de PII: se envian documentos o correos con la instruccion "Every piece of personal data" y el modelo devuelve spans con offsets de puntos de codigo Unicode listos para redactar, lo que simplifica el cumplimiento normativo sin post-procesado de texto generado.
- Automatizacion de gastos y facturas: lectura verbatim del total, la fecha y el IVA desde texto OCR o PDF, combinada con una decision sobre si el gasto requiere aprobacion segun la politica, todo en una sola llamada.
- Grounding temporal en video: localizar el inicio y el fin de eventos concretos (por ejemplo, cuando una persona entra en plano) para indexar o recortar clips automaticamente.
- Analisis de llamadas y reuniones: deteccion de temas, peticiones habladas y momentos concretos en el audio, con marcas de inicio y duracion, util para control de calidad o extraccion de acciones.
- Revision documental y de contratos: extraccion de clausulas y obligaciones como spans exactos para alimentar sistemas de gestion contractual o auditoria.
- Automatizacion de interfaces y capturas de pantalla: localizacion de botones o campos mediante `box`/`boxes` en screenshots, como primitivo para agentes de navegacion o RPA.
- Enrutamiento y clasificacion en pipelines: decisiones calibradas sobre que equipo, politica o herramienta aplica a un caso, aprovechando la probabilidad para umbrales de derivacion a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 25,7 mil millones de parametros, en fp16/bf16 se requeririan aproximadamente 51 GB solo para pesos, mas el coste de los codificadores multimodales y las activaciones.
- En cuantizacion de 8 bits cabria en GPUs de 48 GB (A6000, L40S, A100 80 GB con holgura); en 4 bits podria ajustarse a GPUs de 24 GB, aunque no se confirman formatos de cuantizacion soportados.
- GPU recomendadas: no disponibles en la informacion; por tamano, A100 80 GB o H100 son las opciones seguras para fp16, y RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva.
- Opciones de despliegue: la model card apunta a la libreria `vera-s1` (paquete PyPI `vera-s1`) y al endpoint `POST /v1/systemone`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vera-large-3o | ~25,7 mil millones | no disponible | any-to-any, salidas estructuradas calibradas, sin generacion de texto | apache-2.0 | Hugging Face, libreria vera-s1 |
| Qwen/Qwen3.8-27B (modelo base) | ~27 mil millones (segun denominacion) | no disponible | generacion de texto multimodal | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de la misma categoria (primitivos de decision calibrada) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el audio puede contener peticiones habladas en varios idiomas, pero el idioma del modelo es `en`.
- No genera texto libre: no es adecuado para tareas de redaccion, resumen generativo ni conversacion abierta.
- La calibracion de probabilidades es una afirmacion del autor; no se aportan curvas de fiabilidad ni datos de evaluacion que la respalden en la informacion disponible.
- Riesgo de alucinacion mitigado parcialmente por el campo `found` (umbral 0,5), pero la lectura verbatim y los spans pueden contener errores en documentos ruidosos u OCR deficiente.
- Sesgos conocidos: no disponibles; al derivar de un modelo base, puede heredar sesgos de este.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de documentos largos o videos extensos.
- No se especifican requisitos de licencia adicionales; Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la libreria `vera-s1` es especifica del autor, lo que implica dependencia de su ecosistema para el despliegue.
- Los desplazamientos de spans se definen sobre puntos de codigo Unicode (fin excluido); integrarlos con herramientas que usan offsets de bytes requiere conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scar-ai/vera-large-3o
- Pagina del modelo: https://reflexlabs.dev/vera-large-3o
- Paquete PyPI vera-s1: https://pypi.org/project/vera-s1/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
