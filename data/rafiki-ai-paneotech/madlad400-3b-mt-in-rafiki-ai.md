# rafiki-ai-paneotech/madlad400-3b-mt-in-rafiki-ai

## Resumen

El repositorio `rafiki-ai-paneotech/madlad400-3b-mt-in-rafiki-ai` no contiene pesos de un modelo propio, sino una tarjeta de notas de uso publicada por Rafiki AI (PANEOTECH PTY LTD) sobre el modelo abierto `google/madlad400-3b-mt` de Google, que emplea para traduccion entre kiswahili (`sw`), ingles (`en`) y frances (`fr`). El modelo subyacente es un transformer encoder-decoder de la familia T5 (MADLAD-400) con 3.000 millones de parametros y soporte multilingue masivo, publicado bajo licencia Apache-2.0 y libre de restricciones para uso comercial.

La relevancia del documento esta en que documenta los resultados de una evaluacion practica muy acotada (8 frases de cliente por direccion) en un servidor de CPU compartido, lo que proporciona referencias de latencia y calidad reales en lugar de cifras de benchmark idealizadas. El autor declara que el modelo se esta ejecutando en entorno de pruebas y no esta activado en produccion, y lo usa para traduccion de consultas de busqueda de conocimiento, no para texto que lea un cliente final. Conviene tratarlo como material de referencia de terceros sobre `google/madlad400-3b-mt`, no como ficha de un modelo independiente.

## Especificaciones tecnicas

Datos referidos al modelo subyacente `google/madlad400-3b-mt` (revision `fa184c67`), segun la tarjeta de Rafiki AI:

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (MADLAD-400) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8, int8_float32 y float32 (via CTranslate2) |
| Idiomas soportados | `sw` (kiswahili), `en` (ingles), `fr` (frances) en esta tarjeta; el modelo original de Google es multilingue con cobertura amplia |
| Licencia | Apache-2.0 |
| Formato de pesos | Original de Google (no detallado en la tarjeta); el autor lo convierte a CTranslate2 |
| Pipeline (HF) | translation |
| Revision ejecutada | `fa184c67` |
| Tokenizer | SentencePiece (propio de T5) |
| Inferencia | CTranslate2 int8 en CPU, beam 2, 4 hilos |
| Memoria en carga | Aproximadamente 3,3 GB (int8, CPU) |

## Arquitectura y entrenamiento

La tarjeta describe el modelo subyacente como `google/madlad400-3b-mt`, un modelo de traduccion de Google perteneciente a la familia MADLAD-400, con 3.000 millones de parametros y arquitectura T5 (transformer encoder-decoder). El documento de Rafiki AI no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni las tecnicas de alineacion posteriores (RLHF, DPO u otras), por lo que esos datos figuran como no disponibles en esta informacion.

Si se detalla el procedimiento operativo: el modelo se ejecuta convertido a CTranslate2 con cuantizacion int8 en CPU y beam de busqueda 2 con 4 hilos. El autor advierte que el formato de tokens debe ser exactamente el que produce el tokenizer T5: un token de prefijo (`▁`), el token de idioma destino (por ejemplo `<2sw>`), el texto y el token de fin `</s>`. Omitir `</s>` provoca repeticiones y omitir el `▁` trunca palabras. En una comprobacion puntual, las cuantizaciones int8, int8_float32 y float32 produjeron las mismas frases.

## Capacidades

- Traduccion de texto entre kiswahili, ingles y frances, incluyendo direcciones indirectas `sw` a `fr` y `fr` a `sw`.
- Traduccion multilingue en el modelo base de Google (la tarjeta de Rafiki solo documenta los tres idiomas citados).
- Buen rendimiento en traduccion hacia ingles (`sw` a `en` y `fr` a `en`), que es el caso de uso principal del autor.
- Integracion en pipelines de busqueda de conocimiento: traducir la consulta antes de buscar en documentos en otro idioma.
- Ejecucion en CPU sin GPU acelerada mediante CTranslate2 int8.
- Soporte de beam search configurable (beam 2 en la configuracion usada).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en esta informacion.

## Casos de uso

- **Busqueda de conocimiento multilingue:** el autor traduce la consulta del cliente en kiswahili al ingles antes de buscar en la base documental, y la respuesta final la genera otro modelo alojado. Encaja porque la direccion `sw` a `en` es la de mayor calidad medida (chrF 86,2 en su prueba).
- **Traduccion de consultas de busqueda en comercio electronico:** preguntas cortas de envio, pedidos o servicio postventa en `sw`, `fr` o `en`, traducidas para indexacion o recuperacion, con latencia de 2,3 a 3,6 s por frase corta en CPU compartida.
- **Normalizacion de documentos antes de indexar:** convertir documentos en frances o kiswahili a ingles para un indice comun de recuperacion, delegando la voz final del cliente a un modelo mayor.
- **Apoyo a agentes conversacionales multilingues:** el autor lo publica como guia para construir agentes que respondan en kiswahili, frances o ingles, usando el modelo como capa intermedia de traduccion en lugar de como generador de respuestas.
- **Evaluacion comparativa de modelos abiertos para lenguas africanas:** el autor mantiene un indice de modelos abiertos revisados para lenguas africanas, de modo que este modelo puede servir de referencia frente a alternativas como NLLB-200 u Opus-MT.
- **Despliegue on-premise o en entornos con restricciones de salida a internet:** el autor lo descarga y ejecuta alojado en su infraestructura, con caida a un modelo externo cuando tarda o no esta disponible, garantizando continuidad de servicio.
- **Traduccion de borradores internos:** documentos internos o notas de soporte con revision humana obligatoria, dado que la latencia y el coste permiten procesar lotes en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la informacion disponible. La tabla siguiente recoge las mediciones propias del autor: 8 frases de clientes de tienda y servicio por direccion, con referencias escritas manualmente, en CPU, cuantizacion int8, 4 hilos, beam 2, servidor de 24 nucleos compartido y bajo carga alta (el autor califica los tiempos como pesimistas y advierte que chrF es indicativo con tan pocas frases).

| Direccion | chrF | Tiempo mediano | Tiempo mas lento |
|---|---|---|---|
| sw to en | 86,2 | 3,5 s | 4,2 s |
| fr to en | 90,6 | 2,9 s | 4,5 s |
| en to sw | 58,8 | 3,0 s | 3,9 s |
| en to fr | 89,5 | 3,0 s | 6,2 s |
| sw to fr | 73,6 | 3,6 s | 4,5 s |
| fr to sw | 59,9 | 2,3 s | 2,9 s |

Otras mediciones del autor:

- Tiempo de carga del modelo: 4 a 10 s; memoria: aproximadamente 3,3 GB.
- Comprobacion posterior (26 de diciembre de 2026): "Your payment was received. Thank you." se tradujo a "Malipo yako imepokelewa. Asante sana." en 1,45 s, con concordancia incorrecta (*malipo* requiere *yamepokelewa*) y un adverbio añadido.
- Calidad hacia ingles: 3 de las 8 preguntas en kiswahili quedaron identicas a la referencia y una diferencio solo un plural; la mayoria fueron cercanas, pero una cambio el dia de la semana.

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU. En CPU con int8 el autor reporta aproximadamente 3,3 GB de memoria residente.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo indica que una GPU o mas hilos aceleran el proceso.
- Cabe en GPU de consumo: no disponible (no se documentan pruebas en RTX 4090 u otras).
- Configuracion medida: CPU de 24 nucleos compartida, 4 hilos asignados, CTranslate2 int8, beam 2; una peticion a la vez por copia.
- Despliegue: CTranslate2 (runtime usado por el autor). La tarjeta no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia: medianas de 2,3 a 3,6 s por frase corta en CPU, con maximo de 6,2 s; carga de 4 a 10 s.
- Throughput: no disponible; el autor indica una peticion simultanea por copia.
- Empaquetado: los wheels Linux de CTranslate2 4.5.0 requieren pila ejecutable, rechazada por versiones recientes de glibc; el autor limpia el flag de la libreria y señala que CTranslate2 4.6 o posterior deberia corregirlo, sin probarlo aun.

## Comparativa con modelos similares

El autor compara su eleccion con dos alternativas explicitas; el resto de datos se referencian a lo declarado en la tarjeta.

| Modelo | Parametros | Licencia | Observaciones segun la tarjeta |
|---|---|---|---|
| MADLAD-400 3B MT (`google/madlad400-3b-mt`) | 3B | Apache-2.0 | Uso comercial permitido, sin gating; modelo unico para todas las direcciones entre los idiomas soportados |
| NLLB-200 (todos los tamanos) | No disponible en la tarjeta | CC-BY-NC-4.0 | Restringido a uso no comercial, no sirve para un producto de pago |
| Opus-MT (Marian) | No disponible en la tarjeta (el autor indica "mucho mas pequeños") | Permitido con atribucion para la mayoria de pares | Requiere un modelo por par de idiomas y rinde peor en kiswahili |
| Contexto de comparacion | No disponible | No disponible | Longitud de contexto y benchmarks comparados no figuran en la informacion |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una tarjeta descriptiva de un modelo de Google. Descargar el modelo desde su pagina oficial y respetar su licencia.
- Hacia kiswahili la salida es literal y falla la concordancia de clases nominales (*malipo yako imepokelewa* en lugar de *yamepokelewa*), ademas de añadir palabras no presentes en el original (*sana*). No adecuado para respuestas a clientes.
- Riesgo de sustitucion de dias de la semana: "Jumanne ijayo" (proximo martes) llego a traducirse como "next Thursday". No usar sin revision para fechas, importes ni datos accionables.
- Evaluacion muy reducida: 8 frases por direccion, escritas por el autor, solo de preguntas de tienda y servicio; sin revision por hablantes nativos de las puntuaciones chrF.
- Velocidad limitada en CPU: medianas de 2,3 a 3,6 s por frase corta y una peticion simultanea por copia; el autor recomienda GPU o mas hilos.
- Sensibilidad al formato de tokens: sin `</s>` el modelo repite texto; sin el token de prefijo `▁` trunca palabras.
- Problema de empaquetado en CTranslate2 4.5.0 con glibc recientes por la pila ejecutable; corregido en principio, segun el autor, en CTranslate2 4.6 o posterior, pero no verificado.
- Estado declarado: en entorno de pruebas, no activado en produccion (a fecha 26 de diciembre de 2026).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restriccion de licencia para uso comercial: la tarjeta declara Apache-2.0, sin gating y con uso comercial permitido; las cifras y el texto de la tarjeta se publican por PANEOTECH PTY LTD bajo la misma licencia.

## Enlaces

- Repositorio de la tarjeta: https://huggingface.co/rafiki-ai-paneotech/madlad400-3b-mt-in-rafiki-ai
- Modelo subyacente: https://huggingface.co/google/madlad400-3b-mt
- Plataforma multilingue de Rafiki AI: https://rafikiai.io/platform/multilingual.html
- Studio de Rafiki AI: https://studio.rafikiai.io
- Indice de modelos abiertos para lenguas africanas: https://huggingface.co/datasets/rafiki-ai-paneotech/african-language-open-models

Nota: los resultados de busqueda web devueltos corresponden a la serie musical "Maajabu Rafiki", a la pelicula "Rafiki" de 2018 y a la pagina de Wikipedia sobre el personaje de Disney Rafiki, y no guardan relacion con este modelo, por lo que se descartan.
