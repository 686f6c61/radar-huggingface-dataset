# ottomate/byt5-p2g-multilingual-tiny

## Resumen

Floravox ByT5 multilingual P2G (tiny, v8) es un modelo de conversion de fonemas a grafemas (phoneme-to-grapheme, P2G) desarrollado por ottomate a partir de la arquitectura ByT5 de Google. Su tarea consiste en recibir una transcripcion fonetica en IPA precedida de una etiqueta de idioma y devolver la palabra escrita correspondiente, un componente clave en sintetizadores de voz (TTS) y herramientas de accesibilidad.

El modelo se entrena desde cero sobre la forma tiny de ByT5 (256 dimensiones, 12 capas de encoder y 4 de decoder) con 17,9 millones de parametros y soporte para 264 etiquetas de idioma y variedad. Se construye sobre 5,44 millones de filas procedentes de Wiktionary, gruut y otros lexicones abiertos del proyecto floravox-lexicons, e incluye exportaciones ONNX en fp32 e int8 pensadas para ejecucion en CPU y dispositivos moviles.

Su relevancia actual radica en que ofrece una alternativa muy ligera (19 MB en int8) para tareas de P2G multilingue alli donde los modelos de mayor tamano no caben, con un 71,8 % de coincidencia exacta en el conjunto de test retenido de 127.392 palabras y 264 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder transformer byte-level, shape tiny: 256 de anchura, 12 capas de encoder y 4 de decoder) |
| Parametros totales | 17.934.080 (17,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de fonemas por palabra; sin ventana documentada) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX) e int8 dinamico (ONNX) |
| Idiomas soportados | Multilingue: 264 etiquetas de idioma y variedad (p. ej. eng-UK, eng-US, spa, deu, fra, hin, rus, swa) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (72 MB), ONNX fp32 (73 MB) y ONNX int8 (19 MB) |
| Modelo base | google/byt5-small (inicializacion desde la forma tiny de ByT5, entrenamiento desde cero) |
| Libreria | transformers (compatible con versiones 4.51 a 4.57 y 5.23) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ByT5, un transformer encoder-decoder que opera directamente sobre bytes en lugar de tokens subword. La configuracion tiny mantiene 256 dimensiones de modelo con 12 capas de encoder y 4 de decoder. La entrada sigue la convencion de bytes de ByT5 (id de token = byte + 3) con EOS anadido al encoder, y el decoder requiere una mascara causal explicita y un bootstrap de longitud 2. La entrada se formatea como `<lang>: IPA tokens` y la salida es la palabra escrita.

El entrenamiento parte de una inicializacion aleatoria en la forma tiny de ByT5 y se realiza sobre el corpus de floravox-lexicons: 5,44 millones de filas (semilla 7) procedentes de Wiktionary, gruut y otros lexicones abiertos, con familias de palabras retenidas fuera del entrenamiento. Se completan tres epocas (254.823 pasos con batch 64), conservando el checkpoint del paso 235.000 seleccionado por coincidencia exacta en una muestra de validacion equilibrada por idioma. El coste total fue de 7,3 horas en una unica RTX 3090.

## Capacidades

- Conversion de fonemas IPA a grafemas para 264 etiquetas de idioma y variedad, con particion por acento en ingles (eng-UK, eng-US).
- Generacion de texto condicionada a etiqueta de idioma y transcripcion fonetica.
- Soporte multilingue amplio, con mejor rendimiento en idiomas de ortografia transparente (ruso, swahili, espanol, hindi).
- Ejecucion en CPU mediante ONNX int8 (19 MB) y ONNX fp32 (73 MB), sin necesidad de GPU.
- Integracion con la libreria transformers y con text-generation-inference / endpoints compatible.
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio; su unica funcion es la transcripcion inversa de fonemas a texto.

## Casos de uso

- Sintesis de voz (TTS) en dispositivos moviles: el modelo convierte la salida fonetica de un sistema TTS en la grafia de la palabra para mostrarla en pantalla o para verificacion, con un peso de 19 MB en int8 que cabe en cualquier telefono.
- Accesibilidad para personas con discapacidad auditiva: transcripcion de la representacion fonetica de una locucion a texto escrito legible en tiempo real.
- Correccion y normalizacion de lexicones: generacion de grafias candidatas a partir de transcripciones IPA para validar o completar entradas de diccionarios foneticos.
- Aprendizaje de idiomas: sistemas que muestran la ortografia de una palabra a partir de su pronunciacion, utiles en aplicaciones de practica de pronunciacion.
- Generacion de datasets sinteticos de pares fonema-grafema para entrenar otros modelos de P2G de mayor tamano o para aumentar cobertura en idiomas con pocos datos.
- Integracion en pipelines de transcripcion fonetica en produccion: dado un flujo que produce IPA, el modelo reconstruye la palabra original para indexacion, busqueda o alineacion de subtitulos.
- Investigacion en ortografias de bajo recurso: el soporte de 264 etiquetas permite explorar la regularidad ortografica de idiomas con pocos recursos desde un unico modelo ligero.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (127.392 palabras nunca vistas, familias de palabras excluidas del entrenamiento, 264 idiomas): **71,8 % de coincidencia exacta**; media por idioma 71,9 %. El modelo small v8 obtiene 75,9 % en las mismas filas.

| Idioma | Exacto |
|---|---|
| Swahili | 98,3 % |
| Ruso | 96,7 % |
| Espanol | 81,9 % |
| Hindi | 80,3 % |
| Aleman | 79,4 % |
| Portugues | 72,6 % |
| Ingles (UK) | 44,3 % |
| Ingles (US) | 42,3 % |

Comparativa con el modelo tiny anterior sobre las 46.763 palabras de test compartidas con la misma pronunciacion:

| Metrica | Anterior | v8 |
|---|---|---|
| Exacto | 61,7 % | 74,9 % |
| 27 idiomas con 200-1.000 palabras | 53,2 % | 70,2 % |
| 9 idiomas mayores | 61,2 % | 69,5 % |
| 119 idiomas con menos de 200 palabras | 73,1 % | 70,5 % |
| Ingles americano (3.027 palabras) | 44,4 % | 39,1 % |
| Ingles britanico (772 palabras) | 34,3 % | 38,9 % |

Verificacion de exportaciones ONNX sobre mil filas de test: ONNX fp32 obtiene 70,6 % de coincidencia exacta (frente al 71,8 % del modelo completo) y ONNX int8 obtiene 70,4 % (0,2 puntos por debajo del fp32).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (72 MB de pesos) y en torno a 100-200 MB en int8 (19 MB de pesos), incluyendo buffers de inferencia.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta consumer es suficiente (RTX 3090 fue la usada en entrenamiento, pero la inferencia cabe en GPUs de gama baja).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: transformers (con tokenizer compatible en versiones 4.51-4.57 y 5.23), ONNX Runtime (fp32 e int8, recomendado para CPU), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponible. El entrenamiento completo (254.823 pasos) se ejecuto en 7,3 horas en una RTX 3090, pero no se publican metricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento P2G | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Floravox ByT5 P2G tiny v8 (este) | 17,9 M | no disponible | 71,8 % exacto (264 idiomas) | CC BY-SA 4.0 | Hugging Face, ONNX fp32/int8 |
| Floravox ByT5 P2G small v8 | no disponible | no disponible | 75,9 % exacto | CC BY-SA 4.0 | Hugging Face |
| Floravox ByT5 P2G tiny anterior (v3) | no disponible | no disponible | 61,7 % exacto en palabras compartidas | CC BY-SA 4.0 | tag v3-published del mismo repositorio |
| google/byt5-small (base) | no disponible | no disponible | no disponible (no es P2G) | Apache-2.0 | Hugging Face |

No se dispone de otros modelos P2G multilingues comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion de pronunciacion a grafia es ambigua por naturaleza: la coincidencia exacta solo cuenta la eleccion del lexicones entre grafias validas, por lo que el rendimiento real en ortografias alternativas puede ser mayor que la metrica reportada.
- El modelo adivina mas de lo que lee: nombres inventados y palabras raras producen resultados aproximados (por ejemplo, `floravox` se reconstruye como `florovox`).
- Rendimiento bajo en ingles (44,3 % UK y 42,3 % US), por debajo del modelo tiny anterior en ingles americano (39,1 % frente a 44,4 % en palabras compartidas).
- Idiomas con dos sistemas de escritura bajo una misma etiqueta (como serbocroata) solo pueden aproximarse.
- La notacion fonetica de entrada debe seguir la convencion de los lexicones v8 (en ingles la marca de acento es un token propio antes de la vocal acentuada, solo acento primario, diptongos en dos tokens; en mandarin los tonos son digitos). Con la notacion antigua de ingles, el modelo cae al 36,1 % en el test americano.
- Licencia CC BY-SA 4.0 con share-alike heredado de Wiktionary y WikiPron: el uso comercial esta permitido, pero las obras derivadas deben distribuirse bajo la misma licencia y con atribucion a Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy; filas de ingles US de CMUdict) y Google byt5-small (Apache-2.0).
- El modelo no genera texto libre ni razona: su unica salida valida es la palabra escrita correspondiente a la entrada fonetica; usarlo fuera de ese dominio producira resultados sin sentido.
- La primera subida de v8 no cargaba en transformers 4; el tag `v8` apunta al commit reparado el 2026-12-02.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ottomate/byt5-p2g-multilingual-tiny
- Lexicones floravox: https://github.com/AACTools/voicegarden-lexicons
- Codigo de entrenamiento ByT5: https://github.com/AACTools/voicegarden-lexicons/tree/main/scripts/train_byt5
- Referencia de consumo ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Repositorio de entrenamiento y comparativas: https://github.com/AACTools/floravox-training
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset WikiPron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset floravox-lexicons: https://huggingface.co/datasets/willwade/floravox-lexicons
