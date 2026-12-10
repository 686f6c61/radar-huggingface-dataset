# olaverse/YellowMIST-Punct-1.0-AP

## Resumen

YellowMIST-Punct-1.0-AP es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Su funcion es tomar texto que carece de puntuacion y mayusculas, como la salida de un sistema de reconocimiento de voz o mensajes de chat escritos rapidamente, y devolverle los signos y las mayusculas correspondientes. Emplea los signos propios de cada idioma, como el danda para el hindi o los signos etiopes para el amharico. Es un modelo diminuto pensado para ejecucion en dispositivo (on-device), con una variante por grupo de escritura o region; esta version cubre la region de Asia-Pacifico en escritura latina, con 85 idiomas evaluados.

El modelo se construye sobre olaverse/YellowMIST-Encoder-15M-AP, un codificador de caracteres de 15 millones de parametros, al que se anaden dos cabezas pequenas: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter es mayuscula. Al operar a nivel de caracter, no depende de un tokenizador y resiste grafias inusuales o marcas tonales ausentes.

Es relevante porque demuestra que un modelo de 15M de parametros puede superar en esta tarea a un XLM-RoBERTa unas 18 veces mayor en varios idiomas, lo que lo hace atractivo para despliegues con recursos muy limitados. El repositorio indica que el modelo se ha trasladado a olaverse/YellowMIST-Punct-1.0, carpeta AP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de caracteres (character-level encoder) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.006.935 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 85 idiomas de Asia-Pacifico en escritura latina (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un codificador a nivel de caracter de 15M de parametros (YellowMIST-Encoder-15M-AP) y anade dos cabezas de clasificacion: una para el signo de puntuacion que sigue a cada caracter y otra para la capitalizacion. Al procesar caracteres en lugar de tokens, evita problemas de tokenizacion con grafias poco frecuentes y marcas diacriticas ausentes. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de indicar que se evalua sobre documentos web retenidos del corpus YellowMIST nunca usados en entrenamiento. No se menciona el uso de RLHF o DPO, lo que es coherente con una tarea de etiquetado supervisado a nivel de caracter.

La innovacion principal es la eficiencia: un modelo unas 18 veces menor que XLM-RoBERTa logra mejores resultados de puntuacion en varios idiomas, lo que lo hace apto para ejecucion en dispositivo. La evaluacion se realiza sobre texto en minusculas y sin puntuacion, midiendo la capacidad de restaurar ambos elementos simultaneamente.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter segun el idioma.
- Restauracion de mayusculas (truecasing): decide si cada caracter debe ser mayuscula.
- Soporte de signos propios de cada idioma, como el danda para el hindi o los signos etiopes para el amharico.
- Procesamiento a nivel de caracter, robusto ante grafias inusuales y marcas tonales ausentes.
- Multilingue: 85 idiomas de Asia-Pacifico en escritura latina.
- Ejecucion en dispositivo (on-device) gracias a su tamano reducido.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de clasificacion de tokens, no generativo.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Postprocesado de reconocimiento de voz: tras la transcripcion, el modelo inserta puntuacion y mayusculas para mejorar la legibilidad de subtitulos y transcripciones en tiempo real, aprovechando su baja latencia y tamano.
- Normalizacion de mensajes de chat: convierte mensajes rapidos sin mayusculas ni puntuacion en texto formal, util en plataformas de mensajeria y atencion al cliente.
- Preparacion de corpus para NLP: restaura la puntuacion en textos extraidos de redes sociales o foros antes de alimentar pipelines de analisis, lo que mejora el rendimiento de modelos posteriores.
- Accesibilidad: mejora la salida de lectores de pantalla y sistemas de dictado al anadir pausas y mayusculas que facilitan la comprension.
- Edicion y correccion automatica: integrado en correctores ortograficos o editores de texto para sugerir puntuacion y capitalizacion en idiomas de Asia-Pacifico.
- Procesamiento en dispositivos de bajos recursos: al ser un modelo de 15M de parametros, puede ejecutarse en moviles o dispositivos embebidos sin conexion, ideal para aplicaciones de notas de voz o asistentes locales.
- Enriquecimiento de datos para traduccion automatica: restaurar puntuacion en el texto de origen mejora la calidad de la traduccion en idiomas con escritura latina de la region.

## Benchmarks y rendimiento

La model card proporciona resultados sobre documentos web retenidos del corpus YellowMIST. La metrica de F1 de puntuacion solo cuenta un signo como correcto si es el signo adecuado en la posicion adecuada.

- F1 medio de puntuacion: 53,3 %
- F1 medio de mayusculas: 64,5 %

Comparacion con 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase (XLM-RoBERTa, aproximadamente 18 veces mayor) en los idiomas que ambos cubren:

| Idioma | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas |
|---|---|---|---|---|
| eng_Latn | 74,3 % | 48,2 % | 91,8 % | 74,8 % |
| ind_Latn | 48,8 % | 48,2 % | 68,8 % | 60,9 % |

La model card incluye ademas una tabla con resultados por idioma para los 85 idiomas evaluados, con valores de F1 de puntuacion y mayusculas y el numero de signos en el conjunto de prueba. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (15M de parametros, aproximadamente 60 MB en fp32); en cuantizacion int8 o inferior, decenas de MB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para alto rendimiento, cualquier GPU moderna (RTX 4090, A100, H100) es mas que suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y embebidos.
- Opciones de despliegue: PyTorch, ONNX Runtime, y la libreria yellowmist del autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por su tamano se espera muy baja latencia y alto throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AP | 15M | no disponible | 74,3 % | Apache 2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base) | no disponible | 48,2 % | no disponible | Hugging Face |
| Otros modelos de restauracion de puntuacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo XLM-RoBERTa citado en la model card, que es el unico con datos de rendimiento proporcionados. No se dispone de informacion sobre otras alternativas comparables en la informacion suministrada.

## Limitaciones y advertencias

- El rendimiento varia mucho segun el idioma: el F1 de puntuacion va del 22,2 % (mal_Latn) al 96,8 % (zha_Latn), y el de mayusculas del 21,3 % (uig_Latn) al 94,9 % (uzn_Latn). En varios idiomas el modelo es inferior a XLM-RoBERTa.
- El modelo solo cubre escritura latina de la region de Asia-Pacifico; no maneja otras escrituras ni regiones.
- Es un modelo de clasificacion de tokens, no generativo: no produce texto libre ni razona, por lo que no sirve para tareas conversacionales.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero puede insertar puntuacion incorrecta o capitalizacion erronea, especialmente en idiomas con pocos datos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento (corpus YellowMIST) para cumplir con posibles restricciones.
- El repositorio indica que el modelo se ha trasladado a olaverse/YellowMIST-Punct-1.0; esta version se mantiene por compatibilidad con versiones antiguas de la libreria yellowmist.
- No se especifican sesgos conocidos ni limitaciones de contexto mas alla de las derivadas de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AP
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta AP en el repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AP
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
