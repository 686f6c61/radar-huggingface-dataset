# SOTAagi2030/lumen-7b-instruct-release

## Resumen

Lumen-7B-Instruct es un modelo de lenguaje de pesos abiertos, de tipo decoder-only, desarrollado por SOTAagi2030 (citado en la model card como Lumen Research) y publicado en Hugging Face bajo licencia Apache 2.0. Con 7.200 millones de parametros y una ventana de contexto de 32.768 tokens, esta disenado para seguir instrucciones, realizar tareas de analisis y servir como motor en pipelines de generacion aumentada por recuperacion (RAG). Su entrenamiento combina una fase de preentrenamiento amplio con un ajuste fino supervisado sobre instrucciones curadas y una etapa posterior de optimizacion de preferencias.

El interes del modelo reside en su relacion entre tamano y capacidades declaradas: la model card reporta ventajas consistentes frente a dos lineas base de tamano comparable en tareas de adherencia a instrucciones (0,859 frente a 0,733 y 0,721), extraccion de entidades (0,828 frente a 0,640 y 0,629) y recall en contexto largo (0,561 frente a 0,470 y 0,455). Emplea atencion con query agrupada (GQA), lo que reduce el coste de memoria de la cache KV y facilita el despliegue en aceleradores de 24 GB.

La publicacion es reciente y el repositorio presenta un tamano de 0,0 GB con 569 descargas y ningun "like" en el momento de la consulta, lo que sugiere que los pesos podrian no estar completamente subidos o que el artefacto es de reducidas dimensiones. Se trata, por tanto, de un lanzamiento incipiente cuya validacion independiente aun esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion de query agrupada (GQA) |
| Parametros totales | 7,2 mil millones (7.2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para los pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Lumen-7B-Instruct es un transformer decoder-only con atencion de query agrupada, una eleccion que reduce el numero de cabezas de clave y valor respecto a las de query y, con ello, el consumo de memoria de la cache KV durante la inferencia. El checkpoint publicado corresponde al paso de entrenamiento `step_1500` y se distribuye en precision bfloat16. La model card no detalla el numero de capas, la dimension oculta, el numero de cabezas ni el vocabulario, por lo que estos datos deben considerarse no disponibles.

El proceso de entrenamiento consta de dos etapas declaradas: un preentrenamiento amplio seguido de un ajuste fino sobre instrucciones curadas y una optimizacion de preferencias. No se especifica el volumen de tokens de preentrenamiento, la composicion del corpus, la mezcla de idiomas ni el algoritmo concreto de optimizacion de preferencias (RLHF, DPO u otro). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal; las unicas tecnicas confirmadas son GQA y el formato de chat con plantilla de sistema, usuario y asistente.

## Capacidades

- Generacion de texto y seguimiento de instrucciones multi-turno con plantilla de chat que admite mensaje de sistema.
- Razonamiento numerico y resolucion de problemas cuantitativos, con una puntuacion declarada de 0,600 en la suite interna del autor.
- Sintesis de codigo, con 0,664 en la evaluacion de codigo del autor.
- Extraccion de entidades y analisis de sentimiento, con 0,828 y 0,833 respectivamente.
- Resumen de documentos y passages recuperados, con 0,729 en calidad de resumen.
- Recuperacion y uso de contexto largo: la ventana de 32.768 tokens permite procesar documentos extensos y multiples pasajes en una sola llamada; el recall en contexto largo se situa en 0,561.
- Capacidad declarada de manejar prompts con herramientas ("tool-rich prompts"), aunque la model card no documenta un formato especifico de tool calling ni function calling.
- Moderacion y robustez: deteccion de toxicidad (0,824) y resistencia a jailbreak (0,775) segun la suite del autor.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Preguntas y respuestas sobre documentos recuperados (RAG): el modelo puede recibir varios pasajes de hasta 32.768 tokens en el prompt y responder citando el contexto; su puntuacion de precision en recuperacion (0,727) lo hace adecuado para asistentes documentales internos.
- Extraccion estructurada de informes breves: con 0,828 en extraccion de entidades, es util para convertir informes en JSON o tablas con campos definidos mediante un system prompt y ejemplos few-shot.
- Asistencia de redaccion multi-turno: borradores iterativos con instrucciones de estilo, tono y longitud, aprovechando la adherencia a instrucciones (0,859) y el soporte de mensajes de sistema.
- Analisis de sentimiento y clasificacion de resenas: su 0,833 en sentimiento permite clasificar lotes de opiniones de clientes o tickets de soporte en categorias predefinidas.
- Generacion de codigo en prototipos y herramientas internas: con 0,664 en sintesis de codigo, puede integrarse en asistentes de IDE o scripts de automatizacion, siempre con revision humana.
- Resumen de actas, correos y articulos: con 0,729 en calidad de resumen y contexto largo, sirve para condensar hilos de correo o transcripciones en puntos clave.
- Filtrado y moderacion de contenido generado por usuarios: la deteccion de toxicidad (0,824) y la resistencia a jailbreak (0,775) permiten usarlo como primera capa de revision en comunidades o chats.
- Prototipado rapido en entornos con GPU de 24 GB: al ser un modelo de 7,2B en bfloat16, cabe en una sola tarjeta de 24 GB y permite iterar sin infraestructura dedicada.

## Benchmarks y rendimiento

Los resultados proceden de la suite interna del autor, en escala de 0 a 1 (mayor es mejor), redondeados a tres decimales. Las lineas base A y B son modelos abiertos de tamano comparable reproducidos por el autor; no se identifican por nombre.

| Categoria | Benchmark | Baseline-A | Baseline-B | Lumen-7B-Instruct |
|---|---|---|---|---|
| Capacidades nucleares | Precision factica | 0,704 | 0,692 | 0,805 |
| | Razonamiento numerico | 0,512 | 0,498 | 0,600 |
| | Sintesis de codigo | 0,601 | 0,588 | 0,664 |
| | Adherencia a instrucciones | 0,733 | 0,721 | 0,859 |
| Calidad linguistica | Extraccion de entidades | 0,640 | 0,629 | 0,828 |
| | Analisis de sentimiento | 0,708 | 0,695 | 0,833 |
| | Calidad de resumen | 0,655 | 0,641 | 0,729 |
| Seguridad y robustez | Deteccion de toxicidad | 0,760 | 0,748 | 0,824 |
| | Sesgo y equidad | 0,702 | 0,690 | 0,716 |
| | Resistencia a jailbreak | 0,681 | 0,668 | 0,775 |
| Recuperacion y contexto | Precision en recuperacion | 0,659 | 0,647 | 0,727 |
| | Recall en contexto largo | 0,470 | 0,455 | 0,561 |

No se han publicado resultados en benchmarks estandar y verificables de forma independiente (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card solo ofrece su suite propia sin identificar las lineas base ni describir la metodologia de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,4 GB solo para pesos, mas cache KV; con GQA y contexto moderado, el consumo total se situa en torno a 16-20 GB, por lo que cabe en una GPU de 24 GB.
- Cuantizacion: la model card no publica variantes GGUF ni cuantizaciones oficiales; no obstante, al ser un transformer estandar de 7,2B, podria convertirse a 8 bits (unos 7-8 GB) o 4 bits (unos 4-5 GB) con herramientas de la comunidad, aunque esto no esta validado por el autor.
- GPU recomendadas: una RTX 4090 (24 GB) o A10G (24 GB) para inferencia en bfloat16; A100 40/80 GB o H100 para servir con lotes grandes y contexto completo de 32.768 tokens.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) en bfloat16; en tarjetas de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: la model card incluye graficos de latencia para una respuesta de 512 tokens en un acelerador de 24 GB con decodificacion greedy y batching continuo, pero los valores numericos no estan disponibles en el texto; tampoco se publican cifras de throughput.

## Comparativa con modelos similares

La model card no identifica las lineas base A y B, por lo que no es posible comparar contra modelos concretos con datos verificables. A continuacion se resumen los datos disponibles del propio modelo frente a lo que se conoce de la categoria.

| Modelo | Parametros | Contexto | Licencia | Datos de benchmark |
|---|---|---|---|---|
| Lumen-7B-Instruct | 7,2B | 32.768 | Apache 2.0 | Suite propia del autor (ver tabla) |
| Baseline-A (no identificado) | tamano comparable, no disponible | no disponible | no disponible | Reproducido por el autor |
| Baseline-B (no identificado) | tamano comparable, no disponible | no disponible | no disponible | Reproducido por el autor |

Comparativa con alternativas de la misma categoria: no disponible, al no haberse identificado los modelos de referencia ni existir resultados independientes de Lumen-7B-Instruct en benchmarks publicos.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede inventar contenido y que las salidas deben validarse antes de usarse en produccion.
- Sesgos: el modelo puede reflejar sesgos presentes en los datos de preentrenamiento; la puntuacion de sesgo y equidad (0,716) es la mas baja de la suite reportada y apenas supera a las lineas base.
- Contexto largo limitado en recall: con 0,561 en recall de contexto largo, el modelo puede omitir informacion relevante en prompts muy extensos aunque quepa en la ventana de 32.768 tokens.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento fuera del ingles (presumiblemente el idioma principal) no esta garantizado.
- Benchmarks no verificables: los resultados provienen de una suite interna sin metodologia publica y con lineas base anonimas; no deben tomarse como comparacion fiable frente a modelos de referencia del sector.
- Uso previsto restringido: la model card excluye decisiones medicas, legales o financieras sin revision humana y la generacion de contenido no permitido.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni indemnizacion; conviene revisar los terminos del repositorio antes de desplegar.
- Madurez del lanzamiento: repositorio de 0,0 GB, 569 descargas y ningun "like"; los pesos podrian no estar completos o el artefacto ser parcial, lo que exige verificar la integridad antes de integrarlo.
- Formato de prompt sensible: la model card advierte de sensibilidad a formatos de prompt inusuales; conviene usar la plantilla de chat oficial.
- Sin soporte documentado de tool calling: aunque se mencionan prompts con herramientas, no se especifica un esquema de function calling, lo que limita su uso en agentes sin ingenieria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/lumen-7b-instruct-release
- Repositorio de issues del modelo: disponible a traves de la pestana "Community" del repositorio de Hugging Face
- Contacto indicado en la model card: release-team@lumen-research.example
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
