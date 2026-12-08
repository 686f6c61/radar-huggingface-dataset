# scar-ai/vera-large-3o

## Resumen

vera-large-3o es un modelo multimodal de tipo any-to-any desarrollado por scar-ai (Reflex Labs), construido como un fine-tune de Qwen/Qwen3.8-27B. Su particularidad es que no genera texto: recibe texto, imagenes, video y audio, y devuelve respuestas tipadas (decisiones, valores verbatim, spans, cajas delimitadoras y marcas temporales) con una probabilidad calibrada en un unico forward pass. Se presenta como un "primitivo multimodal barato" para tareas de extraccion, grounding y decision dentro de pipelines.

El modelo pertenece a la familia vera y se distribuye con la libreria propia vera-s1, que expone una API de prediccion con tipos de respuesta declarativos (choice, number, text, date, spans, box, boxes, when, moments). Frente a modelos generativos, la ventaja es la calibracion y la ausencia de texto generado, lo que reduce coste y alucinacion en tareas acotadas como deteccion de PII, lectura de campos de documentos o localizacion de objetos.

Con 25.686.134.277 parametros reales en safetensors y un repositorio de 59,8 GB, es un modelo de gran tamano pensado para despliegue en servidor. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El modelo se publico el 3 de diciembre de 2026 y, en el momento de la consulta, acumula 58 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.8-27B), cabeceras de decision calibrada; no generativa |
| Parametros totales | 25.686.134.277 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Libreria | vera-s1 |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 59,8 GB |
| Modalidades de entrada | texto, imagenes (multiples), un video, un audio |
| Tipos de salida | choice, multiple, score, noul, number con rango, text, number, date, spans, box, boxes, when, moments |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 25,7 mil millones de parametros, y se fine-tunea para una tarea distinta a la generacion de texto: producir respuestas tipadas con probabilidad calibrada. Cada peticion codifica una vez cada medio (imagenes, video, audio) y comparte esa codificacion entre todas las preguntas de la peticion, lo que reduce el coste cuando se hacen varias consultas sobre el mismo contenido. El modelo no emite texto libre; devuelve estructuras como listas de spans con offsets de caracteres, cajas delimitadoras o intervalos temporales.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta un mecanismo de calibracion: las respuestas de tipo lectura, spans, cajas y temporales incluyen un campo `found` con probabilidad, y por debajo de 0,5 el modelo declara que el elemento solicitado no esta presente (por ejemplo, una lista vacia de spans cuando no hay datos personales). La innovacion principal es el formato de "una pasada, sin generacion de texto" con tipos de respuesta declarativos.

## Capacidades

- Decisiones: eleccion unica (`choice`), seleccion multiple (`choice` + `multiple`), puntuacion (`score`) y si/no (`noul`).
- Estimaciones: valores numericos con mediana e intervalo p10-p90 (por ejemplo, cuantos objetos hay o cuanto dura algo).
- Lectura verbatim: texto, numeros con unidad y fechas en ISO 8601, con deteccion de ausencia.
- Busqueda de spans: todos los pasajes que coinciden con una descripcion, con offsets exactos de puntos de codigo Unicode (fin excluido), aptos para enmascarar directamente.
- Deteccion de PII: identificacion de datos personales (nombres, IBAN, telefonos, correos) con probabilidad por span.
- Localizacion visual: cajas para un objeto descrito (`box`) o todas las coincidencias con recuento (`boxes`) en fotos, capturas y documentos.
- Grounding temporal: `when` para inicio y fin de un momento en video o audio, y `moments` para todos los pasajes que coinciden con duracion.
- Video: decisiones sobre eventos, orden y presencia; cajas en un segundo concreto.
- Audio: decisiones sobre llamadas, reuniones, habla y sonidos; intenciones de llamada; temas y sonidos presentes; numero de hablantes.
- Combinacion libre de medios: varias imagenes o un video, mas un audio, junto al texto, en la misma peticion.
- Interfaz compatible con `POST /v1/systemone` (formato de cable de Jev), con campos opcionales `images`, `video` y `audio`.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Deteccion y enmascarado de PII en textos: el modelo devuelve spans con offsets exactos y probabilidad, de modo que un pipeline puede sustituir nombres, IBAN y telefonos por marcadores antes de almacenar o enviar el texto a otro sistema.
- Extraccion de campos de documentos: lectura verbatim de totales, fechas de vencimiento y numeros de pedido en recibos y facturas, con salida tipada (`number`, `date`, `text`) y campo `found` para descartar campos ausentes.
- Clasificacion de intenciones en llamadas telefonicas: con audio de entrada, decide que pide el interlocutor y devuelve la intencion con probabilidad calibrada, util para enrutado en atencion al cliente.
- Analisis de reuniones: responde preguntas sobre lo tratado en una grabacion, detecta temas presentes mediante seleccion multiple y estima el numero de hablantes.
- Grounding visual en capturas de interfaz: localiza botones, campos o elementos descritos con `box` o `boxes`, adecuado para automatizacion de pruebas de UI y agentes que operan sobre pantalla.
- Anotacion de video: localiza cuando ocurre un evento (`when`) y devuelve cajas en un segundo concreto, util para etiquetado semiautomatico de datasets de video.
- Moderacion y extraccion de clausulas: busca en contratos todos los pasajes que coinciden con una obligacion descrita y devuelve sus spans para revision humana.
- Estimacion de recuentos: ante una imagen, devuelve un numero con intervalo p10-p90 (por ejemplo, cuantos objetos hay), lo que permite umbrales de confianza en lugar de una cifra unica.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin detalle de los conjuntos de evaluacion ni de la metodologia):

| Tarea | Metrica | Resultado |
|---|---|---|
| Campos de recibo | precision (receipt fields) | 94,8 |
| Deteccion de PII | F1 | 88,8 |
| SQuAD 2.0 | F1 | 90,6 |
| Cajas referidas (imagenes) | referring boxes | 92,1 |
| Recuentos (imagenes) | counts within one | 94,0 |
| Seleccion multiple (imagenes) | F1 | 95,6 |
| Perception Test | MC | 77,0 |
| Video | next action | 93,3 |
| Video | box at a second (synthetic) | 92,7 |
| Audio | phone-call intents | 98,1 |
| Audio | meeting questions | 85,1 |
| Audio | reading speech | 88,9 |

No se han publicado comparaciones directas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 25,7 mil millones de parametros, en FP16 se necesitarian del orden de 51 GB solo para pesos; en BF16 similar. En cuantizaciones de 8 bits o 4 bits el requisito baja proporcionalmente, pero no se documentan formatos cuantizados para este modelo.
- GPU recomendadas: para FP16, GPUs de 80 GB (A100, H100) o multiples GPUs con paralelismo de tensor. Para cuantizacion agresiva, posible en GPUs de 24 GB (RTX 4090) o 48 GB (A6000, L40S), aunque sin confirmacion oficial.
- Cabe en consumer GPU: previsiblemente solo con cuantizacion de 4 bits en GPUs de 24 GB o mas; no confirmado por el autor.
- Opciones de despliegue: la libreria oficial es vera-s1 (PyPI) con `vera.load(...)` y `predict(...)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estos motores no aplican directamente.
- Latencia y throughput: no disponibles. La codificacion de cada medio se comparte entre preguntas de la misma peticion, lo que reduce el coste en consultas multiples sobre el mismo contenido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Tipo de salida | Licencia |
|---|---|---|---|---|
| vera-large-3o | 25,7 B | no disponible | Respuestas tipadas calibradas, sin texto generado | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | Texto generativo | no disponible en esta ficha |
| Alternativas any-to-any generativas | no disponible | no disponible | Texto generativo multimodal | no disponible |

La comparativa con modelos de la misma categoria (extraccion y grounding con salida estructurada) no esta disponible en la informacion consultada.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No genera texto: no sirve para tareas de redaccion, resumen libre o conversacion abierta; su salida es estructurada y tipada.
- Alucinacion: aunque el modelo declara ausencia (`found` < 0,5), la calibracion no elimina errores; conviene validar los spans y cajas en produccion.
- Sesgos: no se documentan evaluaciones de sesgo ni de robustez; al heredar el base Qwen, puede arrastrar sesgos de sus datos de entrenamiento.
- Contexto: la longitud de contexto no esta publicada, lo que dificulta planificar documentos largos o videos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen y de la libreria vera-s1.
- Madurez: 58 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- Despliegue: depende de la libreria propietaria vera-s1 y del formato de cable `POST /v1/systemone`; la integracion con motores de inferencia estandar no esta documentada.
- Cuantizacion: no se publican pesos cuantizados, lo que complica el despliegue en hardware de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scar-ai/vera-large-3o
- Pagina del modelo: https://reflexlabs.dev/vera-large-3o
- Libreria vera-s1 en PyPI: https://pypi.org/project/vera-s1/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
