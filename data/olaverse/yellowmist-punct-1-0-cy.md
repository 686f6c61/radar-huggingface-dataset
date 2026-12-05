# olaverse/YellowMIST-Punct-1.0-CY

## Resumen

YellowMIST-Punct-1.0-CY es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Su tarea consiste en recibir texto sin puntuacion y en minusculas —tipico de salidas de reconocimiento automatico del habla o de mensajes rapidos de chat— y devolver ese texto con los signos de puntuacion y las mayusculas correspondientes. Es un modelo diminuto pensado para ejecutarse en dispositivo (on-device), y esta especializado en el grupo de lenguas de escritura cirilica: 42 idiomas probados.

La relevancia del modelo esta en su tamano: 15.003.415 parametros totales, un repositorio de 0,4 GB y una variante int8 en ONNX que lo hacen apto para ejecucion en CPU sin GPU. Se construye sobre el encoder de caracteres olaverse/YellowMIST-Encoder-15M-CY y anade dos cabezas pequenas: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que decide si el caracter va en mayuscula. Al operar a nivel de caracter, no depende de un tokenizador y tolera grafias inusuales o marcas ausentes.

El modelo forma parte de una familia de variantes, una por script o grupo regional, y esta concretamente cubre las lenguas cirilicas. Su licencia Apache 2.0 permite uso comercial. Esta disenado para integrarse mediante la libreria yellowmist (Python, JavaScript y CLI), que descarga el modelo bajo demanda y lo ejecuta con ONNX Runtime en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.003.415 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza de entrenamiento (segmentos de hasta 256 caracteres) |
| Tipos de cuantizacion | int8 (variante model.int8.onnx); no se detallan otras |
| Idiomas soportados | 42 lenguas de escritura cirilica (abk, abq, ady, agx, alt, ava, azj, bak, bel, bul, bxr, che, chu, chv, crh, dar, gag, inh, kaa, kaz, kbd, khk, kir, kjh, koi, kpv, krc, kum, lbe, lez, mdf, mhr, mkd, mrj, myv, nog, orv, oss, rmy, ron, rue, rus, sah, srp, tab, tat, tgk, tuk, tyv, udm, uig, ukr, uzn, xal, yrk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.int8.onnx), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parametros (base olaverse/YellowMIST-Encoder-15M-CY) con dos cabezas de clasificacion: una predice la marca de puntuacion posterior a cada caracter entre cinco clases (ninguna, punto, coma, interrogacion, exclamacion) y otra determina si el caracter es mayuscula. Al trabajar a nivel de caracter, evita el tokenizador y es robusto frente a grafias poco frecuentes o diacriticos ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrean en proporcion al tamano de su corpus elevado a la potencia 0,3, lo que equilibra la representacion de lenguas con pocos datos. El modelo aprende a tratar `;` y `:` como comas (salvo el signo de interrogacion griego), mientras que comillas, parentesis y guiones se dejan tal cual. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter segun la lengua.
- Truecasing: decide que caracteres van en mayuscula cuando el script las distingue.
- Soporte multilingue para 42 lenguas de escritura cirilica, con marcas propias de cada idioma.
- Ejecucion on-device en CPU mediante ONNX Runtime (variante int8).
- Integracion mediante libreria yellowmist (Python, JavaScript y CLI) que selecciona automaticamente la region correcta por idioma.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificacion de tokens, no generativo.
- No tiene vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Postprocesado de reconocimiento automatico del habla (ASR): tomar la transcripcion en minusculas y sin puntuacion y devolverla con comas, puntos y mayusculas, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de mensajes de chat: restaurar puntuacion y mayusculas en mensajes rapidos escritos sin ellas antes de almacenarlos o mostrarlos en una interfaz.
- Preprocesado para TTS: un texto bien puntuado mejora la prosodia de la sintesis de voz; el modelo aporta las pausas y el enfasis que el texto original no tenia.
- Limpieza de corpus para NLP: normalizar grandes volumenes de texto cirilico sin puntuar antes de alimentar pipelines de analisis, traduccion o indexacion.
- Herramientas de accesibilidad: mejorar la legibilidad de transcripciones para lectores de pantalla o usuarios con dificultades de lectura.
- Integracion en editores y correctores: sugerir puntuacion y mayusculas en linea mientras el usuario escribe, con inferencia en CPU y baja latencia.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 15M de parametros y 0,4 GB, puede ejecutarse en moviles, navegadores o equipos sin GPU mediante ONNX Runtime.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minusculas y sin puntuacion; el modelo debe restaurar ambas. La F1 de puntuacion cuenta una marca como correcta solo si es la marca correcta en la posicion correcta.

- F1 medio de puntuacion: 67,0 %
- F1 medio de mayusculas: 76,1 %

Comparativa con XLM-RoBERTa (1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase), aproximadamente 18 veces mayor, en las lenguas que ambos cubren:

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| bul_Cyrl | 80,7 % | 73,4 % | 72,7 % | 67,2 % |
| kaz_Cyrl | 85,0 % | 74,1 % | 73,7 % | 69,3 % |
| kir_Cyrl | 74,0 % | 67,1 % | 87,1 % | 80,3 % |
| mkd_Cyrl | 73,1 % | 67,5 % | 70,1 % | 74,6 % |
| rus_Cyrl | 86,2 % | 84,1 % | 89,7 % | 89,7 % |
| srp_Cyrl | 63,4 % | 63,5 % | 82,3 % | 82,4 % |
| ukr_Cyrl | 81,5 % | 81,1 % | 88,9 % | 85,1 % |

Resultados por lengua (extracto de la tabla completa publicada):

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| rus_Cyrl | 87,9 % | 91,5 % | 818 |
| kaz_Cyrl | 83,7 % | 80,7 % | 1585 |
| ukr_Cyrl | 81,8 % | 87,6 % | 1133 |
| bel_Cyrl | 79,1 % | 80,2 % | 1457 |
| bul_Cyrl | 76,3 % | 56,9 % | 1576 |
| srp_Cyrl | 68,2 % | 83,9 % | 1535 |
| mkd_Cyrl | 68,0 % | 72,5 % | 972 |
| chu_Cyrl | 9,1 % | 29,1 % | 75 |
| kjh_Cyrl | 44,9 % | 8,4 % | 654 |
| udm_Cyrl | 51,6 % | 38,4 % | 2489 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la variante int8 en ONNX esta pensada para CPU. El modelo completo ocupa 0,4 GB en disco.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime sirve, pero no es necesario.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en moviles y navegadores.
- Opciones de despliegue: ONNX Runtime (recomendado, con model.int8.onnx), libreria yellowmist (Python, JavaScript y CLI), y pesos PyTorch/safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-CY | 15M | 256 caracteres por pieza | 67,0 % | Apache 2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~18 veces mayor (aprox. 270M) | no disponible | no disponible (resultados por lengua en la tabla anterior) | no disponible | Hugging Face |
| Otras variantes YellowMIST por script | 15M (misma base) | 256 caracteres por pieza | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo cubre lenguas de escritura cirilica; no es un modelo multilingue general.
- El contexto de entrenamiento es de 256 caracteres por pieza, lo que limita la coherencia en textos muy largos si se procesan de una vez.
- Rendimiento muy desigual entre lenguas: desde 87,9 % de F1 en ruso hasta 9,1 % en eslavo eclesiastico (chu_Cyrl) o 8,4 % de F1 de mayusculas en kjh_Cyrl, por escasez de datos.
- `;` y `:` se aprenden como comas, lo que puede ser incorrecto en contextos que requieran esos signos.
- Comillas, parentesis y guiones se dejan tal cual; no se restauran.
- Riesgo de alucinacion bajo en sentido generativo (no genera texto libre), pero puede insertar marcas erroneas en posiciones ambiguas.
- No se han documentado sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus YellowMIST para usos sensibles.
- No apto para tareas generativas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-CY
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
