# south-estonian-nlp/south-estonian-langid-context

## Resumen

South Estonian language identification with context es un modelo de clasificacion de texto para identificacion de idioma a nivel de oracion, desarrollado por el usuario south-estonian-nlp (autor de la model card: Leo-Martin Pala). Su proposito es etiquetar las oraciones de un documento, aprovechando hasta 150 caracteres de contexto anterior y posterior a la oracion objetivo, lo que permite resolver casos ambiguos de oraciones cortas que podrian ser en estonio, voroo, seto o mulgi. El modelo completo ocupa 3,6 MB y se ejecuta en navegador sin dependencias.

El modelo cubre 24 etiquetas linguisticas, incluyendo variedades del estonio meridional (voroo, seto, mulgi, tartu, lutsi, leivu, kraasna y old_south_estonian) junto con estonio estandar, ingles, finlandes, aleman, ruso, arabe, chino, espanol, leton, lituano, noruego, frances, sueco, ucraniano, hungaro y una etiqueta `other`. Se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque la identificacion de variedades linguisticas minoritarias como el voroo o el seto es un problema practico para corpus, traduccion y digitalizacion de textos, y este modelo demuestra que un clasificador muy pequeno (3,6 MB) puede alcanzar un 91,7% de exactitud global y un 97,0% en el subconjunto estonio/voroo/seto/mulgi cuando se le proporciona contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto entrenado desde cero; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 150 caracteres antes y despues de la oracion objetivo |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato binario propietario `model.bin`, 3,6 MB) |
| Idiomas soportados | et, vro (voroo), seto, mulgi, tartu, lutsi, leivu, kraasna, old_south_estonian, en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu, other (y opcionalmente `mixed` y `non_linguistic` con `heads.json`) |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio (`model.bin`) mas `config.json` y, opcionalmente, `heads.json`; no es safetensors ni GGUF |
| Pipeline | text-classification |
| Tamano del modelo | 3,6 MB |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero, pero no especifica la arquitectura concreta (tipo de red, numero de capas, parametros, mecanismo de atencion). Se trata de un clasificador de secuencia que consume la oracion objetivo junto con una ventana de hasta 150 caracteres de contexto anterior y posterior, y produce una clasificacion por etiqueta con puntuaciones de confianza. El proceso de entrenamiento se realizo sobre periodicos, Wikipedia, folklore, textos dialectales y de diccionarios, el Estonian National Corpus y Tatoeba (CC BY 2.0 FR).

Las etiquetas base se asignaron con ayuda de un modelo de lenguaje que etiqueto los textos de estonio meridional. Las dos etiquetas adicionales (`mixed` y `non_linguistic`) se entrenaron despues en una segunda fase mediante el archivo opcional `heads.json`. Se excluyeron fuentes no comerciales, aunque muchos textos no tienen licencia declarada; ningun texto de entrenamiento se incluye en el repositorio.

## Capacidades

- Identificacion del idioma a nivel de oracion con contexto por defecto (150 caracteres antes y despues).
- Clasificacion de variedades del estonio meridional: voroo (`vro`), seto, mulgi, tartu, lutsi, leivu, kraasna y old_south_estonian.
- Clasificacion de estonio estandar (`et`) y de 14 idiomas adicionales (en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu) mas `other`.
- Salida ordenada por confianza (`ranked`) y spans sobre el texto de entrada.
- Dos etiquetas opcionales mediante `heads.json`: `mixed` (dos idiomas en una misma oracion) y `non_linguistic` (fechas, precios, enlaces, marcas de pagina).
- Ejecucion en navegador sin dependencias mediante `langid.js`.
- Uso recomendado en contexto de documento; para textos aislados sin contexto (por ejemplo entrada de un traductor) se remite al modelo `south-estonian-langid`.

## Casos de uso

- Etiquetado de corpus documentales: clasificar oracion a oracion documentos multilingues o con mezcla de estonio estandar y variedades meridionales; el uso de entorno de hasta 150 caracteres resuelve oraciones cortas ambiguas.
- Digitalizacion de prensa y folklore en estonio meridional: anotar publicaciones historicas o textos dialectales para construir corpus separados por variedad (voroo, seto, mulgi) antes de entrenar modelos especificos.
- Filtrado previo en pipelines de traduccion: identificar el idioma y la variedad de cada oracion de un documento para enrutar a traductores o modelos adecuados.
- Enriquecimiento de diccionarios y glosarios: clasificar entradas y ejemplos para separar variantes dialectales (tartu, lutsi, leivu, kraasna) en bases lexicograficas.
- Validacion de calidad de datos de entrenamiento: detectar oraciones que no estan en la lengua principal del documento, utiles para limpieza de datasets.
- Ejecucion en cliente (navegador): etiquetar textos en el navegador de un usuario sin servidor, gracias a los 3,6 MB y la ausencia de dependencias de `langid.js`.
- Deteccion de segmentos no linguisticos y mixtos mediante `heads.json`: marcar fechas, precios, enlaces y oraciones con dos idiomas como candidatos a revision manual en procesos de anonimizacion de publicaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 748 oraciones etiquetadas manualmente por humanos procedentes de 43 documentos:

| Metrica | Con contexto | Sin contexto |
|---|---:|---:|
| Exactitud, todos los idiomas | 91,7% | 76,7% |
| Exactitud en las 541 oraciones de estonio, voroo, seto o mulgi | 97,0% | 80,4% |

A un umbral de confianza del 80% o superior, el modelo con contexto responde por el 78% de las oraciones y el 98,6% de sus respuestas son correctas.

Con `heads.json` activado, sobre 805 oraciones etiquetadas manualmente (44 documentos), la exactitud global fue del 88,0% y del 89,0% en las 748 oraciones de un solo idioma.

| Etiqueta opcional | Aciertos cuando se predice | Recall |
|---|---:|---:|
| `mixed` | 8 de 28 | 8 de 18 |
| `non_linguistic` | 34 de 44 | 34 de 39 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; este es un modelo de clasificacion, no de generacion.

## Requisitos de hardware

- Inferencia en CPU: el modelo pesa 3,6 MB y se ejecuta sin GPU; tambien en navegador mediante `langid.js` y `fetch`.
- VRAM estimada: 0 MB en GPU; practicamente despreciable en memoria de sistema.
- GPU recomendadas: no aplica; cabe en cualquier dispositivo, incluidos moviles y navegadores.
- Opciones de despliegue: ejecucion en navegador (JavaScript con `langid.js`) o en servidor leyendo `model.bin` y `config.json`; no esta disponible en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de generacion de texto en formatos GGUF o safetensors.
- Latencia y throughput: no disponibles numericamente, aunque el tamano de 3,6 MB permite inferencia local en milisegundos.

## Comparativa con modelos similares

Alternativas mencionadas en la model card del propio autor:

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| south-estonian-langid-context | 3,6 MB | 150 caracteres antes y despues | Etiquetado de oraciones en documento | Apache-2.0 | Hugging Face |
| south-estonian-langid | no disponible | Sin contexto | Textos aislados sin entorno | no disponible | Hugging Face |
| south-estonian-langid-xlmr | 393 MB | no disponible | Alternativa de mayor tamano | No comercial | Hugging Face |

No se dispone de datos especificos de rendimiento de las alternativas en la informacion proporcionada para comparar exactitud. Tampoco se dispone de comparativas con modelos genericos de identificacion de idioma (como fastText o CLD) al haberse omitido en la busqueda web realizada.

## Limitaciones y advertencias

- Las oraciones que no estan en el idioma principal de su documento son mas dificiles: entre el 58% y el 72% de las 50 oraciones de prueba de ese tipo fueron correctas, segun la ejecucion de entrenamiento.
- Casi todas las oraciones de prueba en tartu proceden de un unico documento y aproximadamente la mitad fueron correctas.
- Lutsi, leivu y kraasna tienen poco texto de entrenamiento y se confunden a menudo con variedades vecinas.
- Old South Estonian se entreno solo con textos biblicos antiguos.
- La etiqueta `mixed` (`heads.json`) es poco fiable: la mayoria de oraciones etiquetadas asi estan en un solo idioma; debe tratarse como marca para revision manual.
- Activar `heads.json` reduce la exactitud global (88,0% frente a 91,7%), porque algunas oraciones reciben etiquetas adicionales por error.
- Muchos textos de entrenamiento no tienen licencia declarada, aunque el modelo se publica bajo Apache-2.0; debe revisarse el uso comercial en el contexto legal del proyecto.
- El modelo esta pensado para etiquetado de oraciones con contexto; usarlo con textos aislados sin entorno empeora la exactitud (76,7% frente a 91,7%).
- El formato de pesos es propietario (`model.bin`), por lo que no es directamente compatible con ecosistemas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-langid-context
- Alternativa sin contexto: https://huggingface.co/south-estonian-nlp/south-estonian-langid
- Alternativa XLM-R (393 MB, no comercial): https://huggingface.co/south-estonian-nlp/south-estonian-langid-xlmr
- Tatoeba: https://tatoeba.org
- Busqueda web: los resultados devueltos (Wikipedia, Reverso, WordReference, Cambridge Dictionary, Southwest Airlines) no son relevantes para el modelo y no se enlazan.
