# XDcobra/CATT-EO-ONNX

## Resumen

CATT-EO-ONNX es una exportación a ONNX del modelo encoder-only de CATT (Character-based Arabic Tashkeel Transformer), un sistema desarrollado por Abjad AI para la diacritización automática de texto árabe (tashkeel), es decir, la inserción de las marcas vocálicas que habitualmente se omiten en la escritura árabe contemporánea. La conversión, no oficial, la firma el usuario XDcobra y se distribuye en dos variantes: `onnx/fp32` con los pesos originales sin modificar (78 MB) e `onnx/int8` cuantizado a 8 bits (21 MB), ambas con un decodificador común de 37 kB.

El modelo resuelve un problema práctico de procesamiento de árabe: añadir fatha, kasra, damma, tanwin, sukun y shadda a pasajes escritos sin vocales, tarea útil para materiales didácticos de aprendices del idioma y para la entrada de sistemas de síntesis de voz entrenados sobre texto vocalizado. Su relevancia actual radica en que empaqueta un modelo de investigación (el paper arXiv:2407.03236) en un formato ligero y portable (ONNX Runtime, int8) destinado explícitamente a dispositivos móviles y a su integración en `react-native-sherpa-onnx`.

Arquitectura Transformer encoder-only de caracteres, con ventana máxima de 1.024 caracteres (letras y espacios), licencia Apache 2.0 y soporte exclusivo para árabe de estándar moderno.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only a nivel de caracteres (CATT, Character-based Arabic Tashkeel Transformer) |
| Parámetros totales | no disponible (tamaño del repo: 0,1 GB; encoder fp32: 78 MB; encoder int8: 21 MB; decoder: 37 kB) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 caracteres (letras y espacios) |
| Tipos de cuantización | fp32 (original sin cambios) e int8 (cuantización de 8 bits) |
| Idiomas soportados | Árabe (`ar`), exclusivamente árabe de estándar moderno |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/fp32` y `onnx/int8`), ejecutable con ONNX Runtime y sherpa-onnx |
| Pipeline | token-classification |
| Dimensión de salida del encoder | 512 |
| Dimensión de salida del decoder | 18 (una puntuación por marca vocálica; la mayor cuenta) |
| Tamaño | 0,1 GB (repositorio) |

## Arquitectura y entrenamiento

CATT es un Transformer encoder-only que opera sobre caracteres rather que sobre subpalabras: cada letra recibe un identificador entero y el espacio entre palabras se codifica con el valor 3. El encoder procesa la secuencia `src` con forma `[batch, length]` (int64) y una máscara `src_mask` con forma `[batch, 1, length, length]`; con un solo texto la máscara es `True` en todas las posiciones. La salida `encoder_output` (`[batch, length, 512]`) alimenta al decodificador, que produce `decoder_output` (`[batch, length, 18]`): para cada posición se elige la marca con mayor valor. El tokenizador de Abjad AI añade signos de inicio y fin, pero este modelo se entrenó sin ellos y el autor advierte de que incluirlos empeora la precisión.

El entrenamiento original, realizado por Abjad AI, empleó el corpus Tashkeela (fundamentalmente árabe clásico) junto con un millón de frases procedentes de sitios de noticias y de X cuyas marcas provenían de una versión anterior del modelo, un esquema de etiquetado iterativo o self-training. El paper documenta 22,1 % de palabras con marca errónea en WikiNews y 35,5 % en el conjunto CATT. La versión ONNX replica de cerca esos resultados (20,6 % y 35,6 % en fp32) gracias a un cambio de inferencia: cortar el texto solo en finales de oración, no en cada signo de puntuación. La cuantización int8 apenas degrada la salida (coincidencia del 99,8 % de las letras con fp32) y reduce el almacenamiento a una cuarta parte y la memoria a la mitad. Es importante señalar que la exportación ONNX es una versión modificada y no un lanzamiento oficial de Abjad AI.

## Capacidades

- Predicción de marcas vocálicas sobre texto árabe: fatha, kasra, damma, los tres tanwin (finales doblados), sukun y shadda.
- Conserva las marcas vocálicas que ya estén presentes en el texto de entrada.
- No incluye el alef pequeño sobre una letra (como en `هٰذا`) entre sus marcas objetivo.
- Opción de flujo de inferencia para dejar sin vocal la última letra de cada palabra (`wordEndings: 'leave'`).
- Procesamiento de documentos completos y de texto en vivo o incremental (método `diacritize` del motor).
- Integración como modelo de tipo `catt` en `react-native-sherpa-onnx`, con ejemplos en TypeScript.
- Exportación a sherpa-onnx nativo mediante los parámetros `--catt-encoder` y `--catt-decoder`.
- Inferencia directa con ONNX Runtime gestionando manualmente `src`, `src_mask`, `encoder_output` y `decoder_output`.
- No ofrece tool calling, razonamiento multi-paso, visión, audio ni generación de texto libre: es un clasificador de tokens por carácter.

## Casos de uso

- Material didáctico para aprendices de árabe: el modelo vocaliza frases y pasajes para que estudiantes puedan leer la pronunciación sin conocer de antemano las reglas gramaticales; el tamaño int8 (21 MB) permite su uso en una aplicación web o móvil sin servidor.
- Síntesis de voz con texto vocalizado: los sistemas TTS entrenados sobreárabe con marcas necesitan la vocalización previa; el modelo la genera en el dispositivo antes de alimentar al motor de voz.
- Aplicaciones móviles en React Native: integrado como modelo `catt` en `react-native-sherpa-onnx`, permite diacritizar texto en vivo mientras se escribe o se pega un documento sin conexión y sin depender de servicios en la nube.
- Formateo de textos para accesibilidad y lectura asistida: añadir vocales mejora la lectura de textos legales, periodísticos o educativos para lectores con dificultades o para lectores no nativos que usan un lector de pantalla.
- Preprocesamiento de corpus para NLP lingüístico: normalizar y enriquecer corpus árabes sin vocales (noticias, redes sociales) antes de tareas de análisis morfológico, desambiguación o entrenamiento de modelos posteriores.
- Verificación ortográfica y edición editorial asistida: una redacción que produzca contenido árabe vocalizado puede usar el modelo como borrador automático y luego revisión humana, especialmente útil en medios que publican textos de es-escritura completa.
- Pipeline de corte inteligente para textos largos: el autor documenta una librería que corta por finales de oración antes de inferir, lo que mejora la precisión; ese pipeline puede reutilizarse para procesar documentos de cualquier longitud respetando el límite de 1.024 caracteres.

## Benchmarks y rendimiento

Datos extraídos del paper y de los resultados del autor de la ficha, sobre dos conjuntos de noticias con marcas vocálicas originales:

| Conjunto | Métrica | Original (fp32) | int8 | Paper |
|---|---|---:|---:|---:|
| WikiNews (400 textos, 2013-2014) | Palabras con alguna marca errónea | 20,6 % | 20,6 % | 22,1 % |
| WikiNews, sin contar la última letra | Palabras con alguna marca errónea | 11,1 % | 11,2 % | no disponible |
| Conjunto CATT (742 frases, 2023) | Palabras con alguna marca errónea | 35,6 % | 35,7 % | 35,5 % |
| Conjunto CATT, sin contar la última letra | Palabras con alguna marca errónea | 29,8 % | 29,9 % | no disponible |

DER (Diacritization Error Rate, contada sobre letras y espacios según el paper): 4,8 % en WikiNews y 8,8 % en el conjunto CATT con ambas variantes. Las variantes int8 y fp32 coinciden en el 99,8 % de las letras. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el formato int8 ocupa 21 MB de pesos (encoder) más 37 kB de decoder; fp32 ocupa 78 MB. En la práctica cabe en cualquier dispositivo con una fracción de GB de memoria, sin necesidad de GPU.
- GPU recomendadas: no se requieren. Cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU de un móvil puede ejecutar la inferencia; el modelo está pensado para dispositivos móviles.
- Cabe en GPU consumer y en móviles: sí, en todas las GPU consumer dispone de margen amplio; la variante int8 está diseñada explícitamente para teléfonos.
- Opciones de despliegue: ONNX Runtime directo, `sherpa-onnx` nativo (`--catt-encoder` y `--catt-decoder`) y la capa `react-native-sherpa-onnx` para aplicaciones React Native.
- Latencia y throughput: no disponibles en la documentación; el tamaño reducido (21 MB int8) sugiere latencias de milisegundos por frase en CPU, pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Precisión (palabras erróneas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CATT-EO-ONNX (int8) | 21 MB (encoder) | 1.024 caracteres | 20,6 % WikiNews / 35,7 % CATT | Apache 2.0 | ONNX en HF, sherpa-onnx |
| CATT original (Abjad AI) | 78 MB (encoder, fp32) | 1.024 caracteres | 22,1 % WikiNews / 35,5 % CATT (paper) | Apache 2.0 | Repositorio abjadai/catt |
| Otros modelos de diacritización árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otras implementaciones (por ejemplo, clasificadores BiLSTM o modelos basados en AraBERT) en la información proporcionada.

## Limitaciones y advertencias

- **Las marcas son conjeturas**: muchas palabras árabes admiten varias lecturas y solo el contexto determina la correcta. El ejemplo del autor: en `رفع الجندي علم بلاده` el modelo interpreta `علم` como "conocimiento" (`عِلْم`) en lugar de "bandera" (`عَلَم`). Debe revisarse manualmente en nombres propios, textos religiosos y materiales docentes.
- **Las terminaciones dependen de la gramática**: la marca de la última letra se deduce de toda la oración; en WikiNews casi la mitad de las palabras erróneas fallan solo ahí (11,1 % frente a 20,6 %). Las terminaciones suelen ser silenciosas en el habla cotidiana, por lo que puede no ser necesario vocalizarlas.
- **Solo cuentan las letras**: el modelo no ve dígitos, signos de puntuación ni otros alfabetos. Un número en cifras altera la marca de la palabra siguiente; escribirlo como palabra (`ثلاثة` en lugar de `3`) corrige el resultado.
- **Solo árabe**: no cubre persa, urdu ni otras lenguas en alfabeto árabe. Los conjuntos de prueba son árabe de estándar moderno; no hay cifras para dialectos.
- **Longitud máxima de 1.024 caracteres**; en textos más largos conviene cortar solo en finales de oración, ya que los fragmentos cortos empeoran las marcas.
- **Riesgo de alucinación de marcas**: al tratarse de una tarea de etiquetado carácter a carácter, el modelo siempre emite una marca, incluso cuando la correcta es ambigua; no expone nivel de confianza.
- **Licencia Apache 2.0**: permite uso comercial y adaptación, incluida la re distribución; la exportación ONNX es una modificación no oficial del autor XDcobra y conserva el archivo `LICENSE` y un `NOTICE` que documenta el cambio en la variante int8.
- **En producción**: no usar sin revisión humana en textos legales, religiosos, educativos o con nombres propios; verificar siempre el corte del texto en oraciones completas y no añadir signos de inicio y fin al tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XDcobra/CATT-EO-ONNX
- Repositorio original de CATT (Abjad AI): https://github.com/abjadai/catt
- Paper: https://arxiv.org/abs/2407.03236
- Conjunto WikiNews: https://aclanthology.org/W17-1302/
- Biblioteca react-native-sherpa-onnx: https://github.com/XDcobra/react-native-sherpa-onnx
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
