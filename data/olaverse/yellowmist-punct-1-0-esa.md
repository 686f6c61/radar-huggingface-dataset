# olaverse/YellowMIST-Punct-1.0-ESA

## Resumen

YellowMIST-Punct-1.0-ESA es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse, afinado a partir del encoder de caracteres YellowMIST-Encoder-15M-ESA de 15 millones de parametros. Su funcion es insertar los signos de puntuacion y las mayusculas ausentes en texto que carece de ellos, como salidas de reconocimiento automatico del habla (ASR) o mensajes rapidos de chat, escribiendo los signos propios de cada idioma.

El modelo cubre 30 idiomas de Africa central, oriental y austral con escritura latina, incluyendo swahili, kinyarwanda, zulu, xhosa, somali, afrikaans, ingles y criollo mauriciano, entre otros. Al operar a nivel de caracter, no depende de un tokenizador BPE, lo que evita problemas con grafias inusuales o tonos ausentes.

Es relevante porque demuestra que un modelo de 15M de parametros puede superar a un XLM-RoBERTa unas 18 veces mayor en esta tarea concreta para lenguas africanas de bajos recursos, y porque esta disenado para inferencia en CPU con ONNX Runtime, lo que lo hace adecuado para despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres con dos cabezas de clasificacion (signo de puntuacion y mayuscula) |
| Parametros totales | 15.021.015 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenado con piezas de hasta 256 caracteres) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx) |
| Idiomas soportados | 30 idiomas (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-ESA, un encoder de caracteres de 15M de parametros, y anade dos cabezas pequenas de clasificacion por token: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que predice si el caracter debe ser mayuscula. Al procesar caracteres en lugar de subpalabras, el modelo no se rompe con grafias poco frecuentes ni con marcas de tono ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrearon en proporcion al tamano de su texto elevado a la potencia 0,3. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego); las comillas, parentesis y guiones se dejan intactos. No se menciona en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Restauracion de puntuacion en texto sin signos, incluyendo los signos propios de cada idioma (danda, signos etiopes, signos arabes, etc.).
- Truecasing: insercion de mayusculas donde corresponda segun el idioma.
- Procesamiento a nivel de caracter, robusto ante grafias irregulares.
- Multilingue: 30 idiomas africanos de escritura latina.
- Inferencia en CPU mediante ONNX Runtime, orientada a dispositivo.
- Salida en formato clasificacion por token (token-classification).
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Postprocesado de ASR: tomar transcripciones sin puntuacion ni mayusculas y anadir ambos para mejorar la legibilidad de subtitulos o notas de reunion.
- Normalizacion de mensajes de chat: corregir texto enviado en minusculas y sin signos antes de almacenarlo o mostrarlo en un historial.
- Preparacion de corpus para entrenamiento: restaurar puntuacion en textos web o sociales antes de usarlos en pipelines de NLP.
- Subtitulado en tiempo real: integrar el modelo en el flujo de transcripcion en dispositivo (movil o edge) gracias a ONNX int8 en CPU.
- Indexacion y busqueda: mejorar la segmentacion de frases en documentos sin puntuar para facilitar la recuperacion.
- Traduccion automatica: preprocesar texto de entrada sin puntuacion para que el sistema de traduccion reciba frases delimitadas correctamente.
- Accesibilidad: generar texto legible para lectores de pantalla a partir de entradas sin puntuacion.

## Benchmarks y rendimiento

Evaluacion sobre documentos web reservados del corpus YellowMIST (entrada en minusculas y sin puntuacion). F1 medio de puntuacion: 54,2 %; F1 medio de mayusculas: 71,0 %.

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, ~18 veces mayor) sobre el mismo subconjunto (primeras 200 piezas por idioma):

| Idioma | Este modelo (puntuacion) | XLM-R (puntuacion) | Este modelo (mayusculas) | XLM-R (mayusculas) | Marcas comparadas |
|---|---|---|---|---|---|
| afr_Latn | 76,5 % | 65,4 % | 90,9 % | 85,3 % | 458 |
| eng_Latn | 74,9 % | 48,2 % | 91,4 % | 74,8 % | 798 |
| kin_Latn | 60,5 % | 44,0 % | 88,4 % | 78,8 % | 687 |
| som_Latn | 70,4 % | 53,9 % | 81,5 % | 79,0 % | 484 |
| swh_Latn | 61,5 % | 55,3 % | 81,8 % | 75,6 % | 639 |

Resultados por idioma en el test completo (extracto): afr_Latn 76,7 % / 91,9 %; eng_Latn 72,3 % / 91,7 %; nya_Latn 48,4 % / 84,3 %; plt_Latn 66,4 % / 79,9 %; swh_Latn 63,7 % / 84,1 %; zul_Latn 52,2 % / 69,8 %; luo_Latn 26,8 % / 48,2 %; rcf_Latn 20,5 % / 43,1 %. (Puntuacion F1 / mayusculas F1.)

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en int8 ONNX (repo de 0,4 GB con todos los formatos).
- GPU recomendadas: no requiere GPU; disenado para CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo y en dispositivos edge (moviles, Raspberry Pi).
- Opciones de despliegue: libreria `yellowmist` (Python/JS/CLI), ONNX Runtime directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion F1 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ESA | 15M | No disponible (256 caracteres por pieza en entrenamiento) | 54,2 % | Apache-2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x mayor) | No disponible | Inferior en los 5 idiomas comparados | No disponible | Hugging Face |
| Restauradores multilingues basados en XLM-R (genericos) | ~278M | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- F1 de puntuacion medio del 54,2 %: la tarea es dificil y el modelo comete errores frecuentes, especialmente en idiomas con pocos datos (luo_Latn 26,8 %, rcf_Latn 20,5 %).
- Los signos `;` y `:` se confunden con comas; comillas, parentesis y guiones no se restauran.
- No cubre idiomas fuera de los 30 listados ni escrituras no latinas.
- Riesgo de sesgo derivado de la composicion del corpus YellowMIST y del muestreo por volumen de texto.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios.
- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `ESA/`); este repo se mantiene por compatibilidad con versiones antiguas de la libreria.
- No dispone de capacidades generativas generales: solo clasifica signos y mayusculas por caracter.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ESA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta ESA: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/ESA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
