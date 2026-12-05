# willwade/byt5-p2g-multilingual

## Resumen

Floravox ByT5 multilingual P2G (small, v8) es un modelo secuencia-a-secuencia de nivel de byte entrenado para la tarea inversa a la conversión grafema-fonema: dado un fonema o una secuencia de fonemas en IPA, devuelve la palabra escrita. Lo desarrolla Will Wade dentro del proyecto Floravox/voicegarden-lexicons, y se apoya en `google/byt5-small` como modelo base, con 299.637.760 parámetros y una ventana de contexto heredada de ByT5-small (no especificada en la información disponible).

El modelo cubre 264 etiquetas de idioma y variedad, con entrada en el formato `<lang>: IPA` y salida de la palabra ortográfica. Se entrenó sobre 5,44 millones de filas procedentes de Wiktionary, gruut y los lexicones abiertos de floravox-lexicons, con familias de palabras reservadas para test. Es relevante para pipelines de síntesis de voz y accesibilidad, donde hace falta reconstruir la grafía a partir de una pronunciación (por ejemplo, para subtitulado, diccionarios o corrección ortográfica asistida por voz).

La versión v8, publicada el 2 de diciembre de 2026, alcanza un 75,9 % de coincidencia exacta en el conjunto de test retenido (127.392 palabras, 264 idiomas) y un 78,6 % frente al modelo anterior sobre las 46.763 palabras compartidas. Incluye exportaciones ONNX en fp32 e int8 dinámico, lo que permite inferencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5/ByT5, seq2seq a nivel de byte) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de google/byt5-small) |
| Tipos de cuantización | fp32 (ONNX) e int8 dinámico (ONNX); safetensors en precisión original |
| Idiomas soportados | 264 etiquetas de idioma y variedad (multilingüe) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (raíz), ONNX fp32 (`onnx/`), ONNX int8 (`onnx-int8/`) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo ByT5, que opera directamente sobre bytes en lugar de sobre tokens subword. La convención de consumo es token id = byte + 3, con EOS añadido a la entrada del encoder; el decoder requiere una máscara causal explícita y un arranque de longitud 2. El modelo parte de `google/byt5-small` y se entrenó durante 185.000 pasos con batch de 64, conservando el checkpoint del paso 155.000 seleccionado por coincidencia exacta en una muestra de validación con cuota por idioma. El entrenamiento completo llevó 13,8 horas en una única RTX 3090.

El corpus son 5,44 millones de filas del proyecto floravox-lexicons (semilla 7), construido a partir de Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy, cuyas filas de inglés estadounidense provienen de CMUdict) y otros lexicones abiertos. Se reservaron familias de palabras completas fuera del entrenamiento para evitar fugas entre train y test. La entrada usa la notación fonética de los lexicones actuales: en inglés la marca de acento es un token propio antes de la vocal acentuada, solo acento primario y diptongos en dos tokens; en mandarín los tonos son dígitos. El inglés británico incluye marcas de acento en la entrada.

## Capacidades

- Conversión fonema-a-grafema (P2G): dada una secuencia IPA precedida de la etiqueta de idioma, devuelve la palabra escrita.
- Cobertura de 264 etiquetas de idioma y variedad, con el inglés separado por acento (`eng-US`, `eng-UK`).
- Manejo de notación IPA con acentos, diptongos y tonos (dígitos en mandarín).
- Funcionamiento a nivel de byte, lo que evita problemas de vocabulario con símbolos IPA poco frecuentes.
- Exportación ONNX fp32 e int8 para despliegue en CPU.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento; es un modelo especializado de traducción secuencia a secuencia.
- No soporta visión ni audio de forma nativa.

## Casos de uso

- Síntesis de voz (TTS) con lexicones personalizados: a partir de la pronunciación IPA generada por un G2P, el modelo reconstruye la grafía para alinear entradas de diccionario y validar pronunciaciones en pipelines de TTS.
- Diccionarios y lexicones multilingües: generar la forma escrita de una entrada a partir de su transcripción fonética para 264 variedades, útil en proyectos de documentación lingüística.
- Accesibilidad y lectores de pantalla: reconstruir palabras a partir de representaciones fonéticas en sistemas de corrección o sugerencia para usuarios con dificultades de escritura.
- Subtitulado y transcripción asistida: proponer grafías candidatas cuando el reconocimiento de voz entrega fonemas y se necesita texto escrito.
- Aprendizaje de idiomas: ejercicios de escritura a partir de la pronunciación, con corrección automática por idioma y variedad.
- Investigación lingüística comparada: estudiar la ambigüedad entre fonema y grafema por lengua, ya que el modelo expone el comportamiento en 264 etiquetas y permite medir coincidencia exacta por idioma.
- Preprocesado en pipelines de datos: normalizar entradas fonéticas de corpus abiertos antes de entrenar otros modelos de voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (127.392 palabras, 264 idiomas):

| Métrica | Valor |
|---|---|
| Coincidencia exacta global (held-out) | 75,9 % |
| Media por idioma | 76,6 % |
| Ruso | 98,1 % |
| Suajili | 98,5 % |
| Alemán | 87,5 % |
| Español | 85,9 % |
| Hindi | 82,9 % |
| Portugués | 76,4 % |
| Inglés (UK) | 53,3 % |
| Inglés (US) | 48,8 % |

Comparación con el modelo anterior sobre las 46.763 palabras de test compartidas con la misma pronunciación:

| Subconjunto | Modelo anterior | v8 |
|---|---|---|
| Coincidencia exacta global | 63,7 % | 78,6 % |
| 27 idiomas con 200-1.000 palabras | 55,3 % | 72,5 % |
| 9 idiomas más grandes | 63,2 % | 74,5 % |
| 119 idiomas con menos de 200 palabras | 75,9 % | 74,8 % |
| Inglés estadounidense (3.027 palabras) | 48,3 % | 44,0 % |
| Inglés británico (772 palabras) | 42,2 % | 44,3 % |

Comprobación de las exportaciones ONNX sobre mil filas de test: fp32 76,5 % e int8 dinámico 76,4 %, frente al 75,9 % del modelo completo sobre todas las filas.

## Requisitos de hardware

- Inferencia en CPU viable mediante ONNX Runtime: la exportación int8 ocupa aproximadamente una cuarta parte de la fp32, y el repo total pesa 11,7 GB (los pesos safetensors son 1,2 GB).
- GPU: con 300 M de parámetros, cabe holgadamente en cualquier GPU de consumo; una RTX 3090 fue suficiente para el entrenamiento completo en 13,8 horas.
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño, muy por debajo de los 4 GB en fp32 para los pesos, más memoria de activaciones.
- Despliegue: ONNX Runtime (CPU o GPU), transformers (probado en versiones 4.51 a 4.57 y 5.23), y compatible con text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willwade/byt5-p2g-multilingual (v8) | 299,6 M | no disponible | P2G multilingüe (264 etiquetas) | CC BY-SA 4.0 | Hugging Face, ONNX |
| Modelo anterior del mismo autor (tag `v3-published`) | no disponible | no disponible | P2G multilingüe (142 etiquetas según su card) | CC BY-SA 4.0 | Hugging Face |
| google/byt5-small | ~300 M | no disponible | Seq2seq byte-level genérico | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos P2G alternativos en la información proporcionada.

## Limitaciones y advertencias

- La escritura a partir de la pronunciación es ambigua por naturaleza: una pronunciación puede corresponder a varias grafías válidas, y la coincidencia exacta solo cuenta la elección del lexicón.
- El inglés estadounidense queda por debajo del modelo anterior en las palabras compartidas (44,0 % frente a 48,3 %).
- Los idiomas con menos de 200 palabras compartidas también bajan ligeramente (74,8 % frente a 75,9 %).
- Idiomas escritos en dos alfabetos bajo una misma etiqueta (serbocroata: cirílico y latino) no pueden evaluarse por coincidencia exacta; el 29,4 % refleja la elección de alfabeto, no errores de ortografía.
- La notación IPA de entrada debe coincidir con la de los lexicones actuales; con la notación antigua el rendimiento en inglés estadounidense cae al 41,0 %.
- Licencia CC BY-SA 4.0 con share-alike heredado de Wiktionary y WikiPron: el uso comercial exige cumplir las condiciones de atribución y compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación en palabras fuera de distribución o en variedades con pocos datos; el modelo puede generar grafías plausibles pero incorrectas.
- No es un modelo conversacional ni soporta instrucciones, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willwade/byt5-p2g-multilingual
- Repositorio de lexicones y scripts de entrenamiento: https://github.com/AACTools/voicegarden-lexicons
- Script de referencia ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Código y comparativas de entrenamiento: https://github.com/AACTools/floravox-training
- Dataset WikiPron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset floravox-lexicons: https://huggingface.co/datasets/willwade/floravox-lexicons
- Modelo base: https://huggingface.co/google/byt5-small
