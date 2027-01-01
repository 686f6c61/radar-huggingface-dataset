# Sandy-sys/era-models

## Resumen

Era's small reader of posts (version 1) es un modelo de clasificación de tokens (token classification) desarrollado por Sandy-sys, derivado del encoder multilingüe jhu-clsp/mmBERT-small y empaquetado en formato GGUF para ejecución en dispositivos Android. Su función es extraer eventos y fechas de textos publicados en redes (posts, captions, carteles, mensajes): para cada día detectado por el código de la aplicación, indica si merece notificación y señala en el propio texto qué evento hay, dónde, de quién y a qué hora.

Con 140.493.696 parámetros totales, el modelo está pensado para inferencia en el móvil y distribuido en dos ficheros GGUF: un encoder cuantizado a 8 bits (164 MB) y unas cabezas de predicción con ocho pesos de agregación (11 MB) que solo interpreta el código propio de la aplicación (`era_reader.cpp`). Al limitarse a señalar palabras presentes en el texto, no puede inventar nombres, lugares ni horas, lo que reduce el riesgo de alucinación en tareas de extracción.

Es relevante porque demuestra un caso de uso completo de extracción estructura de eventos con un modelo de menos de 150 millones de parámetros, entrenado con etiquetas generadas por Gemma 4 31B y con un pipeline cerrado de aplicación móvil, publicado bajo licencia MIT y con métricas de evaluación sobre conjuntos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (mmBERT-small) con cabezas de etiquetado de tokens (token classification) |
| Parametros totales | 140.493.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Aproximadamente 2.000 tokens (piezas de palabras); las páginas más largas se procesan por partes |
| Tipos de cuantizacion | Q8_0 (encoder) y cabezas en GGUF sin cuantización declarada |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/mmBERT-small (MIT) y añade cabezas de etiquetado de tokens entrenadas conjuntamente con el encoder. La salida no es generativa: para cada día detectado por las reglas de la aplicación, las cabezas señalan en el texto original el evento, el lugar, el autor y la hora, además del nombre propio de la publicación. El modelo incluye ocho pesos que combinan las respuestas de las cabezas en una única probabilidad utilizada por la aplicación.

Los datos de entrenamiento proceden de tres fuentes: alrededor de 13.600 páginas y publicaciones web públicas en inglés y hindi (algunas reescritas con estilos de publicación habituales), unas 25.800 listas sintéticas (calendarios de partidos, hojas de fechas, fechas de giras) compuestas con nombres reales y días inventados, y ningún dato de usuarios de Era. Las etiquetas fueron generadas por Gemma 4 31B (Apache-2.0), que leyó cada texto dos o tres veces; un día se acepta como etiqueta cuando al menos dos lecturas lo confirman.

## Capacidades

- Extracción de días y eventos en publicaciones breves (posts, captions) y en páginas largas con múltiples fechas.
- Etiquetado de tokens que señala en el texto el nombre del evento, el lugar, el autor y la hora.
- Detección del nombre propio de la publicación.
- Indicación ("semáforo") de si un día merece notificación al usuario.
- Ejecución en dispositivo (on-device) en Android mediante código C++ propio (`era_reader.cpp`) sobre llama.cpp.
- Soporte de idiomas inglés y hindi.
- Capacidad de preguntar al usuario cuando el modelo no está seguro de un día ("¿Es el 9 de enero?"), mecanismo gestionado por la aplicación y no por el modelo.
- No genera texto libre: no puede inventar entidades ausentes del texto.

## Casos de uso

- Extracción de eventos en redes sociales móviles: al recibir un post o un caption, el modelo identifica fechas y eventos en inglés o hindi y decide si conviene generar una notificación, todo sin salir del dispositivo.
- Lectura de carteles y posters digitales: aplicaciones de agenda personal pueden procesar textos promocionales (conciertos, eventos deportivos, obras) y sacar fecha, lugar y hora como campos estructurados útiles para el calendario.
- Calendarios deportivos y de giras: las listas con muchas fechas (partidos, tours) se procesan para extraer entradas individuales; es un caso de uso en el que el modelo rinde menos (77-75 % de días encontrados) y la revisión manual con preguntas de confirmación lo cubre.
- Gestión de recordatorios en apps de mensajería: mensajes largos de grupos con varias fechas se fragmentan en ventanas de aproximadamente 2.000 tokens y se extraen los días relevantes para sugerir recordatorios.
- Investigación sobre extracción de información con etiquetas sintéticas: el modelo y su pipeline (etiquetado por un LLM mayor, filtrado con doble lectura) sirven como referencia reproducible en condiciones sin datos de usuario reales.
- Despliegue offline en Android: 175 MB de pesos permiten empotrar la lectura de fechas en aplicaciones móviles sin necesidad de enviar textos a servidores, con costes de latencia de ~0,1 s por post en escritorio según el autor.
- Detección de eventos en foros y noticias locales: el modelo puede preprocesar páginas largas en inglés o hindi para localizar fechas de eventos y filtrar candidatos antes de un análisis más costoso.

## Benchmarks y rendimiento

Evaluado el 25 de diciembre de 2026 con las reglas de días de la aplicación frente a las etiquetas de Gemma 4 31B ("acierta" = día correcto con el nombre correcto; las etiquetas donde el modelo mayor no estaba seguro cuentan como error):

| Conjunto | Días encontrados | De lo notificado, correcto |
|---|---|---|
| Publicaciones (1.102 posts de desarrollo) | 91 % | 84 % |
| Páginas largas (210, muchas con varias fechas, desarrollo) | 77 % | 81 % |
| Publicaciones (1.127 posts reservados) | 90 % | 84 % |
| Páginas largas (251 reservadas) | 75 % | 79 % |

El autor indica que, contando las preguntas de confirmación que la aplicación lanza cuando el modelo no está seguro, la cobertura sube al 95 % de todos los días.

## Requisitos de hardware

- VRAM/RAM: 175 MB de pesos (encoder Q8_0 de 164 MB + cabezas de 11 MB), aptos para dispositivos de memoria muy reducida, incluidos móviles Android.
- GPU compatibles: no es necesario GPU; el modelo está pensado para CPU en dispositivo. No hay requisitos o GPU recomendadas publicados.
- Cabe en cualquier GPU de consumo y en CPUs de móviles actuales; no requiere aceleración específica.
- Despliegue: llama.cpp mediante el código C++ propio de la aplicación (`core/engine/src/main/cpp/era_reader.cpp`); las cabezas GGUF no son compatibles con otros programas según el autor.
- Latencia declarada (medida en escritorio, no en móvil): ~0,1 s por publicación habitual y hasta 4 s por página muy larga.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Sandy-sys/era-models | 140,5 M | ~2.000 tokens | Extracción de eventos y fechas (token classification) | MIT |
| jhu-clsp/mmBERT-small (modelo base) | 140,5 M aprox. | no disponible | Encoder multilingüe de propósito general | MIT |
| Gemma 4 31B (etiquetador usado) | 31.000 M aprox. | no disponible | LLM generativo usado para etiquetar y como referencia | Apache-2.0 |

No se dispone de benchmarks comparativos contra modelos de extracción de fechas específicos; no disponible.

## Limitaciones y advertencias

- Solo inglés y hindi: otros idiomas no han sido probados.
- Las listas con muchas fechas son su punto débil: puede asignar a un día el nombre de la fila adyacente.
- No tiene conocimiento del mundo: no puede validar si un post dice la verdad.
- Ventana de aproximadamente 2.000 tokens; las páginas largas se procesan por partes, lo que puede fragmentar contexto.
- Las métricas están medidas en escritorio; el rendimiento en móvil no se ha medido.
- Requiere el código C++ propio de la aplicación para interpretar las cabezas; no es un modelo GGUF "caja cerrada" utilizable con llama.cpp estándar.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright.
- Al emitir etiquetas sobre tokens del texto, no genera entidades nuevas, pero puede fallar y señalar tokens incorrectos del mismo texto.

## Enlaces

- Hugging Face: https://huggingface.co/Sandy-sys/era-models
- Código de la aplicación (release space): https://huggingface.co/spaces/Sandy-sys/era-releases/tree/main/code
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Referencia al modelo etiquetador: https://huggingface.co/google
