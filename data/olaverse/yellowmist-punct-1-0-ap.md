# olaverse/YellowMIST-Punct-1.0-AP

## Resumen

YellowMIST-Punct-1.0-AP es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Toma texto sin puntuacion ni mayusculas, como la salida tipica de un sistema de reconocimiento automatico del habla o un mensaje de chat rapido, y devuelve la puntuacion y las capitalizaciones originales. Esta version concreta cubre el grupo Asia-Pacifico en escritura latina, con 85 idiomas evaluados, e incluye los signos propios de cada lengua (por ejemplo, el danda para hindi o los signos etiopes para amharico).

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-AP`, un encoder de caracteres de 15 millones de parametros, al que se anaden dos cabezas de clasificacion de tokens: una predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra determina si el caracter es mayuscula. Al operar a nivel de caracter, evita los problemas de tokenizacion con ortografias inusuales o marcas diacriticas ausentes.

Su relevancia actual radica en que es un modelo diminuto (15M de parametros, unos 0,4 GB de repo) pensado para ejecucion en dispositivo (on-device), lo que lo hace viable en entornos con recursos limitados donde un modelo multilingue grande como XLM-RoBERTa resultaria prohibitivo. A pesar de su tamano, supera a un XLM-RoBERTa aproximadamente 18 veces mayor en varias lenguas del conjunto evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.006.935 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con piezas de hasta 256 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 85 lenguas de Asia-Pacifico en escritura latina (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch, onnx |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-AP, un encoder de caracteres de 15 millones de parametros. Sobre la representacion de cada caracter se aplican dos cabezas de clasificacion: una que asigna a cada posicion una etiqueta de puntuacion (ninguna, punto, coma, interrogacion, exclamacion) y otra que decide si el caracter debe ir en mayuscula. El procesamiento a nivel de caracter elimina la dependencia de un tokenizador y hace que el modelo sea robusto ante grafias irregulares y diacriticos ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres procedentes del corpus YellowMIST (aproximadamente 11 millones de caracteres por lengua), a los que se les habia eliminado la puntuacion y las mayusculas. El modelo debe restaurar ambas. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni la composicion exacta del dataset mas alla del corpus citado.

## Capacidades

- Restauracion de puntuacion: inserta el signo adecuado tras cada caracter (punto, coma, interrogacion, exclamacion) en 85 lenguas de Asia-Pacifico en escritura latina.
- Truecasing: determina que caracteres deben ir en mayuscula.
- Soporte de signos propios de cada lengua (danda para hindi, signos etiopes para amharico, signos de escritura arabe, etc., segun la model card).
- Procesamiento a nivel de caracter, robusto ante ortografias inusuales y marcas de tono ausentes.
- Orientado a ejecucion en dispositivo (on-device) por su tamano reducido.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que entrega texto en minusculas y sin puntuacion, el modelo inserta puntos, comas e interrogaciones y restaura mayusculas, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de mensajes de chat: convierte mensajes rapidos sin mayusculas ni signos en texto legible antes de archivarlos o mostrarlos en un panel de atencion al cliente.
- Preprocesado para pipelines de NLP: antes de tareas posteriores (traduccion, analisis de sentimiento) se restaura la puntuacion para que los modelos consumidores dispongan de segmentacion de frases correcta.
- Generacion de subtitulos en dispositivos de borde: al caber en hardware modesto, puede ejecutarse localmente en un dispositivo de captura de audio sin enviar datos a la nube.
- Limpieza de corpus multilingues: se aplica sobre textos de 85 lenguas del Pacifico asiatico para recuperar formato antes de indexarlos o publicarlos.
- Herramienta de accesibilidad: restaura la puntuacion en la salida de sistemas de dictado para usuarios con discapacidad, facilitando la lectura del texto generado.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (nunca usados en entrenamiento). La entrada es el texto en minusculas y sin puntuacion; el modelo debe restaurar ambos. La F1 de puntuacion solo cuenta un signo como correcto si es el signo correcto en la posicion correcta.

- F1 media de puntuacion: 53,3 %
- F1 media de mayusculas: 64,5 %

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mayor) en las lenguas que ambos cubren:

| Lengua | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| eng_Latn | 74,3 % | 48,2 % | 91,8 % | 74,8 % |
| ind_Latn | 48,8 % | 48,2 % | 68,8 % | 60,9 % |

Resultados por lengua (seleccion de las lenguas con mas marcas en test):

| Lengua | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| uzn_Latn | 88,6 % | 94,9 % | 1663 |
| jpn_Latn | 81,3 % | 93,3 % | 1696 |
| nrm_Latn | 81,5 % | 77,0 % | 1066 |
| tam_Latn | 79,6 % | 85,4 % | 1614 |
| zsm_Latn | 75,8 % | 85,0 % | 1177 |
| ctd_Latn | 75,4 % | 84,0 % | 1378 |
| iba_Latn | 74,9 % | 88,1 % | 1030 |
| eng_Latn | 71,4 % | 91,6 % | 1663 |
| fil_Latn | 70,8 % | 84,9 % | 1213 |
| ban_Latn | 62,7 % | 83,0 % | 1804 |
| vie_Latn | 59,0 % | 86,2 % | 1641 |
| ind_Latn | 41,6 % | 63,6 % | 1301 |
| mal_Latn | 22,2 % | 39,2 % | 1700 |
| san_Latn | 0,0 % | 0,0 % | 4 |

El listado completo de las 85 lenguas esta disponible en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 15M de parametros, los pesos en fp32 ocupan unos 60 MB y en fp16 unos 30 MB, mas el overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo esta pensado para CPU y dispositivos de borde.
- Cabe en cualquier GPU consumer y en CPU; tambien en entornos moviles y embebidos.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (hay pesos ONNX en el repo), y potencialmente llama.cpp/Ollama no aplican al no ser un modelo generativo. vLLM y TGI no estan orientados a este tipo de modelo de clasificacion de tokens.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera procesamiento de miles de caracteres por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (eng) | F1 mayusculas (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AP | 15M | hasta 256 caracteres por pieza | 74,3 % | 91,8 % | apache-2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base) | no disponible | 48,2 % | 74,8 % | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual entre lenguas: la F1 de puntuacion varia desde 0,0 % (san_Latn, con solo 4 marcas en test) hasta 96,8 % (zha_Latn); lenguas como mal_Latn (22,2 %) o hak_Latn (19,0 %) tienen resultados pobres.
- La F1 media de puntuacion (53,3 %) indica que aproximadamente la mitad de los signos se colocan de forma incorrecta en promedio; no es adecuado para produccion sin revision en lenguas de bajo rendimiento.
- Riesgo de alucinacion de puntuacion: el modelo puede insertar signos donde no corresponden o omitirlos, especialmente en frases ambiguas.
- Solo cubre lenguas de Asia-Pacifico en escritura latina; no soporta otras escrituras ni grupos regionales cubiertos por otras variantes del modelo.
- Ventana de entrenamiento de hasta 256 caracteres por pieza; textos mas largos requieren segmentacion.
- Licencia apache-2.0 permite uso comercial, pero no se documentan garantias ni limitaciones adicionales de responsabilidad.
- No se documentan sesgos especificos, pero al entrenarse sobre documentos web puede heredar sesgos de ese corpus.
- No es un modelo generativo: no produce texto nuevo, solo etiqueta caracteres.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AP
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
