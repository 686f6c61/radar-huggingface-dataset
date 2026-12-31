# Yyadrael-4444/Wicked-Tutu-StyleTune-26B-A4B

## Resumen

Wicked-Tutu-StyleTune-26B-A4B es un modelo de generacion de texto de la familia Gemma 4, publicado por el usuario Yyadrael-4444, obtenido como fusion (merge) de dos modelos derivados: ReadyArt/Wicked-Tutu-26B-A4B-Final y Gryphe/Gemma-4-26B-A4B-StyleTune-V2. El identificador indica una arquitectura MoE con aproximadamente 26 000 millones de parametros totales y unos 4 000 millones activos, con un enfoque declarado en la model card hacia roleplay, contenido explicito (NSFW), horror, violencia y narrativa erotica, y con la etiqueta "unaligned" para marcar que no incorpora las capas habituales de rechazo por seguridad.

El modelo esta orientado a generacion conversacional en ingles (unico idioma declarado) y se distribuye en formato safetensors con licencia Apache 2.0. La relevancia de esta ficha es sobre todo documental: el repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica un modelo recien creado y sin verificacion de la comunidad. No se dispone de datos de entrenamiento, benchmarks ni evaluacion independiente, y el recuento de parametros del nombre no esta verificado por el autor.

Conviene advertir que los datos ofrecidos se limitan a metadatos y a una model card cuyo contenido sustancial es CSS y maquetacion, por lo que la mayor parte de las especificaciones figuran como no disponibles en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A4B del identificador; detalles no confirmados en la model card |
| Parametros totales | 26 000 millones (segun el nombre del modelo; recuento no verificado por el autor, "no disponible" como dato oficial) |
| Parametros activos | 4 000 millones (segun la nomenclatura A4B; no verificado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 53,1 GB) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de dos modelos base: ReadyArt/Wicked-Tutu-26B-A4B-Final (orientado a narrativa transgresora y roleplay adulto) y Gryphe/Gemma-4-26B-A4B-StyleTune-V2 (un ajuste de estilo sobre la misma familia Gemma 4 MoE). Segun los metadatos, la relacion con ambos es de tipo merge, por lo que no ha habido un entrenamiento adicional documentado por parte del autor de esta publicacion. La model card no especifica el metodo de fusion (por ejemplo, linear, SLERP, TIES o DARE), ni hiperparametros, ni si se aplico alguna fase posterior de calibracion.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO o similares) ni innovaciones tecnicas especificas. Tampoco se describe configuracion de atencion, ventana de contexto, uso de decodificacion especulativa o mecanismos de cuantizacion soportados. La etiqueta "unaligned" sugiere que las capas de rechazo de los modelos originales han sido reducidas o eliminadas durante el proceso de fusion, pero no hay detalle tecnico de como ni en que grado.

## Capacidades

- Generacion de texto en ingles con estilo conversacional y de ficcion.
- Roleplay y narrativa interactiva, incluido contenido erotico explicito y escenas de horror o violencia, segun los tags declarados.
- Continuacion creativa de historias y mantenimiento de personajes, presumiblemente en conversaciones multi-turno (sin datos de longitud de contexto).
- Capacidad bilingue: no disponible; solo se declara ingles.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso o modo de pensamiento extendido: no disponible.
- Codigo y matematicas: no disponible (el modelo no declara capacidades de codigo ni matematicas).
- Vision o audio: no disponible.
- Modo agente: no disponible.

## Casos de uso

- Roleplay adulto y narrativa erotica: el modelo esta ajustado explicitamente para contenido NSFW y roleplay, por lo que es adecuado para aplicaciones de ficcion interactiva para adultos con control de acceso por edad y moderacion de entorno.
- Ficcion de terror y gore: los tags de horror y violencia indican un ajuste hacia descripciones explicitas; puede emplearse en generadores de relatos de terror para publico adulto, con avisos de contenido.
- Escritura creativa sin filtros editoriales: util para autores que necesitan borradores sin rechazos por contenido sensible (violencia, erotismo) en una primera fase de redaccion, siempre que la revision final sea humana.
- Personajes de chatbot con personalidad "unaligned": puede servir de base para personajes con lenguaje soez o temperamento agresivo en experiencias de juego, siempre en entornos cerrados.
- Evaluacion comparativa de tecnicas de merge: el modelo es un caso de estudio interesante para investigadores que analicen como la fusion de dos ajustes de estilo afecta a la coherencia narrativa, al seguimiento de personaje y a la probabilidad de salida insegura.
- Experimentos de red-teaming: por su etiqueta "unaligned", puede usarse en bancos de pruebas internos para medir robustez de filtros y moderadores de terceros frente a modelos sin alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pues el autor no ha publicado configuracion de cuantizacion. Como referencia orientativa y no verificada, un modelo MoE de ~26 000 millones de parametros en bfloat16 requiere aproximadamente 52 GB solo para pesos, lo que excede una unica GPU de consumo; con cuantizacion de 8 bits se situaria alrededor de 26-28 GB, y en 4 bits en torno a 14-16 GB, siempre anadiendo el espacio de cache KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas (inferencia en precision completa): A100 de 80 GB, H100 de 80 GB o dos GPU de 48 GB.
- Cabida en GPU de consumo: en cuantizacion de 4 bits podria caber en tarjetas de 24 GB (RTX 3090, RTX 4090) o de 16 GB con riesgo de desbordamiento a memoria compartida; no hay confirmacion del autor.
- Opciones de despliegue: no documentadas. Por el formato safetensors, la via natural es Transformers, vLLM o TGI si la arquitectura Gemma 4 MoE estuviera soportada; para cuantizacion domestica habria que convertir a GGUF, algo no publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yyadrael-4444/Wicked-Tutu-StyleTune-26B-A4B | ~26B totales / 4B activos (segun nombre, sin verificar) | no disponible | sin benchmarks | Apache 2.0 | repositorio con 0 descargas |
| ReadyArt/Wicked-Tutu-26B-A4B-Final | ~26B / 4B (segun nombre) | no disponible | sin benchmarks publicos en esta informacion | no disponible | modelo base en Hugging Face |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | ~26B / 4B (segun nombre) | no disponible | sin benchmarks publicos en esta informacion | no disponible | modelo base en Hugging Face |

No se han facilitado datos de modelos comparables de otros autores; los unicos puntos de referencia disponibles son los dos modelos base de los que procede la fusion.

## Limitaciones y advertencias

- Contenido explicito por diseno: los tags incluyen NSFW, contenido erotico, horror, violencia y "unaligned"; el modelo no esta pensado para uso general ni para entornos donde se requieran capas de seguridad activas.
- Alucinacion: sin evaluacion publicada; los modelos de roleplay fusionados suelen perder precision factual y capacidad de seguimiento de instrucciones estrictas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado ni garantizado.
- Sesgos: no documentados, pero la ausencia declarada de alineamiento aumenta el riesgo de reproducir estereotipos, lenguaje ofensivo o contenido sensible sin avisos.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de la familia Gemma de origen (si las hubiera) deberian verificarse antes de redistribuir.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validacion de la comunidad ni con tarjeta tecnica sustantiva (la model card es esencialmente CSS).
- Parametros no verificados: el tamano de 26B totales y 4B activos proviene solo del nombre del repositorio, no de un recuento oficial publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Yyadrael-4444/Wicked-Tutu-StyleTune-26B-A4B
- Modelo base 1: https://huggingface.co/ReadyArt/Wicked-Tutu-26B-A4B-Final
- Modelo base 2: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
