# olaverse/YellowMIST-Punct-1.0-INS

## Resumen

YellowMIST-Punct-1.0-INS es un modelo de restauracion de puntuacion y mayusculas ("truecasing") desarrollado por Olaverse Labs, especializado en cinco idiomas de escrituras indicas del sur: canares (kan), malabar (mal), cingales (sin), tamil (tam) y tulu (tcy), ademas de telugu (tel) en los metadatos. El modelo recibe texto sin puntuacion y en minusculas —como salida de un sistema de reconocimiento de voz o un mensaje rapido de chat— y devuelve el texto con los signos propios de cada escritura y las mayusculas donde la escritura las tiene.

Se trata de un modelo encoder de caracteres de 15 millones de parametros, construido sobre `olaverse/YellowMIST-Encoder-15M-INS` y afinado con dos cabezas de clasificacion por token: una predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion o exclamacion) y otra indica si el caracter es mayuscula. Al operar a nivel de caracter, no depende de un tokenizador y tolera ortografias inusuales o marcas diacriticas ausentes.

Su relevancia actual radica en que cubre un hueco poco atendido: la mayoria de los modelos de restauracion de puntuacion se centran en ingles o en idiomas con escritura latina, mientras que este modelo es diminuto (repo de 0,4 GB), ejecutable en CPU con ONNX Runtime y con un rendimiento superior al de un XLM-RoBERTa unas 18 veces mayor en las lenguas comparadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de caracter con dos cabezas de clasificacion (puntuacion y mayusculas) |
| Parametros totales | 15.007.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (hasta 255 caracteres utiles de entrada) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors y PyTorch |
| Idiomas soportados | kan, mal, sin, tam, tcy, tel |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-INS`, un encoder de caracteres de 15M de parametros, y le anade dos cabezas pequenas de token-classification: una para el signo de puntuacion que sigue a cada caracter (cinco clases: ninguno, punto, coma, interrogacion, exclamacion) y otra para detectar mayusculas. Al procesar caracteres en lugar de subpalabras, evita los problemas de tokenizacion en escrituras indicas y tolera variaciones ortograficas.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto pasado a minusculas. Los idiomas se muestrearon en proporcion al tamano de su texto elevado a la potencia 0,3, lo que equilibra la representacion de lenguas con menos datos. Como detalle de diseno, los signos `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), y las comillas, parentesis y guiones se dejan intactos.

## Capacidades

- Restauracion de puntuacion en cinco idiomas de escrituras indicas del sur, con los signos propios de cada escritura (danda, etc.).
- Truecasing: insercion de mayusculas donde la escritura las contempla (las escrituras indicas del sur no distinguen mayusculas, por lo que la metrica de mayusculas aparece como no disponible).
- Procesamiento a nivel de caracter, robusto frente a ortografias inusuales y marcas diacriticas ausentes.
- Ejecucion en dispositivo (on-device) en CPU mediante ONNX Runtime.
- Integracion con la libreria `yellowmist` (Python, JavaScript y CLI), que selecciona automaticamente la region adecuada para cada idioma.
- No dispone de tool calling, modo agente, vision, audio ni generacion de texto libre: es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Postprocesado de transcripciones de voz (ASR): el modelo recibe la salida sin puntuar ni capitalizar de un sistema de reconocimiento de voz en tamil, telugu o canares y le devuelve la puntuacion y las mayusculas, mejorando la legibilidad sin necesidad de GPU.
- Normalizacion de mensajes de chat y SMS: en aplicaciones de mensajeria donde los usuarios escriben sin signos, el modelo puede restaurar comas, puntos e interrogaciones antes de mostrar o archivar el texto.
- Limpieza de subtitulos y transcripciones de video: los subtitulos generados automaticamente suelen carecer de puntuacion; este modelo los puntua por piezas de hasta 255 caracteres, lo que encaja con la longitud tipica de una linea de subtitulo.
- Preprocesado para pipelines de NLP aguas abajo: antes de pasar texto a un analizador morfosintactico o a un modelo de traduccion, la restauracion de puntuacion y mayusculas mejora la segmentacion de frases.
- Indexacion y busqueda documental: textos OCR o extraidos de PDF sin puntuacion pueden normalizarse para mejorar la recuperacion y la legibilidad de los resultados.
- Aplicaciones moviles y de borde sin conexion: al ser un modelo de 15M de parametros en ONNX int8, cabe en dispositivos con recursos limitados y puede ejecutarse en CPU sin depender de la nube.
- Afinado para dominios propios: el cuaderno de fine-tuning publicado permite continuar el preentrenamiento con texto propio y exportar a ONNX, util para sectores con jerga especifica.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (nunca usados en entrenamiento), con entrada en minusculas y sin puntuacion. La F1 de puntuacion solo cuenta un acierto si el signo es el correcto en la posicion correcta.

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| kan_Knda | 72,7 % | – | 1547 |
| mal_Mlym | 64,0 % | – | 1432 |
| tel_Telu | 77,6 % | – | 1300 |
| sin_Sinh | 81,6 % | – | 1255 |
| tam_Taml | 82,6 % | – | 1212 |

Media de F1 de puntuacion: **75,7 %**.

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor) sobre el mismo subconjunto (primeros 200 fragmentos por idioma):

| Idioma | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas | Marcas comparadas |
|---|---|---|---|---|---|
| kan_Knda | **71,2 %** | 57,1 % | – | – | 721 |
| mal_Mlym | **69,6 %** | 53,0 % | – | – | 561 |
| tam_Taml | **82,5 %** | 63,3 % | – | – | 662 |
| tel_Telu | **74,9 %** | 56,0 % | – | – | 630 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8; el modelo pesa 15M de parametros y el repo completo ocupa 0,4 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada si se desea acelerar.
- Cabe en GPU consumer y en dispositivos de borde (moviles, Raspberry Pi) gracias a su tamano reducido.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python, JavaScript y CLI), PyTorch para fine-tuning.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (tamil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INS | 15M | 256 caracteres | 82,5 % (subconjunto) | Apache 2.0 | Hugging Face, ONNX, libreria yellowmist |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x mayor) | 512 tokens | 63,3 % (mismo subconjunto) | no disponible en la informacion | Hugging Face |
| Modelos de restauracion de puntuacion para indicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No restaura comillas, parentesis ni guiones: estos caracteres se dejan tal cual estaban en la entrada.
- Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), por lo que no distingue punto y coma ni dos puntos.
- La longitud de contexto es de 256 caracteres por pieza; los textos mas largos deben cortarse en fragmentos de hasta 255 caracteres, preferiblemente en espacios.
- Las escrituras indicas del sur no distinguen mayusculas, por lo que la metrica de truecasing no aplica en estos idiomas.
- El modelo esta entrenado solo para cinco idiomas de escrituras indicas del sur (kan, mal, sin, tam, tcy) y telugu; no se ha evaluado en otros idiomas.
- Riesgo de alucinacion de puntuacion: al ser un modelo discriminativo, puede insertar signos donde no corresponden o omitirlos en frases largas o ambiguas.
- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `INS/`); este repo se mantiene por compatibilidad con versiones antiguas de la libreria.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del corpus de entrenamiento si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INS
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Modelo comparado (XLM-RoBERTa): https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
