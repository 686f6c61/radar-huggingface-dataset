# XiajieGuo/vyutpatti-tangut-cursive-ocr

## Resumen

Vyutpatti-Tangut-OCR v4.7 es una suite de OCR especializada en escritura tangut (西夏文), desarrollada por XiajieGuo, orientada a filología, documentos históricos de Khara-Khoto (黑水城), manuscritos a pincel, ediciones bilingües tangut-han, monografías académicas y tablas interlineales de cuatro y tres líneas del CASS. No es un modelo único, sino un conjunto de modelos neuronales independientes entrenados desde cero y exportados a ONNX en INT8, con un peso total de aproximadamente 314,5 MB y ejecución en CPU pura sin dependencias de PyTorch.

La suite se organiza en cinco etapas: segmentación y corrección de inclinación de página, reconocimiento de líneas en tres ramas (vertical histórica, horizontal académica y multilingüe), verificación glifo a glifo con dos modelos de reconocimiento de carácter (6.176 glifos tangut y 11.700 caracteres han de bloque xilográfico), re-puntuación contextual con modelos de lenguaje de 6 capas y corrección de lagunas. Opcionalmente se puede combinar con un modelo de visión-lenguaje de 7.000 millones de parámetros (`Vyutpatti-Tangut-DocVLM-7B-v3`) para páginas completas en GPU y con un corrector de líneas de 3.000 millones de parámetros.

El proyecto es relevante porque el tangut es una escritura logográfica muerta con abundantes homóglifos y variantes xilográficas, un ámbito donde los OCR generalistas fallan de forma sistemática. La suite reporta un CER del 3,52% sobre un conjunto de 1.085 filas tipografiadas (`zzz_typeset`), un 10,20% de CER global sobre 8.675 filas y un 99,12% de Top-1 en el conjunto MTHv2 retenido para el modelo de glifos han. En el momento de la consulta el repositorio no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa de OCR: segmentacion de layout, CTC por lineas (reconocimiento de secuencia), ConvNeXt + ArcFace para clasificacion de glifos, transformer enmascarado de 6 capas para puntuacion contextual y n-gramas de 5; opcionalmente un VLM de 7B |
| Parametros totales | No disponible de forma agregada; el submodelo de glifos han usa ConvNeXt-Tiny y el DocVLM opcional tiene 7.000 millones de parametros |
| Parametros activos | No aplica (no se indica composicion MoE) |
| Longitud de contexto | No disponible (los componentes de linea operan a nivel de linea y la puntuacion contextual usa 6 capas de transformer enmascarado) |
| Tipos de cuantizacion | INT8 ONNX (Model Context Protocol suite principal); el DocVLM opcional se ofrece como modelo aparte sin cuantizacion detallada |
| Idiomas soportados | Tangut (txg), chino (zh), ingles (en) y ruso (ru) segun los metadatos; la suite cubre ademas notacion IPA, IAST, rimas y transcripcion Leipzig en la rama `Vyutpatti-Line-v3.3` |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8); el modelo opcional DocVLM-7B no especifica formato en la informacion proporcionada |

Otros datos del repositorio: tamano de 0,8 GB, libreria ONNX, pipeline `image-to-text`, creado el 23 de diciembre de 2026 y actualizado el 29 de diciembre de 2026.

## Arquitectura y entrenamiento

El pipeline de cinco etapas comienza con un motor de correccion de layout (deskew de +-6 grados, segmentacion vertical de derecha a izquierda y horizontal de arriba a abajo, supresion de reglas de marco horizontales y parser de tablas interlineales del CASS). A continuacion, tres ramas de reconocimiento de lineas decodifican el texto: la vertical historica (`Vyutpatti-Line-Historical-V-v4.7`, 49,16 MB INT8, vocabulario de 17.913 entradas), la horizontal academica (`Vyutpatti-Line-H-v4.7`, 45,85 MB INT8, que cubre tangut, unos 10.700 caracteres han, cirilico y espacios) y la multilingue (`Vyutpatti-Line-v3.3`, 19,5 MB INT8, para notacion IPA, rimas, IAST y Leipzig). La tercera etapa realiza verificacion glifo a glifo con dos modelos independientes basados en ConvNeXt y ArcFace: `Vyutpatti-Glyph-v4.2` (73,5 MB, 6.176 glifos tangut y 402 IDS) y `Vyutpatti-HanGlyph-v4.4` (38,53 MB, 11.700 caracteres han, 99,12% Top-1 en MTHv2 retenido). La cuarta etapa re-puntua con `Vyutpatti-BiLM-v4` (transformador enmascarado de 6 capas, perplejidad 35,07, que ademas restaura marcadores de laguna) junto a un n-grama de 5 de caracteres han clasicos filtrado por fuga. La quinta etapa cierra el proceso con fusion y salida (la model card se corta en la descripcion de esta etapa).

Entre las innovaciones documentadas destacan la fusion a nivel de caracter de dos ramas de linea independientes para columnas verticales tangut de baja confianza, lo que evita desplazamientos de temporizacion en CTC de uno a dos frames; la normalizacion de homoglifos sensible al contexto; y un mecanismo de aprendizaje activo con aislamiento por obra completa y por 5-gramas para evitar fugas entre los datos de entrenamiento y el conjunto de evaluacion. Los modelos se entrenan desde cero y se exportan a INT8 ONNX con una carga en frio de aproximadamente 0,35 segundos en CPU, sin usar PyTorch en inferencia. La model card cita muestreo real del conjunto MTHv2 con tope por caracter (`max_per_char=18` en HanGlyph-v4.4, `max_per_char=220` en subcolumnas cortas) para reducir el sesgo de frecuencia de mantras del Tripitaka, y el uso de `Unihan_Variants.txt` del Consorcio Unicode para ampliar variantes xilograficas.

## Capacidades

- Reconocimiento de texto tangut en impresos xilograficos, manuscritos a pincel y ediciones academicas interlineales, en orientacion vertical y horizontal.
- Reconocimiento de caracteres han de bloque xilografico con variantes historicas (por ejemplo, formas como 隂, 皷, 菓, 躰, 臈) a partir de un vocabulario de 11.700 entradas.
- Verificacion morfologica de glifos con tres vistas y rescate cruzado tangut-han para casos de muy baja confianza (p < 0,62).
- Restauracion de lagunas (`□`) y puntuacion contextual mediante modelo de lenguaje de 6 capas y n-gramas de 5 caracteres han clasicos.
- Procesamiento de notacion filologica auxiliar: IPA, rimas, IAST y transcripcion Leipzig en la rama multilingue.
- Segmentacion automatica de tablas interlineales de cuatro y tres lineas del CASS, supresion de marcos y rechazo de bordes y lomos.
- Distincion entre folio latino y catalogo ruso (por ejemplo, `инв. №`) y normalizacion de homoglifos segun contexto.
- Soporte de simbolos de indice y concordancia de monografias academicas: barras, numerales circulados, punto medio y marcadores de laguna.
- No se mencionan capacidades de tool calling, function calling, razonamiento multi-paso ni modo pensamiento en la informacion disponible.

## Casos de uso

- Digitalizacion de manuscritos xilograficos de Khara-Khoto: el pipeline segmenta automaticamente paginas con inclinacion de hasta +-6 grados y columnas verticales de derecha a izquierda, lo que permite procesar lotes de escaneos historicos sin pre-rectificacion manual en CPU.
- Edicion de corpus academicos interlineales del CASS: el parser de tablas reconoce la estructura de cuatro y tres lineas y asocia cada columna tangut con su transcripcion correspondiente, reduciendo el trabajo de transcripcion manual en publicaciones filologicas.
- Creacion de diccionarios y concordancias: los simbolos de indice y concordancia (numerales circulados, marcas de laguna, punto medio) se preservan en la salida, lo que facilita generar entradas indexables a partir de glosarios bilingues (`luo_glossary`).
- Restauracion de textos fragmentarios: el modelo `BiLM-v4` repuntua secuencias y restaura marcadores de laguna en pasajes deteriorados, util para reconstruir lecturas plausibles en documentos dañados antes de su revision por un filologo.
- Procesamiento de tripiṭaka y textos rituales: el muestreo equilibrado por caracter de `HanGlyph-v4.4` mitiga la sobrerrepresentacion de mantras, lo que mejora la precision en glosarios y textos liturgicos frente a OCR generalistas.
- Verificacion cruzada de transcripciones existentes: la etapa de verificacion glifo a glifo compara la salida de linea con el clasificador de caracteres y activa rescate cruzado en caso de discrepancia, lo que sirve como control de calidad sobre corpus ya transcritos.
- Digitalizacion de monografias con notacion linguistica: la rama `Line-v3.3` reconoce IPA, IAST, rimas y transcripciones Leipzig, lo que permite procesar articulos de linguistica historica que mezclan tangut con notacion tecnica.

## Benchmarks y rendimiento

Los datos de la model card son resultados internos del proyecto sobre conjuntos propios y de MTHv2, no comparaciones publicas independientes:

| Conjunto | Metrica | Valor |
|---|---|---|
| `zzz_typeset` (1.085 filas) | CER | 3,52% (tangut 99,54%, han 97,44%, coincidencia exacta 82,58%) |
| `zzz_typeset` frente a `mixocr-v4.9` | CER | 3,52% frente a 9,04% |
| Global (8.675 filas) | CER | 10,20% |
| Global (8.675 filas) | Coincidencia exacta | 70,21% |
| Global (8.675 filas) | Precision han | 82,77% (sube desde 79,15%) |
| `zzz_wb` | Precision han | 73,94% (+5,77 puntos) |
| `luo_glossary` | Precision han | 72,32% (+5,29 puntos) |
| `suijin741` | CER / exacta | 14,67% / 21,19% |
| `gaowang` | Precision / exacta | 88,95% / 40,00% |
| `jingang` | Precision / exacta | 96,63% / 75,68% |
| MTHv2 retenido (11.700 han) | Top-1 | 99,12% |
| `Vyutpatti-BiLM-v4` | Perplejidad | 35,07 |
| Lineas historicas y horizontales | FPR negativo | 0,00% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) porque la tarea es de OCR especializado y no de generacion general.

## Requisitos de hardware

- La suite principal en INT8 ONNX ocupa aproximadamente 314,5 MB y funciona en CPU pura, con una carga en frio de unos 0,35 segundos; el repositorio pesa 0,8 GB en total.
- No requiere GPU ni PyTorch para inferencia; cualquier CPU moderna con suficiente memoria RAM (los submodelos individuales van de 7,15 MB a 73,5 MB) puede ejecutarla.
- El componente opcional `Vyutpatti-Tangut-DocVLM-7B-v3` (7.000 millones de parametros) requiere GPU; la model card no detalla VRAM ni latencias para este submodelo, por lo que no esta disponible la estimacion concreta.
- El corrector de lineas opcional `vyutpatti-tangut-vlm-ocr-3b` tiene 3.000 millones de parametros y tampoco incluye requisitos de hardware detallados en la informacion disponible.
- Runtime: ONNX Runtime para la suite principal. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card cita Python 3.10+ y exportacion XeLaTeX.
- Latencia y throughput: no disponibles salvo el mencionado tiempo de carga en frio de 0,35 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vyutpatti-Tangut-OCR v4.7 | Suite OCR (CPU, ONNX) | ~314,5 MB en INT8; opcional DocVLM-7B | No disponible | CER 3,52% en `zzz_typeset`; 10,20% global | MIT | Hugging Face |
| `mixocr-v4.9` | OCR generalista citado por el autor | No disponible | No disponible | CER 9,04% en `zzz_typeset` | No disponible | No disponible |
| Vyutpatti-Tangut-DocVLM-7B-v3 | VLM opcional del mismo autor | 7B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Vyutpatti-Tangut-VLM-OCR-3B | Corrector de lineas del mismo autor | 3B | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros sistemas OCR especificos de tangut para una comparativa externa.

## Limitaciones y advertencias

- La model card esta escrita en chino e ingles y describe los resultados sobre conjuntos internos del proyecto; no hay validacion independiente publicada.
- El repositorio tiene cero descargas y cero likes, y fue creado el 23 de diciembre de 2026, por lo que la madurez de la documentacion y de la comunidad es muy limitada.
- El aviso de la model card ("100% Clean-Room") es una afirmacion del autor; los datos de entrenamiento no se detallan en cantidad de tokens, composicion completa ni uso de RLHF o DPO.
- La licencia MIT permite uso comercial, pero el proyecto no ofrece garantias ni soporte; su naturaleza filologica implica revisar siempre las transcripciones producidas.
- El alto numero de variantes de caracteres han (hasta 11.700) y el sesgo documentado de frecuencias de mantras del Tripitaka requieren precauciones especiales en textos liturgicos.
- La descripcion del pipeline se interrumpe en la quinta etapa en la model card accesible, por lo que la salida final XeLaTeX y los detalles de fusion no estan completamente documentados.
- La precision global del 10,20% de CER sobre 8.675 filas es notablemente peor que el 3,52% en el subconjunto tipografiado, por lo que no debe extrapolarse el mejor resultado a cualquier documento.
- No se especifican limitaciones de ventana de contexto ni de idiomas fuera de txg, zh, en y ru; las indicaciones de IPA, IAST y Leipzig en la rama multilingue sugieren coberturas parciales no cuantificadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/XiajieGuo/vyutpatti-tangut-cursive-ocr
- Referencia del autor en la model card: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- DocVLM-7B v3 del mismo autor: https://huggingface.co/XiajieGuo/vyutpatti-tangut-docvlm-7b-v3
- Corrector VLM 3B citado: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Unihan Variants del Consorcio Unicode (fuente citada): no disponible URL directa en la informacion proporcionada
- Conjunto MTHv2 (fuente de entrenamiento citada): no disponible URL directa en la informacion proporcionada
