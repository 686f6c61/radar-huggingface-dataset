# vllm-sr/mobius-1-FP8

## Resumen

MOBIUS-1 FP8 (`vllm-sr/mobius-1-FP8`) es la version cuantizada en FP8 de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0 de vllm-sr, presentada como "open foundation decision models". A diferencia de un LLM generativo convencional, MOBIUS-1 no produce texto: dado un texto, imagen, video o PDF, responde de una sola pasada ("one read") a un conjunto de preguntas estructuradas —eleccion, si/no, puntuacion, extraccion de campos, spans, verificacion, relaciones, deteccion de objetos y seguimiento en video— devolviendo en cada caso la respuesta junto con su probabilidad.

El modelo combina una torre de vision y un adaptador con un language model de 26,51B parametros y una cabeza de lectura (*readout*) de 1,7M parametros en lugar de la LM head; en total unos 28,4B con la torre de vision (denominado "30B" por su base). Su propuesta diferencial es eliminar la generacion y el parseo de salidas: las decisiones se describen en lenguaje natural y el modelo devuelve probabilidades calibradas sobre opciones, etiquetas o niveles definidos por el usuario, con hasta 4.096 preguntas por peticion en una sola lectura con el runtime vLLM-SR.

Esta build FP8 W8A8 reduce los pesos del language model a 27,9 GB (31,7 GB de descarga con los modulos de vision) y permite servir el modelo con un pico de 36,2 GiB de VRAM en peticiones tipicas y 46,1 GiB en la peticion mas larga (62.812 tokens), lo que lo hace desplegable en una sola GPU de datacenter. Es relevante ahora porque ofrece una alternativa no generativa para routing de modelos, guardrails, evaluacion, grounding de RAG, extraccion documental y compliance, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de decision (transformer con torre de vision, adaptador y readout en lugar de LM head); extensiones con adaptadores y cabezas propias; `custom_code` en transformers |
| Parametros totales | ~28,4B con la torre de vision (language model 26,51B + torre de vision y adaptador + readout de 1,7M). Cada extension anade ~0,1B (relacion ~0,3B). Denominado "30B" por su base |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta mas larga; imagenes de hasta 1,6 megapixeles, hasta 64 por peticion |
| Tipos de cuantizacion | FP8 W8A8: pesos en FP8 E4M3 con una escala por canal de salida y activaciones en FP8 por token cuantizadas en cada llamada; 416 proyecciones del decoder cuantizadas; embedding de tokens, normas, readout FP32 y modulos de vision sin cuantizar. Existen tambien builds BF16 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), libreria transformers |

## Arquitectura y entrenamiento

La informacion disponible describe MOBIUS-1 como un modelo de decision multimodal: un language model de 26,51B parametros combinado con una torre de vision y su adaptador, y una cabeza de lectura de 1,7M parametros que sustituye a la LM head tradicional. El modelo no genera tokens de texto; en una sola lectura del input responde simultaneamente hasta 4.096 preguntas estructuradas (hasta 128 por llamada a `model.decide()`), devolviendo para cada una la respuesta y su distribucion de probabilidad sobre las opciones, niveles o etiquetas proporcionadas. El contexto cubre 65.536 posiciones para la entrada y la pregunta mas larga, con imagenes de hasta 1,6 megapixeles y hasta 64 por peticion, videos de hasta 10 minutos y PDF de hasta 50 paginas leidos como imagenes junto con su capa de texto.

El diseño es extensible: nuevas capacidades se acoplan al nucleo congelado mediante extensiones, cada una con su propio adaptador y cabezas, sin alterar las respuestas del nucleo. Seis extensiones estan integradas: Extract (valor de un campo normalizado), Span (menciones de etiquetas con posicion), Verify (soporte de una respuesta contra su fuente y palabras no respaldadas), Relation (96 tipos de relacion entre dos entidades), Box (localizacion de un objeto descrito en una imagen) y Track (seguimiento en video). En la build FP8 W8A8, 416 proyecciones del decoder se cuantizan a FP8 con una escala por canal de salida y activaciones FP8 por token; el embedding, las normas, el readout FP32 y los modulos de vision permanecen en su precision original.

No se ha proporcionado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Decisiones de eleccion (Choice): hasta 255 opciones, con la opcion seleccionada, su confianza y la probabilidad de todas las opciones.
- Decisiones binarias (Yes/No): verdadero o falso con probabilidad.
- Puntuacion (Score): hasta 10 niveles, con nivel esperado y probabilidad por nivel.
- Extraccion de campos (Extract): valor normalizado (texto, numero o fecha), localizacion y probabilidad, sobre texto o capa de texto de PDF.
- Etiquetado de spans (Span): cada mencion de las etiquetas indicadas con etiqueta, posicion y probabilidad (token-classification).
- Verificacion (Verify): determina si una respuesta esta respaldada por su fuente e identifica las palabras no soportadas (deteccion de alucinaciones).
- Relaciones (Relation): 96 tipos de relacion entre dos entidades, o ninguna, con probabilidad (relation-extraction).
- Vision: deteccion de objetos por descripcion en lenguaje natural (Box) y seguimiento en video (Track, hasta 10 minutos).
- Entradas multimodales: texto o JSON, imagenes (hasta 1,6 Mpx y 64 por peticion), video y PDF (hasta 50 paginas).
- Procesamiento por lotes de preguntas: hasta 4.096 preguntas en una sola lectura con el runtime vLLM-SR, 128 por llamada a `model.decide()`.
- Casos de clasificacion zero-shot, extraccion de informacion, clasificacion de tokens y deteccion de PII y de contenido inseguro segun las etiquetas del repositorio.
- No genera texto: no es un modelo de chat ni de generacion libre.
- No se dispone de informacion sobre capacidades multilingues ni sobre modo de razonamiento explicito.

## Casos de uso

- Routing de modelos y agentes: describir en lenguaje natural las categorias de tarea (por ejemplo, "consulta legal", "peticion de codigo", "charla general") y obtener la probabilidad de cada una en una sola lectura, lo que permite enrutar peticiones a modelos especializados con umbrales de confianza.
- Guardrails y seguridad de contenido: evaluar con Yes/No o Score si un mensaje o una imagen incumple politicas definidas en texto, con probabilidad por nivel de riesgo, sin necesidad de plantillas de prompt ni parseo de salida.
- Grounding de RAG y deteccion de alucinaciones: usar la extension Verify para comprobar si una respuesta generada esta respaldada por el documento fuente e identificar las palabras no soportadas, util como filtro previo a la publicacion.
- Inteligencia documental sobre PDF: extraer campos normalizados (fechas, importes, numeros de contrato) y localizar spans con sus etiquetas sobre la capa de texto y las imagenes de hasta 50 paginas del PDF.
- Deteccion de PII y cumplimiento: etiquetar menciones de datos personales con Span y extraer valores con Extract en documentos y registros de texto, con probabilidad por deteccion para fijar umbrales de revision humana.
- Evaluacion automatizada y senales de recompensa: puntuar respuestas con Score (hasta 10 niveles) o verificarlas contra una referencia, en pipelines de evaluacion de modelos o como recompensa en entrenamiento.
- Grafos de conocimiento y extraccion de relaciones: clasificar la relacion entre pares de entidades sobre uno de 96 tipos y construir aristas con probabilidad asociada.
- Vision y video: localizar objetos descritos en lenguaje natural en imagenes (Box, hasta 64 por peticion) y seguirlos en videos de hasta 10 minutos (Track).
- Busqueda y ranking: usar las probabilidades de Choice como senal de relevancia o clasificacion zero-shot sobre candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si reporta una medida de rendimiento operativa: 1.024 respuestas en 2,7 segundos en una sola AMD Instinct MI325X, con hasta 4.096 preguntas por peticion en una sola lectura mediante el runtime vLLM-SR.

## Requisitos de hardware

- VRAM estimada (build FP8): 36,2 GiB en peticiones tipicas y 46,1 GiB en la peticion mas larga (62.812 tokens), con una peticion a la vez. Los pesos del language model ocupan 27,9 GB; la descarga completa con los modulos de vision es de 31,7 GB.
- GPU recomendadas: por el pico de memoria, una GPU de datacenter con al menos 48 GB, como AMD Instinct MI325X (el autor reporta 1.024 respuestas en 2,7 s) o equivalentes NVIDIA; el modelo no cabe en tarjetas consumer de 24 GB en FP8 con esta configuracion.
- Cabe en GPU consumer: no con los datos reportados para FP8; el autor indica que existe una build INT4 (`vllm-sr/mobius-1-INT4`), aunque no se detallan sus requisitos de memoria.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code` y formato `compressed-tensors`), runtime vLLM-SR para lotes de hasta 4.096 preguntas y API `model.decide()`; el repositorio incluye un Space de demostracion y una API gratuita en `app.vllm-sr.ai`.
- Latencia y throughput: segun el autor, 1.024 respuestas en 2,7 segundos en una AMD Instinct MI325X; no se reportan metricas para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobius-1-FP8 (esta ficha) | ~28,4B con vision (~30B nominal) | 65.536 posiciones | Decision multimodal no generativa (choice, yes/no, score, extract, span, verify, relation, box, track) | Apache-2.0 | Hugging Face (build FP8); builds BF16 e INT4 del mismo autor |
| mobius-1 (BF16) | ~28,4B, mismos componentes | 65.536 posiciones | Identico; version sin cuantizar | Apache-2.0 | Hugging Face (`vllm-sr/mobius-1`) |
| mobius-1-INT4 | ~28,4B nominal, no detallado | no disponible | Identico; version cuantizada a INT4 | Apache-2.0 | Hugging Face (`vllm-sr/mobius-1-INT4`) |
| Modelos generativos multimodales de ~30B | no disponible | no disponible | Generacion de texto con salida parseada | no disponible | no disponible |

No se dispone en la informacion proporcionada de benchmarks que permitan comparar el rendimiento de MOBIUS-1 FP8 con modelos generativos o clasificadores de la misma categoria; las unicas alternativas documentadas son las otras precisiones del mismo modelo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, chat ni razonamiento paso a paso; solo responde tipologias de pregunta predefinidas del nucleo y sus extensiones.
- Riesgo de alucinacion: aunque el modelo devuelve probabilidades y no texto, sus decisiones pueden ser erroneas; las probabilidades no deben interpretarse como garantia de correccion sin evaluacion propia. La extension Verify esta pensada para detectar respaldo de respuestas, no para sustituir revision humana.
- Sesgos y comportamiento por idioma: la informacion disponible no detalla los idiomas soportados ni la composicion del entrenamiento, por lo que no se puede valorar el rendimiento fuera del castellano o del ingles.
- Limites de entrada: imagenes de hasta 1,6 megapixeles y 64 por peticion, videos de hasta 10 minutos, PDF de hasta 50 paginas y 65.536 posiciones de contexto para entrada mas pregunta mas larga; se recomienda validar el rendimiento en el extremo de 62.812 tokens, donde el pico de memoria sube a 46,1 GiB.
- Requiere `custom_code` y `trust_remote_code` en transformers, y el runtime propio vLLM-SR para el lote de 4.096 preguntas; sin el, el limite practico es de 128 preguntas por llamada.
- Memoria: con 36,2-46,1 GiB de pico en FP8, no es desplegable en GPU consumer de 24 GB con esta build.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene verificar las condiciones de las dependencias del runtime y de las extensiones antes de produccion.
- Las cifras de rendimiento reportadas (1.024 respuestas en 2,7 s) corresponden a una configuracion concreta de hardware y peticiones tipicas; no hay datos publicados de latencia en otras GPU ni bajo carga concurrente.

## Enlaces

- Modelo en Hugging Face (esta build): https://huggingface.co/vllm-sr/mobius-1-FP8
- Model card completa (BF16): https://huggingface.co/vllm-sr/mobius-1
- Build INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
