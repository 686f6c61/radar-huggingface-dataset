# vllm-sr/mobius-1-INT4

## Resumen

MOBIUS-1 INT4 (repositorio `vllm-sr/mobius-1-INT4`) es la version cuantizada a 4 bits de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0 de "open foundation decision models", desarrollado por el autor vllm-sr. No es un modelo generativo al uso: en lugar de producir texto token a token, recibe una entrada (texto o JSON, imagenes, video o PDF) y un conjunto de preguntas en lenguaje natural, hace una unica lectura del contenido y devuelve todas las respuestas juntas con su probabilidad, sin generar una sola palabra.

La propuesta tecnica se apoya en una arquitectura multimodal propia denominada `muse_glimmer`, con torre de vision y un modulo de lectura (readout) de 1,7 millones de parametros que sustituye a la cabeza LM clasica. Sobre ese nucleo congelado se enchufan extensiones con adaptadores y cabezas propias para tareas de extraccion, etiquetado de spans, verificacion de afirmaciones, relaciones, deteccion de objetos y seguimiento en video.

Su relevancia actual radica en el coste y la latencia: al no generar texto, las decisiones son deterministas, estructuradas y rapidas, y se pueden describir en palabras llanas (opciones, etiquetas, campos) sin ajuste fino ni plantillas de prompt. La version INT4 reduce los pesos del modelo de lenguaje a 15,7 GB (19,5 GB con los modulos de vision), lo que permite desplegarlo en una unica GPU de 24 GB en peticiones tipicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` multimodal (lector de vision + lenguaje con modulo de lectura en lugar de cabeza LM) |
| Parametros totales | alrededor de 28,4B con la torre de vision (LLM de 26,51B; readout de 1,7M; cada extension suma cerca de 0,1B, la de relacion cerca de 0,3B). Nombrado 30B por su modelo base |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada mas la pregunta mas larga |
| Tipos de cuantizacion | INT4 W4A16: pesos de 4 bits en grupos de 128, simetrico (GPTQ); activaciones en BF16. Tambien disponibles BF16 y FP8 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors) |
| Entradas admitidas | texto o JSON, imagenes (hasta 1,6 megapixeles, hasta 64 por peticion), video (hasta 10 minutos) y PDF (hasta 50 paginas, con capa de texto) |
| Tipos de pregunta | Choice, Yes/No, Score (nucleo); Extract, Span, Verify, Relation, Box, Track (extensiones) |
| Tamano del repositorio | 23,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura multimodal propietaria identificada en los tags como `muse_glimmer`, con un codificador de vision y un adaptador que proyecta las representaciones visuales al espacio del modelo de lenguaje. La peculiaridad es que la cabeza de generacion se sustituye por un readout en FP32 de 1,7 millones de parametros: el modelo lee una vez la entrada y, para cada pregunta, emite una distribucion de probabilidad sobre las opciones, niveles o etiquetas propuestas. Las imagenes se procesan hasta 1,6 megapixeles (hasta 64 por peticion) y las paginas de PDF se leen como imagen junto con su capa de texto.

Sobre el nucleo congelado se Acoplan extensiones que anaden sus propios adaptadores y cabezas: Extract (devuelve el valor normalizado de un campo, su ubicacion y su probabilidad), Span (localiza menciones con etiquetas, posicion y probabilidad), Verify (comprueba si una respuesta esta respaldada por la fuente y senala las palabras no soportadas), Relation (96 tipos de relacion, o "ninguna", con probabilidad), Box (localizacion de un objeto descrito en una imagen) y Track (seguimiento en video). Segun la model card, la incorporacion de extensiones no altera las respuestas del nucleo.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion de esta variante es GPTQ simetrica en grupos de 128 sobre las 416 proyecciones del decodificador, dejando sin cuantizar los embeddings, las normas, el readout FP32 y los modulos de vision.

## Capacidades

- Clasificacion zero-shot: Choice con hasta 255 opciones, Yes/No y Score con hasta 10 niveles, todos con probabilidad por opcion.
- Respuesta conjunta: de 1 a 128 preguntas sobre una misma entrada, en una sola lectura y sin generacion de texto.
- Multimodalidad: texto, JSON, imagenes, fotogramas de video (hasta 10 minutos) y PDF (hasta 50 paginas, imagen y texto).
- Extraccion de informacion: valores normalizados (texto, numero o fecha) con ubicacion y probabilidad.
- Etiquetado de spans con posicion y probabilidad (token-classification).
- Verificacion de afirmaciones contra la fuente y deteccion de alucinaciones (senala las palabras no soportadas).
- Extraccion de relaciones entre entidades con 96 tipos.
- Deteccion de objetos a partir de una descripcion textual (Box) y seguimiento en video (Track).
- Deteccion de PII y clasificacion para seguridad de contenido.
- No dispone de generacion de texto libre, tool calling ni modo de razonamiento explicito: la model card no menciona etiquetas think ni function calling.
- Multilingue: no disponible (los idiomas no estan declarados en la model card).

## Casos de uso

- Enrutamiento de modelos y agentes: dado un prompt del usuario, Choice devuelve que modelo o herramienta conviene invocar con su probabilidad, lo que permite construir routers deterministas sin llamadas generativas adicionales.
- Guardarrailes y seguridad de contenido: clasificar entradas como seguras, dudosas o peligrosas con Score o Yes/No antes de pasar el texto a un LLM generativo, aprovechando que la decision es barata y reproducible.
- Evaluacion de respuestas y recompensas: la extension Verify detecta que partes de una respuesta no estan respaldadas por la fuente, util para metricas de fidelidad en pipelines de RAG o para senales de recompensa en entrenamiento.
- Inteligencia documental: sobre PDFs de hasta 50 paginas, combinando Extract para campos concretos (numeros de contrato, fechas, importes) y Span para entidades en la capa de texto, sin necesidad de plantillas de extraccion.
- Cumplimiento y privacidad: deteccion de PII y de datos sensibles en documentos y textos con las extensiones de span y clasificacion, con probabilidades auditables para decidir si un documento puede procesarse.
- Grafos de conocimiento: extraer relaciones entre pares de entidades con Relation (96 tipos) sobre corpus de texto o PDF para poblar un KG de forma automatizada y con umbral de confianza.
- Vision industrial y video: el modelo Box localiza un objeto descrito en palabras en una imagen y la extension Track lo sigue en videos de hasta 10 minutos, para inspeccion visual o analisis de material audiovisual.
- Descubrimiento y ranking en busqueda: combinar Score sobre candidatos (relevancia, calidad, riesgo) para reordenar resultados con niveles de confianza medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica 20,7 GiB en peticiones tipicas y 26,0 GiB en la peticion mas larga (62.812 tokens), con los pesos empaquetados y una peticion a la vez. Requiere mas de 24 GB para el caso peor; 24 GB es suficiente para la mayoria de peticiones si se asume margen.
- Pesos: 15,7 GB del modelo de lenguaje en INT4; 19,5 GB de descarga incluyendo los modulos de vision.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, A5000, L4 con piezas grandes no garantizadas) para peticiones tipicas; para la ventana maxima, A100 40/80 GB o H100/H200. En consumer GPU solo cabe con holgura en generaciones de 24 GB o superiores.
- Opciones de despliegue: transformers con `compressed-tensors` y `custom_code` (requiere `trust_remote_code`); el formato INT4 W4A16 y los tags `endpoints_compatible` apuntan a despliegue en vLLM y endpoints gestionados. No se declara compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card subraya que no hay generacion de tokens, por lo que la latencia escala con la longitud de la entrada y el numero de preguntas (maximo 128), no con la longitud de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 INT4 (este) | ~28,4B (30B nominal) | 65.536 | Decisiones y clasificacion multimodal sin generacion | Apache-2.0 | Hugging Face, API gratuita, Space |
| MOBIUS-1 BF16 | ~30B | 65.536 | Identico, precision completa | Apache-2.0 | Hugging Face |
| MOBIUS-1 FP8 | ~30B | 65.536 | Identico, 8 bits | Apache-2.0 | Hugging Face |
| Alternativas generativas multimodales de 30B | no disponible | no disponible | Generacion abierta, no clasificacion directa | — | — |

No se dispone de modelos de decision comparables de otros autores en la informacion proporcionada; la comparacion relevante es interna a la propia familia (BF16, FP8 y este INT4), donde la variante INT4 intercambia precision por huella de memoria aproximada de 15,7 GB frente a los pesos en BF16/FP8.

## Limitaciones y advertencias

- No genera texto: cualquier uso que requiera respuestas abiertas, resumenes o redaccion no es cubrible con este modelo; sus salidas son opciones, etiquetas, niveles y posiciones con probabilidad.
- Las probabilidades son confianzas del readout y deben calibarse o filtrarse con umbrales antes de automatizar decisiones en produccion.
- La model card no declara los idiomas soportados, por lo que el comportamiento fuera del ingles o de idiomas no documentados debe validarse empiricamente.
- La ventana de 65.536 posiciones se comparte entre entrada y pregunta; entradas de video extensas o PDF de 50 paginas pueden acercarse al limite de 62.812 tokens y exigir 26 GiB de VRAM.
- No se han publicado benchmarks ni evaluaciones de sesgos en la informacion disponible, lo que impide comparar objetivamente su rendimiento con alternativas.
- Requiere `trust_remote_code` y la arquitectura `muse_glimmer`, soportada por transformers pero no por todos los runtimes; el soporte en motores de inferencia distintos de los contemplados en el tag `endpoints_compatible` no esta documentado.
- La cuantizacion INT4 puede degradar ligeramente el rendimiento respecto a BF16/FP8 en tareas sensibles a la precision, como extraccion de numeros o fechas.
- Licencia Apache-2.0 permisiva, pero conviene verificar el cumplimiento de los derechos de imagen y datos cuando se procesan imagenes, video o PDFs de terceros.

## Enlaces

- Repositorio Hugging Face (INT4): https://huggingface.co/vllm-sr/mobius-1-INT4
- Modelo base (BF16): https://huggingface.co/vllm-sr/mobius-1
- Version FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
