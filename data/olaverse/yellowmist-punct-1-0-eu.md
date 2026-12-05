# olaverse/YellowMIST-Punct-1.0-EU

## Resumen

YellowMIST-Punct-1.0-EU es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Su funcion es tomar texto que carece de puntuacion y mayusculas, como la salida de un sistema de reconocimiento automatico del habla o mensajes rapidos de chat, y devolverle los signos y las capitalizaciones correctas. Es un modelo diminuto disenado para ejecucion en dispositivo (on-device), con una variante por grupo de escritura o region; esta version concreta cubre Europa en escritura latina y ha sido evaluada en 114 idiomas.

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-EU`, un encoder de caracteres de aproximadamente 15 millones de parametros, al que se anaden dos cabezas pequenas: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter es mayuscula. Al operar a nivel de caracter, no depende de un tokenizador, de modo que grafias inusuales o la ausencia de marcas diacriticas no rompen el procesamiento.

Su relevancia radica en que ofrece una alternativa muy ligera (14.990.615 parametros, repositorio de 0,2 GB) a modelos multilingues mucho mayores para una tarea concreta y frecuente en pipelines de voz y normalizacion de texto, con licencia Apache 2.0 y soporte de exportacion a ONNX y safetensors para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 14.990.615 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; cuantizacion no documentada) |
| Idiomas soportados | 114 idiomas de escritura latina (Europa); incluye spa, por, fra, deu, ita, eng, nld, pol, ron, tur, cat, glg, eus, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parametros (`YellowMIST-Encoder-15M-EU`) y anade dos cabezas de clasificacion a nivel de caracter: una para el signo de puntuacion que sigue a cada caracter y otra para la capitalizacion. El procesamiento a nivel de caracter evita la dependencia de un tokenizador y hace que el modelo sea robusto ante grafias no estandar o marcas diacriticas ausentes. Esta version es un finetune del encoder base y esta especializada en el grupo de escritura latina de Europa.

La model card indica que la evaluacion se realizo sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento, con la entrada en minusculas y sin puntuacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter segun corresponda.
- Truecasing: determina que caracteres deben ir en mayuscula.
- Procesamiento a nivel de caracter, sin tokenizador, lo que tolera grafias irregulares y diacriticos ausentes.
- Cobertura multilingue de 114 idiomas de escritura latina de Europa.
- Uso de signos propios de cada idioma dentro de su grupo de escritura (la model card menciona danda, signos etiopes y arabes en otras variantes del modelo; esta version se centra en latin).
- Ejecucion en dispositivo (on-device) por su tamano reducido.
- Exportacion a ONNX para inferencia optimizada.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento; es un modelo de clasificacion de tokens, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que devuelve texto sin puntuar, el modelo restaura puntos, comas y mayusculas para hacer la transcripcion legible, con un coste computacional minimo.
- Normalizacion de mensajes de chat: en aplicaciones de mensajeria donde los usuarios escriben sin mayusculas ni puntuacion, el modelo puede reformatear el texto antes de mostrarlo o archivarlo.
- Subtitulado automatico: en pipelines de generacion de subtitulos a partir de audio, restaura la puntuacion para cumplir requisitos de legibilidad y segmentacion.
- Preprocesado para traduccion automatica: muchos sistemas de traduccion rinden mejor con puntuacion y mayusculas correctas; este modelo puede actuar como etapa previa ligera.
- Indexacion y busqueda de texto: al restaurar puntuacion y mayusculas se mejora la segmentacion en frases y la calidad de indices sobre corpus sin formato.
- Despliegue en dispositivos con recursos limitados: por su tamano (15M de parametros) y su exportacion a ONNX, puede ejecutarse en moviles, navegadores o dispositivos embebidos sin GPU dedicada.
- Limpieza de corpus multilingues: para proyectos que manejan textos europeos en escritura latina y necesitan una capa de normalizacion uniforme antes de analisis posteriores.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (entrada en minusculas y sin puntuacion). La F1 de puntuacion solo cuenta un signo como correcto si es el signo correcto en la posicion correcta.

| Metrica | Valor |
|---|---|
| F1 medio de puntuacion | 58,3% |
| F1 medio de mayusculas | 73,0% |

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mayor) en idiomas cubiertos por ambos:

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| deu_Latn | 90,0% | 93,3% | 97,1% | 98,5% |
| ekk_Latn | 70,7% | 71,7% | 70,8% | 70,2% |
| eng_Latn | 70,2% | 48,2% | 91,5% | 74,8% |
| fin_Latn | 81,0% | 84,5% | 86,8% | 92,0% |
| fra_Latn | 61,6% | 57,6% | 84,0% | 77,4% |
| hrv_Latn | 67,1% | 65,9% | 76,0% | 76,1% |
| hun_Latn | 87,7% | 90,9% | 94,2% | 96,7% |
| isl_Latn | 91,6% | 51,3% | 94,1% | 67,9% |
| ita_Latn | 80,9% | 78,7% | 94,0% | 91,8% |
| lit_Latn | 77,7% | 83,7% | 89,1% | 92,9% |
| lvs_Latn | 68,2% | 74,5% | 68,2% | 75,7% |
| nld_Latn | 52,3% | 59,2% | 70,0% | 79,4% |
| pol_Latn | 75,3% | 80,3% | 79,7% | 87,1% |
| por_Latn | 59,2% | 60,1% | 75,3% | 71,0% |
| ron_Latn | 75,1% | 77,4% | 82,8% | 90,0% |
| spa_Latn | 66,4% | 67,7% | 85,0% | 86,9% |
| tur_Latn | 63,4% | 60,1% | 83,5% | 75,6% |

En el conjunto completo de 114 idiomas, los resultados son muy dispares: algunos idiomas con pocos datos alcanzan valores muy bajos (por ejemplo `eml_Latn` con 4,6% de F1 en puntuacion o `glv_Latn` con 15,3%), mientras que otros superan el 90% (por ejemplo `tuk_Latn` con 79,2% en puntuacion y 87,1% en mayusculas, o `ltz_Latn` con 92,9% en mayusculas).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 15M de parametros, el modelo ocupa decenas de megabytes en precision FP32 (aproximadamente 60 MB) y menos en FP16 o cuantizado.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) lo ejecutaria con holgura.
- Cabe en GPU consumer: si, y tambien en CPU, moviles y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (por la exportacion ONNX incluida), y pipelines de token-classification de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion (F1 medio) | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-EU | 14,99M | no disponible | 58,3% | Apache 2.0 | Encoder de caracteres, on-device, 114 idiomas latinos |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base, ~18x mayor) | no disponible | no disponible (comparativa por idioma en tabla anterior) | no disponible | XLM-RoBERTa multilingue |
| Otros modelos de restauracion de puntuacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible en la model card se limita a XLM-RoBERTa; no se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Rendimiento muy desigual entre idiomas: en varios idiomas con pocos datos la F1 de puntuacion cae por debajo del 20%, por lo que no es fiable para todos los idiomas de la lista.
- Solo cubre escritura latina de Europa; no esta pensado para otras escrituras o regiones (existen otras variantes del modelo para esos casos).
- Riesgo de insercion incorrecta de signos o mayusculas en textos con estructura atipica, listas, codigo o abreviaturas.
- Es un modelo de clasificacion de tokens, no generativo: no razona, no responde preguntas ni mantiene conversaciones.
- No se documentan sesgos especificos, pero al entrenarse sobre documentos web puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento si se redistribuye.
- No se dispone de informacion sobre longitud de contexto, cuantizacion ni latencia, lo que limita la planificacion de produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-EU
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
