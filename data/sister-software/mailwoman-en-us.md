# sister-software/mailwoman-en-us

## Resumen

Mailwoman es un analizador neuronal de direcciones postales desarrollado por sister-software, distribuido como modelo ONNX para token-classification con pipeline de NER sobre direcciones. La version publicada en este repositorio (`mailwoman-en-us`, release 12.2.0) corresponde a los pesos base globales del sistema Mailwoman, que se combinan con superposiciones locales (overlays) por pais; en este caso, el paquete esta orientado al mercado estadounidense y se publica en npm como `@mailwoman/neural-weights-en-us@12.2.0`.

El modelo resuelve un problema muy concreto: descomponer una cadena de texto libre que contiene una direccion postal en sus componentes estructurados (numero de via, tipo de via, localidad, region, codigo postal, pais, etc.) y asignar etiquetas BIO a cada fragmento. A diferencia de los enfoques basados en tokenizadores subword, emplea un stem de byte-CNN multiescala que opera directamente sobre ventanas de unidades de codigo UTF-8, lo que le permite cubrir alfabetos latino, cirilico, arabe, indico y CJK sin tokenizador externo.

La relevancia actual del modelo reside en su despliegue ligero: el grafo ONNX cuantizado en int8 ocupa 21,9 MiB y funciona tanto en Node.js como en navegador mediante ONNX Runtime Web, lo que habilita geocodificacion y parsing de direcciones en el cliente sin backend. La arquitectura combina un encoder de 8 capas con RoPE/RelPos, condicionamiento LoRA+FiLM por familia de idioma, una cabeza CRF lineal conjunta y una cabeza semi-Markov opcional, ademas de cabezas auxiliares para sistema de direccionamiento y clasificacion de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-CNN stem multiescala (ventana 32, longitud maxima 128) + encoder de 8 capas RoPE/RelPos (h=512, 8 cabezas, FFN=1536) + condicionamiento LoRA+FiLM SMEAR de 10 familias en capa 2 + canal route-designator de 2 dimensiones (`route.rca1`) |
| Parametros totales | no disponible (el tamano del grafo se indica en bytes, no en numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 128 unidades de codigo UTF-8 (longitud maxima de entrada) |
| Tipos de cuantizacion | ONNX int8 dinamico (opset 17); pesos FP32 disponibles |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, ru, ar, hi, ja, ko, zh |
| Licencia | AGPL-3.0-only OR LicenseRef-Commercial |
| Formato de pesos | ONNX (`model.onnx`), con ficheros auxiliares JSON y binarios (transiciones CRF, lexicos, anclas de codigo postal, indices de pares) |

## Arquitectura y entrenamiento

El modelo se estructura en tres bloques principales. En primer lugar, un stem de byte-CNN multiescala que procesa ventanas de hasta 128 unidades de codigo UTF-8 con un tamano de ventana de 32; este diseno elimina la necesidad de tokenizador y permite manejar alfabetos heterogeneos de forma uniforme. Sobre esa representacion opera un encoder de 8 capas con atencion RoPE/RelPos, dimension oculta 512, 8 cabezas y FFN de 1536. La capa 2 incorpora condicionamiento LoRA+FiLM sobre 10 familias SMEAR (una por agrupacion de sistemas de escritura/idioma), lo que permite que un unico grafo base se adapte a distintos idiomas. Ademas se anade un canal de 2 dimensiones para el designador de ruta (`route.rca1`).

Las cabezas de salida son cuatro: una cabeza BIO unificada de 49 etiquetas con CRF lineal conjunto (decodificador Viterbi por defecto, transiciones en `crf-transitions.json`), una cabeza semi-Markov de spans opcional (transiciones en `semi-crf-transitions.json`), una cabeza de sistema de direccionamiento de 58 clases y una cabeza de resultado de 6 clases supervisada con objetivos suaves CC0 QRank. El entrenamiento se realizo sobre el corpus `v0.9.3-compact` (66.525.522 filas procedentes de 201 fuentes), con el checkpoint `v9.3.0-bytestem-global-v093-s42` (semilla 42, paso 80.000). El release incorpora el lexico `street-type-lexicon-v4.json`, la reconstruccion del NAD estadounidense sin filas obsoletas de `street_prefix` y binarios de anclaje de codigo postal para de-de, es-es e it-it.

## Capacidades

- Parsing y etiquetado de direcciones postales (NER / token-classification) en 14 idiomas, incluyendo alfabetos latino, cirilico, arabe, indico y CJK.
- Segmentacion en componentes estructurales de direccion: numero de portal, tipo de via, nombre de via, localidad, region, codigo postal y pais.
- Clasificacion del sistema de direccionamiento entre 58 clases distintas.
- Clasificacion de resultado en 6 clases (supervision QRank) para calibrar la calidad del parseo.
- Decodificacion CRF lineal (Viterbi) por defecto y decodificacion semi-Markov opcional para spans.
- Ejecucion en navegador mediante ONNX Runtime Web, sin backend.
- Ejecucion en Node.js mediante el paquete npm `mailwoman`.
- Carga de lexicos y anclas auxiliares (codigos postales, tipos de via, superficies de localidad) junto al grafo principal.
- Capacidad de geocodificacion a traves del sistema completo Mailwoman (el modelo base realiza el parseo; el geocoder se sirve aparte).

## Casos de uso

- Normalizacion de direcciones en formularios web: el modelo puede ejecutarse en el navegador con ONNX Runtime Web (21,9 MiB en int8) para validar y estructurar direcciones mientras el usuario escribe, sin enviar datos a un servidor.
- Enriquecimiento de bases de datos de clientes: procesar en lote direcciones en texto libre procedentes de CRM o pedidos y separar numero, via, localidad y codigo postal para su deduplicacion y geocodificacion posterior.
- Logistica y ultima milla: parsear direcciones de envio en multiples idiomas (incluido arabe, japones o coreano) para asignar rutas y validar que los componentes obligatorios estan presentes antes de la entrega.
- Geocodificacion previa a mapas: combinar el parseo con los binarios de anclaje de codigo postal (`postcode-us.bin`, `postcode-prefix-us.bin`) para resolver la localidad y alimentar el geocoder de earth.mailwoman.post.
- Atencion al cliente: detectar y estructurar direcciones mencionadas en conversaciones o correos para abrir incidencias de envio o actualizar datos de contacto automaticamente.
- Verificacion de calidad de datos en pipelines ETL: usar la cabeza de resultado de 6 clases para marcar direcciones con parseo dudoso y derivarlas a revision manual.
- Aplicaciones offline o edge: desplegar el modelo en dispositivos con recursos limitados (Node.js o navegador) gracias a su tamano reducido y a la ausencia de tokenizador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card declara las metricas `accuracy` y `f1` como metricas de evaluacion, pero no incluye valores concretos ni comparaciones con otros modelos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el grafo int8 ocupa 21,9 MiB y el FP32 86,4 MiB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier modelo consumer (GTX 1650 o superior) es sobrado.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales; tambien en navegador y en dispositivos edge.
- Opciones de despliegue: ONNX Runtime (Node.js), ONNX Runtime Web (navegador), paquete npm `mailwoman`, `@mailwoman/neural-weights-en-us`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de parsing de direcciones con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo es especifico de parsing de direcciones; no es un modelo generativo de proposito general y no debe usarse para otras tareas de NLP.
- La ventana de entrada esta limitada a 128 unidades de codigo UTF-8, lo que restringe la longitud de las direcciones procesables en una sola pasada.
- Aunque soporta 14 idiomas, la calidad puede variar entre sistemas de escritura; el paquete publicado es la variante `en-us` y los demas idiomas dependen de las superposiciones locales del sistema Mailwoman.
- La licencia es AGPL-3.0-only o comercial (LicenseRef-Commercial); el uso en productos propietarios o servicios en red requiere evaluar la licencia comercial.
- Riesgo de alucinacion o de asignacion incorrecta de etiquetas en direcciones ambiguas, incompletas o con formatos no vistos en el corpus de entrenamiento (66,5 millones de filas de 201 fuentes).
- El modelo base requiere cargar ficheros auxiliares (transiciones CRF, lexicos, binarios de codigo postal) junto al grafo `model.onnx`; un despliegue incompleto degrada el parseo.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible cuantificar su precision frente a alternativas.
- El modelo se publica con 0 descargas y 1 like en el momento de la consulta, lo que sugiere una adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sister-software/mailwoman-en-us
- Demo en navegador (Space): https://huggingface.co/spaces/sister-software/mailwoman
- Geocoder y mapa: https://earth.mailwoman.post
- Documentacion: https://mailwoman.post/docs
- Codigo fuente: https://github.com/sister-software/mailwoman
- Paquete npm principal: https://www.npmjs.com/package/mailwoman
- Paquete npm de pesos: https://www.npmjs.com/package/@mailwoman/neural-weights-en-us
- Dataset de entrenamiento: https://huggingface.co/datasets/sister-software/mailwoman-osm-training-extract
