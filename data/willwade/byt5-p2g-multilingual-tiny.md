# willwade/byt5-p2g-multilingual-tiny

## Resumen

Floravox ByT5 multilingual P2G (tiny, v8) es un modelo de conversion de fonemas a grafemas (phoneme-to-grapheme, P2G) desarrollado por willwade dentro del proyecto Floravox, orientado a sintesis de voz y accesibilidad. Recibe una etiqueta de idioma seguida de una secuencia de fonemas en IPA y devuelve la palabra escrita correspondiente. Cubre 264 etiquetas de idioma y variedad, lo que lo convierte en una pieza practica para sistemas TTS que necesitan reconstruir la grafia de una palabra a partir de su transcripcion fonetica.

Tecnicamente es un modelo encoder-decoder de la familia T5 (ByT5), derivado de google/byt5-small y reentrenado desde cero en la forma "tiny" (256 de anchura, 12 capas de encoder y 4 de decoder), con 17.934.080 parametros totales. Trabaja a nivel de byte, lo que le permite manejar alfabetos y sistemas de escritura muy diversos sin un vocabulario subword especifico. Su tamano reducido (72 MB en safetensors, 19 MB en ONNX int8) lo hace apto para ejecucion en CPU y dispositivos moviles.

La version v8, publicada el 2 de diciembre de 2026, alcanza un 71.8% de coincidencia exacta en un conjunto de test retenido de 127.392 palabras en 264 idiomas, frente al 75.9% del modelo small de la misma familia. Es relevante ahora porque ofrece una alternativa ligera y multilingue para la fase de grafemizacion en pipelines TTS, con exportaciones ONNX listas para produccion y una licencia share-alike compatible con su corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ByT5 (T5 a nivel de byte) |
| Parametros totales | 17.934.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX) e int8 dinamica (ONNX) |
| Idiomas soportados | 264 etiquetas de idioma y variedad (multilingue) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ByT5: un transformer encoder-decoder que opera directamente sobre bytes en lugar de tokens subword, con una anchura de 256, 12 capas en el encoder y 4 en el decoder. La convencion de consumo es token id = byte + 3, se anade EOS a la entrada del encoder y el decoder requiere una mascara causal explicita y un arranque de longitud 2. La entrada tiene el formato `<lang>: IPA tokens`, con la etiqueta de idioma o variedad entre angulos.

Se entrena desde una inicializacion aleatoria en la forma tiny, sobre el corpus de floravox-lexicons (5.44M filas, semilla 7), compuesto por datos de Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy, con filas de ingles estadounidense procedentes de CMUdict) y otros lexicos abiertos. El entrenamiento completo consta de tres epocas (254.823 pasos con batch 64), conservando el checkpoint del paso 235.000 seleccionado por coincidencia exacta en una muestra de validacion con representacion de todos los idiomas; duro 7,3 horas en una RTX 3090. Las familias de palabras se mantienen fuera del entrenamiento para evitar fugas entre train y test.

## Capacidades

- Conversion de fonemas IPA a grafia para 264 etiquetas de idioma y variedad, con etiquetas como `<eng-UK>`, `<spa>`, `<deu>`, `<fra>` o `<hin>`.
- Manejo de multiples sistemas de escritura gracias a la tokenizacion a nivel de byte (por ejemplo, salida en devanagari para hindi).
- Notacion fonetica adaptada a los lexicos actuales: en ingles la marca de acento es un token propio antes de la vocal acentuada, solo acento primario y diptongos en dos tokens; en mandarin los tonos son digitos.
- Ejecucion en CPU mediante ONNX Runtime, con variantes fp32 e int8.
- Integracion con transformers 4 y 5 a traves de AutoTokenizer, con identificadores consistentes con la convencion de bytes.
- No dispone de tool calling, capacidades de agente, vision ni audio; es un modelo especializado de transformacion texto a texto.

## Casos de uso

- Grafemizacion en pipelines TTS: dado el resultado fonetizado por un front-end, el modelo reconstruye la palabra escrita para mostrarla en subtitulos, interfaces o registros de sintesis, con una latencia muy baja al ser un modelo de 17M parametros.
- Correccion y enriquecimiento de lexicos: a partir de entradas IPA de un diccionario de pronunciacion, se genera la forma escrita candidata y se compara con la existente para detectar errores o variantes ortograficas.
- Accesibilidad en dispositivos moviles: la exportacion ONNX int8 (19 MB) permite ejecutar la grafemizacion en el propio telefono sin conexion, util en aplicaciones de lectura y comunicacion aumentativa.
- Normalizacion de pronunciaciones en sistemas de aprendizaje de idiomas: el modelo convierte transcripciones IPA en palabras para ejercicios de lectura y dictado en multiples idiomas.
- Procesamiento por lotes en servidor: con ONNX Runtime en CPU se pueden grafemizar grandes volumenes de entradas lexicas sin GPU, adecuado para tareas de curaduria de datos.
- Investigacion en fonologia computacional: sirve como linea base ligera y multilingue para estudiar la ambiguedad inherente de la conversion fonema-grafema por idioma, con resultados desglosados en `eval/`.
- Generacion de variantes ortograficas para busqueda: a partir de una pronunciacion se obtienen grafias candidatas que pueden alimentar indices de busqueda tolerantes a errores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (127.392 palabras, 264 idiomas, familias de palabras excluidas del entrenamiento): 71.8% de coincidencia exacta global y 71.9% de media por idioma. El modelo small de la misma familia obtiene 75.9% en las mismas filas.

| Idioma | Exact match |
|---|---|
| Ruso | 96.7% |
| Suajili | 98.3% |
| Espanol | 81.9% |
| Hindi | 80.3% |
| Aleman | 79.4% |
| Portugues | 72.6% |
| Ingles (UK) | 44.3% |
| Ingles (US) | 42.3% |

Comparacion con el tiny anterior sobre las 46.763 palabras de test compartidas con la misma pronunciacion:

| Metrica | Anterior | v8 |
|---|---|---|
| Exact match global | 61.7% | 74.9% |
| Idiomas con 200-1.000 palabras (27) | 53.2% | 70.2% |
| Idiomas mas grandes (9) | 61.2% | 69.5% |
| Idiomas con menos de 200 palabras (119) | 73.1% | 70.5% |
| Ingles americano (3.027 palabras) | 44.4% | 39.1% |
| Ingles britanico (772 palabras) | 34.3% | 38.9% |

Verificacion de las exportaciones ONNX sobre mil filas de test: fp32 obtiene 70.6% y int8 dinamica 70.4%, frente al 71.8% del modelo original en el conjunto completo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo pesa 72 MB en safetensors y 73 MB en ONNX fp32.
- La variante ONNX int8 ocupa 19 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; para lotes grandes se puede usar cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) sin limitaciones de memoria.
- Cabe en GPU consumer de gama baja y en dispositivos moviles mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), transformers con AutoTokenizer, text-generation-inference (segun los tags del repositorio), y exportaciones ONNX listas para usar.
- Latencia y throughput: no disponible de forma explicita; el entrenamiento completo de tres epocas en una RTX 3090 tardo 7,3 horas, lo que da una idea del coste reducido del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (test retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willwade/byt5-p2g-multilingual-tiny (v8) | 17,9M | no disponible | 71.8% | CC BY-SA 4.0 | Hugging Face, ONNX fp32/int8 |
| Modelo small de la misma familia Floravox v8 | no disponible | no disponible | 75.9% | CC BY-SA 4.0 | Hugging Face |
| Tiny anterior de la misma familia (tag v3-published) | no disponible | no disponible | 61.7% en palabras compartidas | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de otros modelos P2G comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion fonema-grafema es ambigua por naturaleza; la metrica de coincidencia exacta solo cuenta la eleccion del lexico entre grafias validas, por lo que infravalora aciertos ortograficos alternativos.
- El modelo adivina mas de lo que lee en palabras raras o inventadas: la propia palabra `floravox` se reconstruye como `florovox`.
- Idiomas con dos sistemas de escritura bajo una misma etiqueta (por ejemplo, serbocroata) solo pueden aproximarse.
- El ingles americano queda por debajo del tiny anterior en las palabras compartidas (39.1% frente a 44.4%).
- El rendimiento en ingles es bajo en terminos absolutos (44.3% en UK y 42.3% en US), por lo que no es adecuado como unico mecanismo de grafemizacion en ese idioma.
- La notacion fonetica de entrada debe seguir la convencion de los lexicos actuales; con la notacion antigua del ingles, el modelo cae al 36.1% en las palabras de test americanas.
- Licencia CC BY-SA 4.0 con share-alike heredado de Wiktionary y WikiPron: el uso comercial exige cumplir las obligaciones de atribucion y compartir bajo la misma licencia las obras derivadas.
- La primera subida de v8 no cargaba en transformers 4; el tag `v8` apunta al commit reparado, por lo que conviene fijar ese tag.
- No dispone de capacidades de razonamiento general, codigo, matematicas ni tool calling; su uso fuera de la grafemizacion no esta respaldado por la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willwade/byt5-p2g-multilingual-tiny
- Repositorio de lexicos voicegarden-lexicons: https://github.com/AACTools/voicegarden-lexicons
- Codigo de entrenamiento ByT5: https://github.com/AACTools/voicegarden-lexicons/tree/main/scripts/train_byt5
- Referencia de consumo ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Repositorio floravox-training: https://github.com/AACTools/floravox-training
- Modelo base google/byt5-small: https://huggingface.co/google/byt5-small
- Dataset CUNY-CL/wikipron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset rhasspy/gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset willwade/floravox-lexicons: https://huggingface.co/datasets/willwade/floravox-lexicons
