# XDcobra/granite-docling-258M-ONNX

## Resumen

Granite Docling 258M ONNX es una conversión a ONNX de 8 bits del modelo ibm-granite/granite-docling-258M, un VLM (vision-language model) de 258 millones de parámetros orientado a la lectura de documentos a partir de imágenes: páginas completas, tablas, fórmulas y bloques de código. La conversión la publica XDcobra, que no es IBM, y está pensada para dispositivos móviles y para la familia `doc_vlm` de la librería react-native-sherpa-onnx.

El modelo base emplea la arquitectura Idefics3, propia de modelos imagen-texto, y el pipeline declarado es image-text-to-text. Resuelve el problema de extraer estructura y contenido de documentos escaneados o fotografiados en entornos con poca memoria, donde los modelos OCR tradicionales no conservan tablas o fórmulas y los VLM grandes no caben. Su relevancia ahora radica en que la cuantización por filas/columnas que introduce esta versión reduce el impacto de los valores atípicos en la activación y mejora la fidelidad de tablas y páginas frente a la cuantización int8 habitual.

Tamaño del repositorio: 0,3 GB. Idiomas declarados: inglés (en). Licencia: Apache 2.0. El modelo base tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Idefics3 (vision-language, encoder de visión + decoder transformer); archivos ONNX separados para encoder, embeddings y decoder |
| Parámetros totales | 258 millones (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 por columna/fila (un rango por parche de imagen en el encoder y por token en el decoder); embeddings int8; primera convolución y posiciones en float32 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con archivos `.onnx_data` asociados) |

Tamaños de los archivos:

| Fichero en `onnx/` | Tamaño | Pesos |
|---|---:|---|
| `vision_encoder_quantized.onnx` | 99 MB | 8 bits, una escala por columna; primera convolución y posiciones en float32 |
| `embed_tokens_quantized.onnx` | 58 MB | 8 bits |
| `decoder_model_merged_quantized.onnx` | 168 MB | 8 bits, una escala por columna |

Cada fichero `.onnx` requiere su `.onnx_data` junto a él. El archivo completo ocupa unos 279 MB frente a 238 MB de la versión int8 habitual (41 MB más).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3, que combina un encoder de visión con un decoder transformer de lenguaje para el pipeline image-text-to-text. En esta versión ONNX, el encoder de visión y el decoder se han regenerado desde los ficheros float32 de onnx-community/granite-docling-258M-ONNX, mientras que los embeddings de tokens son los ficheros int8 de ese mismo repositorio y permanecen sin cambios.

La innovación técnica destacable es el esquema de cuantización. Los grafos int8 convencionales usan un único rango para toda la entrada de una matriz, lo que en el encoder de visión hace que unos parches de imagen con valores cien veces mayores dejen sin resolución a los demás, y en el decoder los tokens del prompt compartan rango, provocando que el modelo escriba filas de más al terminar una tabla. En esta versión cada parche y cada token tiene su propio rango: en el encoder desde su valor mínimo hasta el máximo; en el decoder con la misma distancia a ambos lados del cero. No requiere operadores adicionales ni ajustes extra.

No consta entrenamiento adicional: la conversión se realizó con el script `scripts/ocr-models/doc-vlm/quantize_by_row.py` del repositorio react-native-sherpa-onnx, sin reentrenamiento y sin necesidad de imágenes.

## Capacidades

- Lectura de documentos a partir de imágenes: páginas completas, tablas, fórmulas y bloques de código.
- OCR con extracción de estructura (document parsing), orientado a tablas y fórmulas.
- Inferencia de imagen a texto (image-text-to-text) con salida conversacional.
- Procesamiento en dispositivos móviles mediante ONNX Runtime, incluido soporte para procesadores con SME.
- Integración en aplicaciones React Native a través de react-native-sherpa-onnx (`createOcr` con `modelType: 'doc_vlm'`).
- El idioma declarado es únicamente el inglés.
- No se documentan tool calling, modo de razonamiento ni otras capacidades avanzadas.

## Casos de uso

- Digitalización de facturas y albaranes en una app móvil: el modelo lee tablas de una foto y produce celdas estructuradas; el archivo int8 cabe en el repositorio de la aplicación (0,3 GB) y se ejecuta en el propio teléfono sin servidor.
- Extracción de tablas de informes financieros escaneados: la cuantización por columna evita el problema de filas de más al final de la tabla, lo que resulta clave para pipelines de contabilidad.
- Reconocimiento de fórmulas matemáticas en apuntes o libros: el modelo base está etiquetado como `formula` y `document-parse`, adecuado para digitalizar material académico a formato estructurado.
- Procesamiento de bloques de código en capturas de pantalla: útil en aplicaciones que extraen fragmentos de código desde tutoriales o documentación fotografiada.
- OCR en entornos sin conectividad: al ejecutarse con ONNX Runtime localmente, sirve para aplicaciones de campo donde no hay red (inspección, logística, sanidad).
- Parser de páginas completas en un flujo RAG: trocear y estructurar PDFs o fotos antes de indexarlos en un buscador documental.
- Integración en apps React Native con react-native-sherpa-onnx: caso principal declarado por el autor, usando `createOcr` con `modelType: 'doc_vlm'`.

## Benchmarks y rendimiento

La model card reporta resultados de precisión de la cuantización (no de benchmarks estándar como MMLU o HumanEval) sobre 60 imágenes de tablas (1883 celdas; rectas, inclinadas, pequeñas y fotografiadas) y 35 páginas completas. Una tabla con una fila de más cuenta como fallo. Una página se considera defectuosa si pierde una tabla, se detiene antes de tiempo, no termina o resulta demasiado larga.

| Encoder de visión | Decoder | Celdas correctas | Tablas sin fallos | Caracteres de página distintos de float32 | Páginas con fallo |
|---|---|---:|---:|---:|---:|
| **esta versión** | **esta versión** | **97,6 %** | **52 de 60** | **2,2 %** | **0 de 35** |
| float32 | int8 habitual | 95,9 % | 50 de 60 | 8,4 % | 3 de 35 |
| int8 habitual | int8 habitual | 65,2 % | 13 de 60 | 58,1 % | 19 de 35 |

Rendimiento en dos teléfonos: entre un 20 y un 35 % menos de tiempo que con el encoder de visión float32; frente a los archivos int8 habituales depende del dispositivo: 12–14 % menos de tiempo en un teléfono y 7–15 % más en un teléfono más lento.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tamaño total del paquete: ~279 MB en disco; el repositorio completo ocupa 0,3 GB.
- Diseñado para ejecución en teléfonos (móvil) con ONNX Runtime; sin requisito documentado de VRAM de escritorio.
- Encoder de visión: 99 MB int8; decoder: 168 MB int8; embeddings: 58 MB int8. Ejecutable en dispositivos con memoria reducida, ajustado a un VLM de 258M.
- No requiere GPU: los datos indican ejecución en CPUs móviles, con aceleración por SME en procesadores compatibles.
- Estrategias de despliegue certificadas: ONNX Runtime y react-native-sherpa-onnx (`createOcr`).
- Compatible con vLLM, llama.cpp, Ollama o TGI: no disponible (formato ONNX, no GGUF).
- Latencia/throughput: no se publican cifras absolutas, solo comparativas relativas (20–35 % menos tiempo frente a float32 en el encoder).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (granite-docling-258M ONNX int8 por columna) | 258M | no disponible | 97,6 % celdas, 0/35 páginas con fallo (pruebas propias) | Apache 2.0 | Hugging Face, ONNX |
| onnx-community/granite-docling-258M-ONNX (int8 habitual) | 258M | no disponible | 65,2 % celdas, 19/35 páginas con fallo | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-258M (float32 original) | 258M | no disponible | 95,9 % celdas (encoder float32), 3/35 páginas con fallo | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- En una foto de tabla la primera columna acabó al final: los números son correctos pero quedan bajo encabezados erróneos. En procesadores con SME ocurrió lo mismo con una tabla que no era foto. Conviene revisar los encabezados antes de usar los datos.
- En otra foto falta la última columna y los encabezados aparecen desplazados una posición a la izquierda.
- Otros fallos detectados son caracteres sueltos: `ä` leída como `a`, un símbolo de grado incorrecto. En las 60 tablas no falló ningún dígito salvo un caso con SME (09:30 en lugar de 07:30).
- El modelo solo declara inglés; el reconocimiento de texto en otros idiomas no está garantizado.
- Es una versión modificada no oficial de IBM; para producción conviene verificar el comportamiento frente al modelo original.
- Los archivos son 41 MB más grandes que la cuantización int8 habitual (279 frente a 238 MB).
- Riesgo de alucinación de estructura en tablas mal alineadas o imágenes de baja calidad; debe validarse la salida en flujos críticos.
- Licencia Apache 2.0 permite uso comercial, sujeta a los términos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XDcobra/granite-docling-258M-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-258M
- Repositorio ONNX de referencia: https://huggingface.co/onnx-community/granite-docling-258M-ONNX
- Proyecto de integración: https://github.com/XDcobra/react-native-sherpa-onnx
