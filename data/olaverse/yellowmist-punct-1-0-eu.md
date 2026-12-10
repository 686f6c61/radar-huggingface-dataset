# olaverse/YellowMIST-Punct-1.0-EU

## Resumen

YellowMIST-Punct-1.0-EU es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Su función es tomar texto que carece de puntuación y mayúsculas —típico de salidas de reconocimiento automático del habla (ASR), mensajes rápidos de chat o transcripciones— y reconstruir ambos elementos. Se trata de un modelo encoder de carácter de aproximadamente 15 millones de parámetros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-EU`, con dos cabezas de clasificación de tokens: una predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra determina si el carácter es mayúscula.

Este checkpoint concreto cubre el grupo de Europa en escritura latina, con 114 idiomas declarados y probados. Al operar a nivel de carácter, no depende de un tokenizador de subpalabras, lo que lo hace robusto ante ortografías irregulares, marcas diacríticas ausentes o variantes no normalizadas. Su tamaño reducido lo orienta a inferencia en dispositivo (on-device), con un repositorio de apenas 0,2 GB.

Es relevante porque demuestra que un modelo de 15M de parámetros puede competir e incluso superar en varios idiomas a un XLM-RoBERTa unas 18 veces mayor en tareas de puntuación y truecasing, con una licencia Apache 2.0 permisiva. El autor indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Punct-1.0`, carpeta `EU/`, y que este repositorio se mantiene por compatibilidad con versiones antiguas de la librería `yellowmist`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de carácter (base: YellowMIST-Encoder-15M-EU) con dos cabezas de clasificación de tokens |
| Parámetros totales | 14.990.615 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo con pesos pytorch, onnx y safetensors) |
| Idiomas soportados | 114 idiomas de escritura latina (Europa): als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, pytorch, onnx |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder de caracteres de 15M de parámetros (`YellowMIST-Encoder-15M-EU`) al que se añaden dos cabezas pequeñas: una para el signo de puntuación posterior a cada carácter y otra para determinar si el carácter es mayúscula. Se trata de un modelo de clasificación de tokens (token-classification) que procesa la secuencia carácter a carácter en lugar de emplear un tokenizador de subpalabras, lo que evita fallos ante grafías no estándar o marcas diacríticas omitidas.

El autor informa de que el modelo se afinó sobre el corpus YellowMIST y se evaluó en documentos web reservados (held-out) nunca vistos en entrenamiento. La entrada de evaluación es el texto en minúsculas y sin puntuación, y el modelo debe restaurar ambos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables típicamente a una tarea de etiquetado, pero no confirmado). La innovación destacable es la naturaleza carácter-a-carácter y el enfoque multilingüe por grupos de escritura/región, con este checkpoint dedicado a la escritura latina europea.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter según corresponda.
- Truecasing: determina qué caracteres deben ir en mayúscula.
- Procesamiento a nivel de carácter: robusto ante ortografías irregulares y marcas diacríticas ausentes.
- Multilingüe: 114 idiomas de escritura latina europea declarados y probados.
- Salida adaptada a las convenciones de cada idioma dentro de su grupo (el modelo hermano cubre otras escrituras como danda para hindi, signos etíopes para amharés o signos árabes, según la model card).
- Clasificación de tokens (token-classification) como tarea principal.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Postprocesado de ASR: tras una transcripción de voz a texto sin puntuación, el modelo restaura puntos, comas y mayúsculas para obtener texto legible; su naturaleza carácter-a-carácter tolera errores de reconocimiento y grafías irregulares.
- Normalización de mensajes de chat: convierte mensajes rápidos en minúsculas y sin puntuar en texto con formato correcto antes de almacenarlo o mostrarlo.
- Preparación de corpus para NLP: añade puntuación y mayúsculas a textos crudos para mejorar el entrenamiento de modelos posteriores o la calidad de datasets.
- Subtitulado y transcripción de reuniones: mejora la legibilidad de subtítulos generados automáticamente en entornos multilingües europeos.
- Inferencia en dispositivo: al ser un modelo de 15M de parámetros y 0,2 GB, puede ejecutarse localmente en navegador o dispositivos con recursos limitados mediante ONNX, sin depender de servidores.
- Procesamiento multilingüe por lotes: al cubrir 114 idiomas latinos, permite un único pipeline para normalizar textos de múltiples lenguas europeas en lugar de mantener un modelo por idioma.
- Limpieza de datos históricos o de baja calidad: restaura formato en documentos digitalizados o textos heredados con puntuación perdida.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (entrada en minúsculas y sin puntuación; F1 de puntuación cuenta un acierto solo si el signo es el correcto en la posición correcta).

- F1 medio de puntuación: 58,3%
- F1 medio de mayúsculas: 73,0%

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, ~18 veces mayor) en los idiomas comunes a ambos:

| Idioma | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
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

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~15M de parámetros, los pesos en fp32 ocupan unos 60 MB y en fp16 unos 30 MB, más el estado de activaciones (no documentado).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (incluso iGPU) y en CPU.
- Opciones de despliegue: el repositorio incluye pesos en pytorch, onnx y safetensors, lo que permite despliegue con ONNX Runtime, PyTorch nativo o la librería `yellowmist` del autor; compatible con entornos on-device y navegador vía ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera latencia de milisegundos en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación (media) | Mayúsculas (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-EU | 14.990.615 | no disponible | 58,3% | 73,0% | Apache 2.0 | Hugging Face (repo movido a YellowMIST-Punct-1.0/EU) |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base, ~18x mayor) | no disponible | varía por idioma (ver tabla) | varía por idioma | no disponible en la información | Hugging Face |
| Modelos de puntuación por idioma (p. ej. basados en BERT multilingüe) | variable | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparación directa con XLM-RoBERTa muestra que, pese a ser ~18 veces menor, el modelo supera al grande en varios idiomas (eng, isl, ita, fra, tur) y queda cerca en otros, con un rendimiento inferior en algunos (deu, fin, hun, lit, nld, pol, ron). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El F1 medio de puntuación (58,3%) es moderado; en idiomas de bajos recursos como frp (16,3%), glv (15,3%) o eml (4,6%) el rendimiento es muy bajo.
- El F1 medio de mayúsculas (73,0%) deja margen de error; en glv cae al 6,5%.
- Riesgo de inserción incorrecta de signos: al predecir por carácter, puede colocar puntuación en posiciones erróneas o confundir tipos de signo.
- Solo cubre escritura latina europea; no maneja otras escrituras (el autor indica modelos hermanos por grupo de escritura/región).
- No se documentan sesgos específicos, pero al entrenarse sobre documentos web puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus de entrenamiento para cumplir con derechos de terceros.
- El repositorio está marcado como movido; las versiones nuevas de la librería `yellowmist` cargan desde el nuevo repositorio, por lo que este puede quedar desactualizado.
- No hay información sobre longitud de contexto máxima ni sobre comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-EU
- Repositorio nuevo (carpeta EU): https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/EU
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
