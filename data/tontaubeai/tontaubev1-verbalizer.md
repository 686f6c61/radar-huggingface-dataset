# TontaubeAI/TontaubeV1-Verbalizer

## Resumen

TontaubeV1-Verbalizer es un modelo de normalización de texto para síntesis de voz (text-to-speech), desarrollado por TontaubeAI. Se trata de un ajuste fino supervisado de Qwen3-1.7B cuyo único cometido es reescribir texto escrito en inglés a la forma en que un narrador lo pronunciaría: expande cifras, fechas, importes monetarios, unidades, abreviaturas, direcciones web, identificadores de código, tablas y restos de Markdown a palabras llanas, y deja intacto el resto del texto.

El modelo resuelve un problema clásico en pipelines de TTS: los motores de síntesis no saben leer dígitos, símbolos ni marcado. En lugar de acumular reglas heurísticas frágiles, el verbalizador resuelve la normalización de forma contextual, de modo que la misma cadena puede leerse de forma distinta según la frase ("Dr." como Doctor o Drive, "IV" como intravenosa o como capítulo cuatro). Con 1.720.574.976 parámetros y licencia Apache 2.0, es un componente pequeño y desplegable en una sola GPU de consumo.

Es relevante ahora porque forma parte del sistema Tontaube de TTS y se distribuye como pieza independiente: puede ejecutarse aislado mediante una API HTTP o integrarse en el servidor de síntesis. Su coste de inferencia es muy bajo (milisegundos por frase en una RTX 3090) y su consumo de memoria ronda los 2,5 GiB, lo que lo hace viable como paso de preprocesado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino del modelo base Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el runtime trocea la entrada en fragmentos de unos 800 caracteres) |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors; el runtime usa el snapshot fijado) |
| Idiomas soportados | ingles (el texto en otros idiomas se copia sin modificar, digitos incluidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La model card no detalla la composicion del dataset de ajuste ni el numero de tokens empleados, y tampoco especifica si hubo etapas de RLHF o DPO; el autor lo describe como un fine-tune del modelo base y no publica esos datos en la informacion disponible.

La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de inferencia, que impone tres condiciones: un system prompt fijo, la tokenizacion de cada digito de la entrada como un token independiente y la generacion de la salida entre etiquetas delimitadoras. Los numeros largos (seis o mas digitos) y los numerales romanos no se escriben como palabras por el modelo: este copia los caracteres entre tokens marcadores (los tokens de tipo fim) y el runtime se encarga de convertirlos en palabras y de verificar que los caracteres copiados existen realmente en la entrada. Este diseno traslada la parte aritmetica y de conversion numerica al codigo determinista, lo que reduce el riesgo de errores en cifras largas.

## Capacidades

- Normalizacion de texto escrito a texto hablado en ingles: expansion de cifras, fechas, horas, importes, porcentajes, unidades, simbolos, abreviaturas, numerales romanos, direcciones web, nombres de fichero e identificadores de codigo.
- Eliminacion de elementos que un narrador omitiria: marcadores de cita, marcas de enfasis, simbolos decorativos y destinos de enlaces.
- Desambiguacion contextual: la misma cadena se resuelve de forma distinta segun la frase ("Dr." como Doctor o Drive; "IV" como intravenosa o como ordinal de capitulo).
- Tratamiento de restos de Markdown y HTML presentes en el texto de entrada.
- Senal de pronunciacion limitada al uso de mayusculas; no genera fonemas, marcas de acento ni SSML.
- No traduce, no resume, no responde a instrucciones contenidas en el texto y no reformula: conserva redaccion, ortografia, puntuacion y contracciones.
- No expande siglas: "FBI" permanece "FBI".
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Preprocesado en pipelines de TTS: el modelo se inserta antes del sintetizador para convertir informes, articulos o mensajes en texto pronunciable, evitando que el motor de voz tenga que interpretar digitos y simbolos. Su latencia de milisegundos por frase permite procesar flujos en tiempo real.
- Lectura de documentos financieros: estados de resultados, informes trimestrales y tablas con importes y porcentajes se verbalizan correctamente ("$2.5M" pasa a "two point five million dollars"), lo que resulta adecuado para audiolibros corporativos o resumenes hablados.
- Accesibilidad y lectores de pantalla: integrado en herramientas de lectura asistida, normaliza el texto de paginas web y documentos antes de enviarlo al sintetizador, incluyendo la omision de destinos de enlaces y marcas de enfasis.
- Narracion de documentacion tecnica: el modelo resuelve unidades, temperaturas, frecuencias y especificaciones ("16 kHz", "88 °C") a palabras, lo que sirve para generar versiones en audio de manuales y guias.
- Asistentes conversacionales por voz: como etapa previa al TTS, garantiza que las respuestas generadas por un LLM con cifras, horas y abreviaturas se pronuncien de forma natural, sin requerir reglas ad hoc por dominio.
- Procesado por lotes de grandes volumenes de texto: con un rendimiento de unos 2 segundos por informe de 20.000 caracteres en una RTX 3090, es viable verbalizar corpus completos de forma offline para generar audiotecas.
- Integracion como servicio HTTP: el comando de servicio expone un endpoint `/v1/verbalize` en el puerto 8081, lo que facilita su uso como microservicio independiente en arquitecturas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta tiempos de inferencia medidos en una RTX 3090 para ejemplos concretos:

| Entrada (escrita) | Salida (hablada) | Tiempo (RTX 3090) |
|---|---|---|
| It costs $5. | It costs five dollars. | 4 ms |
| Dr. Lee paid $5 for the ticket and left before the second act. | Doctor Lee paid five dollars for the ticket and left before the second act. | 10 ms |
| Revenue rose 14% to $2.5M in Q3, i.e. above plan. | Revenue rose fourteen percent to two point five million dollars in Q three, that is above plan. | 19 ms |
| Bookings were $27,040,500 in 2025, see Chapter XII. | Bookings were twenty-seven million forty thousand five hundred dollars in twenty twenty-five, see Chapter Twelve. | 22 ms |
| The committee met at 9:05 a.m. and agreed to postpone the vote until spring. | The committee met at nine oh five AM and agreed to postpone the vote until spring. | 27 ms |
| The RTX 5090 rendered 5090 frames in 2:07:19 at 16 kHz and 88°C. | The RTX fifty ninety rendered five thousand ninety frames in two hours, seven minutes and nineteen seconds at sixteen kilohertz and eighty-eight degrees Celsius. | 84 ms |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GiB de memoria de GPU segun la model card.
- GPU requerida: NVIDIA. El autor indica explicitamente que el verbalizador necesita una GPU NVIDIA.
- GPU de referencia: RTX 3090, con latencias de 4 a 84 ms por frase segun la cantidad de texto a reescribir y unos 2 segundos para un informe de 20.000 caracteres.
- GPU de consumo: cabe holgadamente en tarjetas consumer con 8 GiB o mas de VRAM, dado el consumo de 2,5 GiB.
- Opciones de despliegue: servidor Tontaube con `ENABLE_VERBALIZATION=1`; CLI `tontaube verbalize`; API propia con `tontaube verbalize --serve` en 127.0.0.1:8081; instalacion via `pip install tontaube` o ejecucion con `uv run` desde el repositorio de inferencia.
- Throughput: no disponible como cifra agregada; los tiempos por frase y por informe de 20.000 caracteres son los unicos datos publicados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros verbalizadores en la informacion proporcionada. La comparativa se limita a los datos estructurales conocidos del modelo base y del propio modelo:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TontaubeV1-Verbalizer | 1.720.574.976 | no disponible | Normalizacion de texto para TTS (ingles) | Apache 2.0 | Hugging Face, 466 descargas |
| Qwen/Qwen3-1.7B (base) | 1.700 millones aprox. | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| TontaubeAI/TontaubeV1.1 | no disponible | no disponible | Sistema TTS Tontaube | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo procesa ingles: el texto en otros idiomas se copia sin modificar, incluidos los digitos, por lo que no sirve como normalizador multilingue.
- No sigue instrucciones contenidas en el texto de entrada: cualquier orden embebida se lee como una frase mas, lo que evita secuestros de prompt pero impide usarlo como asistente.
- No reformula ni corrige: conserva errores ortograficos, puntuacion y contracciones del original.
- No expande siglas ni genera fonemas, marcas de acento o SSML; la unica senal de pronunciacion es el uso de mayusculas, una convencion propia de Tontaube que otros sistemas de voz podrian querer revertir.
- Los numeros de seis o mas digitos y los numerales romanos dependen del runtime para su conversion a palabras; ejecutar el modelo sin el codigo de inferencia produce marcadores en lugar de texto hablado.
- La revision `v1.1.0` requiere el codigo actual del repositorio de inferencia; versiones antiguas del codigo no convierten los marcadores en palabras. Las versiones antiguas de Tontaube fijan la revision `v1.0.0`.
- Riesgo de alucinacion: no se documenta en la model card; al ser una tarea de reescritura acotada, el riesgo principal es una lectura contextual incorrecta de abreviaturas ambiguas, no la invencion de contenido.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-1.7B.
- Requiere GPU NVIDIA; no se documenta soporte para CPU ni para aceleradores de otros fabricantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1-Verbalizer
- Informe tecnico: https://tontaube.ai/papers/tontaube-v1-technical-report.pdf
- Playground de Tontaube: https://tontaube.ai/playground
- Modelo TontaubeV1.1: https://huggingface.co/TontaubeAI/TontaubeV1.1
- Repositorio de inferencia: https://github.com/craitech/tontaube
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
