# olaverse/YellowMIST-Punct-1.0-ESA

## Resumen

YellowMIST-Punct-1.0-ESA es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Resuelve un problema muy concreto: texto que llega sin puntuacion ni mayusculas, tipicamente salida de sistemas de reconocimiento automatico del habla (ASR) o mensajes rapidos de chat, y devuelve los signos y las mayusculas que corresponden. Esta especializado en 30 lenguas de Africa Central, Oriental y Meridional escritas en alfabeto latino, entre ellas suajili, kinyarwanda, zulu, xhosa, somali y afrikaans.

Tecnicamente es un modelo diminuto de 15.021.015 parametros, construido sobre el encoder de caracteres olaverse/YellowMIST-Encoder-15M-ESA y equipado con dos cabezas ligeras: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que decide si el caracter va en mayuscula. Al trabajar a nivel de caracter, no depende de un tokenizador y tolera grafias irregulares o marcas tonales ausentes.

Su relevancia actual esta en el despliegue on-device: con licencia Apache 2.0, pesos en safetensors y ONNX (incluida una version int8), y un tamano de repositorio de 0,4 GB, puede ejecutarse en CPU con ONNX Runtime sin GPU. A pesar de su tamano, la model card reporta que supera a un XLM-RoBERTa unas 18 veces mayor en las lenguas que ambos cubren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.021.015 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 255 caracteres por fragmento (entrenado con piezas de hasta 256 caracteres) |
| Tipos de cuantizacion | int8 (model.int8.onnx); pesos completos en safetensors |
| Idiomas soportados | 30 lenguas latinas de Africa Central, Oriental y Meridional (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye int8) |

## Arquitectura y entrenamiento

El modelo parte del encoder de caracteres YellowMIST-Encoder-15M-ESA, de unos 15 millones de parametros, y anade dos cabezas pequenas sobre la representacion de cada caracter: una de clasificacion del signo de puntuacion posterior (cinco clases: ninguno, punto, coma, interrogacion, exclamacion) y otra binaria de capitalizacion. Al procesar caracteres en lugar de subpalabras, evita los fallos de tokenizacion en lenguas con ortografias poco normalizadas y no requiere un vocabulario especifico por idioma.

El entrenamiento consistio en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraidos del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuacion eliminada y el texto en minusculas como entrada. Las lenguas se muestrearon en proporcion al tamano de su corpus elevado a la potencia 0,3, lo que equilibra la representacion de las lenguas con menos datos. El modelo aprende a tratar `;` y `:` como comas (salvo el signo de interrogacion griego), mientras que comillas, parentesis y guiones se dejan intactos. La model card no menciona fases de RLHF ni DPO, algo coherente con una tarea de etiquetado supervisado a nivel de caracter.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion en el lugar correcto de un texto sin signos.
- Truecasing: decide que caracteres van en mayuscula, incluida la capitalizacion inicial de frase y de nombres propios.
- Soporte multilingue de 30 lenguas latinas de Africa Central, Oriental y Meridional, con un unico modelo por grupo regional.
- Empleo de los signos propios de cada lengua cuando el sistema de escritura lo requiere (la model card menciona danda para hindi, ። y ፣ para amharico, ، y ؟ para arabe, aunque esta variante ESA cubre solo alfabeto latino).
- Procesamiento a nivel de caracter: robusto ante grafias irregulares y marcas tonales ausentes.
- Inferencia on-device en CPU mediante ONNX Runtime, con variante int8.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que devuelve texto en minusculas y sin signos, el modelo restaura puntuacion y mayusculas antes de mostrar la transcripcion al usuario, mejorando la legibilidad en suajili, zulu o somali.
- Normalizacion de mensajes de chat y SMS: los mensajes rapidos suelen carecer de puntuacion; el modelo los reescribe con signos y mayusculas para su presentacion en interfaces o su archivado.
- Preprocesado para pipelines de traduccion automatica: muchos sistemas de traduccion rinden mejor con texto puntuado y capitalizado; este modelo actua como paso previo ligero en CPU sin anadir latencia significativa.
- Preparacion de corpus para TTS: un sintetizador de voz necesita frases delimitadas y mayusculas para una prosodia correcta; el modelo segmenta y capitaliza el texto de entrada.
- Indexacion y busqueda de texto: restaurar la puntuacion antes de la segmentacion en frases mejora la calidad de indices y de la recuperacion en motores de busqueda para lenguas africanas.
- Analitica de conversaciones: en el procesado de transcripciones de call centers o de reuniones en lenguas como kinyarwanda o xhosa, el modelo normaliza el texto antes de aplicar analisis de sentimiento o extraccion de temas.
- Despliegue en dispositivos de bajos recursos: al ejecutarse en CPU con un modelo int8 de unos 15 millones de parametros, encaja en aplicaciones moviles o de escritorio sin GPU, por ejemplo en herramientas de accesibilidad o de dictado offline.

## Benchmarks y rendimiento

La model card reporta resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minusculas y sin puntuacion, y el modelo debe restaurar ambos. La F1 de puntuacion solo cuenta un signo como correcto si es el signo adecuado en la posicion adecuada.

| Metrica | Resultado |
|---|---|
| F1 media de puntuacion | 54,2 % |
| F1 media de mayusculas | 71,0 % |

Comparativa con 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase (XLM-RoBERTa, unas 18 veces mayor), en las lenguas que ambos cubren:

| Lengua | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| afr_Latn | 76,5 % | 65,4 % | 90,9 % | 85,3 % |
| eng_Latn | 74,9 % | 48,2 % | 91,4 % | 74,8 % |
| kin_Latn | 60,5 % | 44,0 % | 88,4 % | 78,8 % |
| som_Latn | 70,4 % | 53,9 % | 81,5 % | 79,0 % |
| swh_Latn | 61,5 % | 55,3 % | 81,8 % | 75,6 % |

Resultados por lengua (extracto de la tabla completa de la model card):

| Lengua | F1 puntuacion | F1 mayusculas | Signos en test |
|---|---|---|---|
| afr_Latn | 76,7 % | 91,9 % | 1698 |
| eng_Latn | 72,3 % | 91,7 % | 1663 |
| nya_Latn | 48,4 % | 84,3 % | 1422 |
| plt_Latn | 66,4 % | 79,9 % | 1410 |
| sot_Latn | 55,2 % | 77,1 % | 1394 |
| lin_Latn | 46,3 % | 79,5 % | 1344 |
| kin_Latn | 62,2 % | 89,7 % | 1325 |
| lug_Latn | 57,8 % | 85,4 % | 1256 |
| xho_Latn | 53,3 % | 66,3 % | 1215 |
| swh_Latn | 63,7 % | 84,1 % | 1188 |
| gaz_Latn | 72,2 % | 88,5 % | 1166 |
| zul_Latn | 52,2 % | 69,8 % | 1159 |
| tso_Latn | 48,6 % | 70,1 % | 1070 |
| sna_Latn | 58,2 % | 85,1 % | 1046 |
| som_Latn | 70,9 % | 81,9 % | 1026 |
| run_Latn | 52,0 % | 78,0 % | 1005 |
| nso_Latn | 53,9 % | 30,1 % | 1002 |
| tsn_Latn | 61,2 % | 66,0 % | 768 |
| luo_Latn | 26,8 % | 48,2 % | 728 |
| crs_Latn | 44,9 % | 71,5 % | 551 |
| dik_Latn | 52,6 % | 49,8 % | 496 |
| ven_Latn | 65,7 % | 53,8 % | 480 |
| nbl_Latn | 59,3 % | 62,6 % | 415 |
| ssw_Latn | 71,2 % | 61,1 % | 392 |
| nde_Latn | 52,4 % | 80,0 % | 247 |
| mfe_Latn | 40,5 % | 66,1 % | 233 |
| rcf_Latn | 20,5 % | 43,1 % | 168 |
| dov_Latn | 38,5 % | 57,0 % | 104 |
| nyn_Latn | 30,8 % | 72,7 % | 45 |
| ndc_Latn | 52,5 % | 64,0 % | 42 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 de 15 millones de parametros ocupa del orden de decenas de megabytes en memoria, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente; en caso de usar GPU, una RTX 4090 o una A100 estarian sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con model.int8.onnx), libreria yellowmist (Python, npm o CLI) que descarga el modelo y selecciona la region adecuada, o carga directa de safetensors con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 15 millones de parametros sobre fragmentos de hasta 255 caracteres, se espera una latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (medias o por lengua) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ESA | 15,0 M | 255 caracteres por fragmento | 54,2 % de media; hasta 76,7 % en afr_Latn | Apache 2.0 | Hugging Face, ONNX y safetensors |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | no disponible (XLM-RoBERTa, unas 18 veces mayor) | no disponible | 65,4 % en afr_Latn, 48,2 % en eng_Latn, 44,0 % en kin_Latn, 53,9 % en som_Latn, 55,3 % en swh_Latn | no disponible | Hugging Face |
| YellowMIST-Encoder-15M-ESA (modelo base) | 15,0 M | no disponible | no aplica (encoder sin cabezas de puntuacion) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La F1 media de puntuacion es del 54,2 %, con lenguas claramente por debajo de la media (luo_Latn 26,8 %, rcf_Latn 20,5 %, nyn_Latn 30,8 %, dov_Latn 38,5 %), lo que desaconseja su uso en esos idiomas sin revision humana.
- La F1 de mayusculas en nso_Latn es solo del 30,1 %, muy inferior al resto; conviene validar ese idioma antes de produccion.
- El contexto se limita a fragmentos de hasta 255 caracteres; textos mas largos deben dividirse, lo que puede introducir errores en los limites de frase.
- Solo cubre alfabeto latino y 30 lenguas africanas; no soporta arabe, amharico, hindi ni otras escrituras mencionadas en la descripcion general del proyecto.
- Aprende `;` y `:` como comas, por lo que pierde la distincion de esos signos en la salida.
- Comillas, parentesis y guiones se dejan intactos: si la entrada carece de ellos, no se anaden.
- Riesgo de insercion erronea de signos o mayusculas en dominios alejados del corpus web de entrenamiento (por ejemplo, texto tecnico o juridico).
- No es un modelo generativo: no corrige ortografia, no reformula y no responde preguntas; solo etiqueta signos y mayusculas.
- Licencia Apache 2.0, que permite uso comercial; aun asi, conviene revisar las condiciones del corpus de entrenamiento si se redistribuye el modelo.
- El repositorio indica que el modelo se ha trasladado a olaverse/YellowMIST-Punct-1.0 (carpeta ESA); este repositorio se mantiene por compatibilidad con versiones antiguas de la libreria yellowmist.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ESA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta ESA del repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/ESA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
