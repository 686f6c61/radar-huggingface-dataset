# olaverse/YellowMIST-Punct-1.0-AMR

## Resumen

YellowMIST-Punct-1.0-AMR es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Su funcion es insertar los signos de puntuacion y las mayusculas en texto que carece de ellos, como la salida de sistemas de reconocimiento automatico del habla o mensajes de chat rapidos. Pertenece a la familia YellowMIST, que despliega un modelo pequeno por cada grupo de escritura o region; esta variante cubre las Americas en escritura latina, con 22 idiomas evaluados.

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-AMR`, un encoder de caracteres de 15 millones de parametros, al que se anaden dos cabezas ligeras: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que decide si el caracter va en mayuscula. Al operar a nivel de caracter, no depende de un tokenizador, de modo que grafias inusuales o la ausencia de marcas de tono no rompen el procesamiento.

Es relevante por su caracter on-device: con unos 15 millones de parametros y pesos en formato ONNX int8, esta pensado para ejecutarse en CPU sin GPU, lo que lo hace adecuado para integrarse en aplicaciones de transcripcion, asistentes de voz o procesamiento de texto en el dispositivo. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.023.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por fragmento (256 posiciones en la implementacion ONNX) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | 42 codigos ISO: agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15 millones de parametros con dos cabezas de clasificacion sobre la salida por posicion: una para el signo de puntuacion posterior al caracter (cinco clases: ninguno, punto, coma, interrogacion, exclamacion) y otra binaria para la mayuscula. La entrada incluye un token de idioma (`<|lang:xxx|>`) seguido de los caracteres, procesados con una mascara de atencion. El modelo trabaja con caracteres normalizados NFC y en minusculas.

El entrenamiento consistio en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraidos del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrean en proporcion al tamano de su corpus elevado a la potencia 0,3, lo que da mas peso a los idiomas con menos datos de los que les corresponderia por volumen bruto. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), y las comillas, parentesis y guiones se dejan intactos. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter segun el idioma.
- Truecasing: decide si cada caracter va en mayuscula, con gestion de mayusculas palabra a palabra en la libreria.
- Empleo de signos propios de cada escritura: danda (।) para hindi, ። y ፣ para amharico, ، y ؟ para escritura arabe, etc.
- Procesamiento a nivel de caracter: tolera grafias inusuales y ausencia de marcas de tono sin depender de tokenizador.
- Soporte multilingue para 42 codigos ISO de la region americana en escritura latina, con 22 idiomas evaluados.
- Ejecucion on-device en CPU mediante ONNX Runtime.
- Integracion con libreria `yellowmist` (Python, JavaScript y CLI) que selecciona automaticamente el modelo de region adecuado.
- No soporta tool calling, agentes ni vision; es un modelo especializado en clasificacion de tokens.

## Casos de uso

- Postprocesado de transcripcion automatica del habla: la salida de un ASR suele carecer de puntuacion y mayusculas; este modelo las restaura en fragmentos de hasta 255 caracteres, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de mensajes de chat: los mensajes rapidos suelen ir en minusculas y sin signos; el modelo los reescribe con puntuacion y mayusculas antes de almacenarlos o mostrarlos.
- Preprocesado para pipelines de NLP: textos sin puntuar complican la segmentacion en frases; este modelo permite dividir correctamente oraciones antes de tareas posteriores.
- Accesibilidad y lectura facil: convierte texto plano de baja calidad en texto puntuado para lectores con dificultades o sintesis de voz.
- Procesamiento en el dispositivo sin conexion: al ejecutarse en CPU con ONNX int8 y 15M de parametros, es apto para aplicaciones moviles o de escritorio que no pueden enviar datos a la nube.
- Tratamiento de lenguas minoritarias de America: cubre idiomas como nahuatl, quechua, guarani, aymara, mapudungun o toki pona, con signos propios, alli donde los modelos multilingues grandes no llegan.
- Limpieza de corpus para entrenamiento: restaurar puntuacion en textos web o transcripciones antes de usarlos como datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca vistos en entrenamiento. La entrada es el texto en minusculas y sin puntuacion; el modelo debe restaurar ambos. La F1 de puntuacion cuenta un signo como correcto solo si es el signo correcto en la posicion correcta.

- F1 media de puntuacion: 53,9 %
- F1 media de mayusculas: 68,1 %

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mas grande) en los idiomas comunes:

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| eng_Latn | 75,7 % | 48,2 % | 92,3 % | 74,8 % |

Resultados por idioma (F1 de puntuacion / F1 de mayusculas / numero de signos en test):

| Idioma | Puntuacion | Mayusculas | Signos en test |
|---|---|---|---|
| gcf_Latn | 34,1 % | 48,0 % | 2136 |
| quy_Latn | 53,1 % | 43,0 % | 1833 |
| gug_Latn | 25,5 % | 54,2 % | 1818 |
| eng_Latn | 72,3 % | 92,2 % | 1663 |
| hat_Latn | 46,8 % | 65,2 % | 1440 |
| pap_Latn | 59,4 % | 82,1 % | 1316 |
| kal_Latn | 65,9 % | 82,4 % | 859 |
| tok_Latn | 80,9 % | 84,5 % | 760 |
| tlh_Latn | 47,8 % | 94,4 % | 617 |
| tzh_Latn | 37,5 % | 46,4 % | 416 |
| arn_Latn | 44,3 % | 69,3 % | 408 |
| quz_Latn | 43,8 % | 44,0 % | 252 |
| yua_Latn | 61,4 % | 73,7 % | 192 |
| lfn_Latn | 82,6 % | 80,9 % | 142 |
| nah_Latn | 34,9 % | 66,7 % | 95 |
| srn_Latn | 25,2 % | 42,9 % | 92 |
| ayr_Latn | 53,0 % | 53,9 % | 66 |
| qup_Latn | 45,9 % | 81,2 % | 64 |
| guc_Latn | 39,3 % | 67,6 % | 28 |
| avk_Latn | 91,9 % | 95,0 % | 18 |
| jbo_Latn | 87,5 % | no disponible | 17 |
| atj_Latn | 53,3 % | 63,2 % | 9 |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo se ejecuta en CPU. Con ONNX int8 ocupa del orden de decenas de MB en memoria.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; podria ejecutarse en cualquier GPU, incluida una GTX 1050 o integrada.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), libreria `yellowmist` (Python, JavaScript o CLI), exportacion a ONNX desde PyTorch. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no se publican cifras concretas; al ser un encoder de 15M de parametros sobre fragmentos de 255 caracteres, la inferencia en CPU es de orden de milisegundos por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion eng | Licencia | Formato |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AMR | 15M | 255 caracteres | 75,7 % (F1) | Apache 2.0 | safetensors, ONNX int8 |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x) | 512 tokens | 48,2 % (F1, eng) | no disponible en la informacion | safetensors |
| Otros modelos de la familia YellowMIST (por region/escritura) | 15M | 255 caracteres | no disponible | Apache 2.0 | safetensors, ONNX int8 |

El modelo supera en F1 de puntuacion y mayusculas en ingles a un XLM-RoBERTa unas 18 veces mayor, con una fraccion del coste computacional, aunque la comparativa se limita a los idiomas comunes y a un conjunto de test reservado.

## Limitaciones y advertencias

- F1 media de puntuacion del 53,9 %: el rendimiento es muy variable por idioma, con valores bajos en gug (25,5 %), srn (25,2 %) y gcf (34,1 %), donde el modelo puede ser poco fiable.
- F1 media de mayusculas del 68,1 %: la restauracion de mayusculas es imperfecta, especialmente en idiomas con pocos datos.
- Los signos `;` y `:` se aprenden como comas, lo que puede alterar el significado en contextos donde la distincion es relevante.
- Las comillas, parentesis y guiones no se restauran; si el texto de entrada carece de ellos, la salida tampoco los tendra.
- Contexto limitado a 255 caracteres por fragmento: es necesario dividir textos largos en trozos por espacios, lo que puede romper la coherencia entre fragmentos.
- Riesgo de alucinacion de puntuacion: al predecir por posicion, puede insertar signos donde no corresponden en textos atipicos.
- Sesgos derivados del corpus YellowMIST (documentos web): el rendimiento puede degradarse en dominios alejados del texto web.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la informacion disponible.
- No es un modelo generativo: no produce texto nuevo, solo clasifica tokens; no sirve para tareas de generacion, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AMR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio de la libreria: https://github.com/Olaverse-Labs/yellowmist
