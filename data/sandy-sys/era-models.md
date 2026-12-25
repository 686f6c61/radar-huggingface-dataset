# Sandy-sys/era-models

## Resumen

Era's small reader of posts, version 1 es un modelo de etiquetado de tokens (token classification) desarrollado por Sandy-sys, derivado de mmBERT-small de jhu-clsp y distribuido en formato GGUF. Su tarea concreta es el extracto de fechas y eventos: dado un texto en inglés o hindi (publicaciones en redes, captions, carteles, páginas o mensajes), el modelo indica, para cada fecha detectada y junto con las reglas propias de la aplicación Era, si hay alguien que querría recibir un aviso de ese evento, y señala en las palabras del propio texto qué se celebra, dónde, de quién es y a qué hora, además de señalar el nombre propio de la publicación.

La relevancia del modelo está en su tamaño y despliegue: unos 140,5 millones de parámetros, cuantizado a 8 bits en un fichero de 164 MB más una cabecera de pesos de 11 MB, pensado para ejecutarse en un teléfono Android mediante código C++ propio (`era_reader.cpp`) en lugar de un runtime estándar de transformers. Como sólo puede señalar palabras presentes en el texto, no inventa nombres, lugares ni horas, lo que reduce el riesgo de alucinación en un dominio concreto como es la extracción de eventos y fechas.

El modelo se acompaña de una medición sobre 1.102 publicaciones y 210 páginas largas no vistas durante el entrenamiento: un 91 % de días encontrados en publicaciones y un 84 % de aciertos sobre lo notificado; en páginas largas, 77 % y 81 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer derivado de mmBERT-small |
| Parametros totales | 140.493.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Aproximadamente 2.000 tokens; las páginas largas se leen por partes |
| Tipos de cuantizacion | Q8_0 (8 bits) en GGUF para el encoder |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | MIT |
| Formato de pesos | GGUF (encoder y cabeceras por separado) |

Artefactos del repositorio:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `era-post-reader-1-encoder-q8_0.gguf` | Encoder cuantizado a 8 bits para llama.cpp | 164 MB |
| `era-post-reader-1-heads.gguf` | Cabeceras de etiquetado y ocho pesos de combinación | 11 MB |

Tamano total del repositorio en el Hub: 0,2 GB.

## Arquitectura y entrenamiento

El modelo toma como base el encoder mmBERT-small de jhu-clsp (licencia MIT) al que se le añaden cabeceras de clasificación de tokens que apuntan a palabras del texto: día señalado, nombre asociado, lugar, responsable y hora. El encoder se entrenó junto con esas cabeceras. Las cabeceras están pensadas para ser leídas por código propio de la aplicación Era (`core/engine/src/main/cpp/era_reader.cpp`), y el autor advierte de que ningún otro programa las interpreta; llama.cpp se usa para el encoder, pero las cabeceras no son un pipeline estándar de transformers.

Los datos de entrenamiento consisten en unos 13.600 textos públicos de la web y publicaciones en inglés e hindi, parte de ellos reescritos al estilo de lo que la gente comparte, más unas 25.800 listas sintéticas (calendarios de partidos, fichas de fechas, fechas de giras) compuestas por nombres reales y días inventados. Las etiquetas las generó Gemma 4 31B (Apache-2.0), que leyó cada texto dos o tres veces; una fecha se acepta cuando al menos dos lecturas coinciden. No hay datos de usuarios de Era en el conjunto. No se indica en la información disponible si hubo etapas de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Extracción de fechas y eventos en textos de publicación: señala si un día detectado merece aviso y apunta a las palabras que describen qué, dónde, de quién y a qué hora.
- Identificación del nombre propio de la publicación.
- Aprendizaje extractivo: al apuntar sólo a palabras presentes en el texto, no puede inventar nombres, lugares ni horas.
- Ejecución en dispositivo Android mediante el motor C++ propio de la aplicación Era.
- Multilingüe en inglés e hindi.
- No genera texto libre: la salida son etiquetas sobre tokens, no una respuesta en lenguaje natural.
- No dispone de tool calling, modo thinking, visión, audio ni capacidades de agente; no hay evidencia de estos soportes en la información disponible.

## Casos de uso

- Recordatorios de eventos en publicaciones: al procesar un post en el móvil, el modelo señala la fecha y los campos asociados (qué, dónde, hora) para que la aplicación ofrezca crear un aviso; al funcionar sobre GGUF de 164 MB, es adecuado para ejecución local sin red.
- Lectura de carteles y calendarios de partidos o fechas de gira: los datos sintéticos de entrenamiento (25.800 listas) están orientados a este formato, aunque el propio autor señala que las listas con muchas fechas son el punto débil.
- Indexación de eventos en feeds o captions: en un pipeline de publicaciones, el modelo puede marcar las fechas relevantes y sus atributos en un idioma concreto (en o hi) para filtrar qué contenido entra en una bandeja de notificaciones.
- Extracción en mensajes y páginas largas: con ventana de unos 2.000 tokens y lectura por partes, admite documentos largos como carteles web o notas de prensa con muchas fechas.
- Procesamiento en dispositivo sin conexión: la cuantización Q8_0 y el tamaño de 175 MB con cabeceras permiten empaquetar el modelo en una app Android para escenarios con poca conectividad.
- Filtrado previo de eventos: puede actuar como primera etapa para seleccionar publicaciones relevantes antes de enviarlas a un modelo mayor, ya que sólo extrae lo que está en el texto y no genera contenido.
- Separación por idioma en un mismo flujo: el modelo está entrenado en inglés e hindi, útil en aplicaciones orientadas al mercado indio o a contenidos bilingües de esas dos lenguas.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor se hicieron el 25 de diciembre de 2026 sobre 1.102 publicaciones y 210 páginas largas no vistas en entrenamiento, usando las reglas de días de Era y comparando contra las etiquetas del modelo mayor (Gemma 4 31B). "Acierto" significa fecha correcta bajo el nombre correcto; lo que el modelo mayor marcó como dudoso cuentan como no acertado.

| Conjunto | Dias encontrados | Acierto sobre lo notificado |
|---|---|---|
| Publicaciones | 91 % | 84 % |
| Paginas largas (mayoritariamente con muchas fechas) | 77 % | 81 % |

Advertencia del propio autor: esas mismas publicaciones sirvieron para escoger la versión y ajustar los ocho pesos de combinación, por lo que en textos nuevos cabe esperar algo menos; queda pendiente una medición separada sobre publicaciones nuevas.

Latencia reportada por el autor en ordenador (no en teléfono): aproximadamente 0,1 s para una publicación habitual y hasta 4 s para una página muy larga. No hay datos de throughput.

No se han publicado resultados en benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita; el encoder Q8_0 ocupa 164 MB y las cabeceras 11 MB, por lo que el peso en memoria de los ficheros es de unos 175 MB, más el overhead del runtime.
- GPU recomendadas: no hay recomendaciones publicadas; por tamaño, el modelo cabe en cualquier GPU de consumo con 1-2 GB de VRAM libre.
- Cabe en GPU de consumo: sí, dado el tamaño de los ficheros; no se especifica una lista de GPUs concretas (RTX 4090, etc.) en la información disponible.
- Despliegue: GGUF para llama.cpp para el encoder, y código C++ propio (`era_reader.cpp`) para interpretar las cabeceras; no hay soporte confirmado de vLLM, TGI, Ollama ni transformers estándar.
- Latencia: ~0,1 s por publicación típica y hasta 4 s por página muy larga en ordenador; sin mediciones en móvil.
- Plataforma de destino: Android, ejecución en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Era's small reader of posts, version 1 | 140,5 M | ~2.000 tokens | Token classification (fechas y eventos) | MIT | GGUF en el Hub, requiere código propio para las cabeceras |
| jhu-clsp/mmBERT-small | No disponible en la informacion proporcionada | No disponible | Encoder multilingue base | MIT | Hugging Face |
| Gemma 4 31B | ~31.000 M (estimacion por nombre; no confirmada) | No disponible | Modelo generativo, usado como etiquetador en este caso | Apache-2.0 | Hugging Face |

No hay más comparativas detalladas en la información disponible. La comparación técnica más directa es con su propio base mmBERT-small: el modelo de Era añade cabeceras de extracción de fechas y eventos y un formato de cuantización para móvil, a costa de soportar sólo dos idiomas y con un dominio de aplicación muy acotado.

## Limitaciones y advertencias

- Idiomas: entrenado sólo en inglés e hindi; otros idiomas no se probaron.
- Listas con muchas fechas: es el punto débil declarado; el modelo puede asignar a una fecha el nombre de la fila contigua.
- Sin conocimiento del mundo: no evalúa la veracidad de la publicación, sólo extrae fechas y atributos presentes en el texto.
- Contexto limitado a unos 2.000 tokens; las páginas largas se trocean, con pérdida de coherencia entre partes.
- Las cabeceras son interpretables sólo por el código propio de Era; no se pueden cargar en un pipeline estándar de transformers sin implementación adicional.
- Riesgo de sobreajuste a los datos de evaluación: las publicaciones usadas para medir sirvieron también para escoger la versión y ajustar los ocho pesos; el propio autor advierte de que el rendimiento en textos nuevos será algo menor.
- Latencia en móvil no medida; las cifras publicadas son en ordenador.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia; la base mmBERT-small también es MIT.
- No hay datos de sesgos conocidos publicados; la extracción es extractiva y no generativa, lo que limita el riesgo de alucinación a la asignación de etiquetas erróneas sobre palabras reales.
- No se han publicado resultados en benchmarks estándar de razonamiento, código o matemáticas; este modelo no es apto para esas tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sandy-sys/era-models
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Codigo de la aplicacion y releases: https://huggingface.co/spaces/Sandy-sys/era-releases/tree/main/code
- Referencia al modelo Gemma 4: https://huggingface.co/google
