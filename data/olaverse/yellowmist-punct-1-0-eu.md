# olaverse/YellowMIST-Punct-1.0-EU

## Resumen

YellowMIST-Punct-1.0-EU es un modelo de restauracion de puntuacion y truecasing (recuperacion de mayusculas) de nivel caracter, desarrollado por olaverse. Su tarea es tomar texto sin puntuacion ni mayusculas —como la salida de un sistema de reconocimiento automatico del habla o mensajes rapidos de chat— y devolver las marcas de puntuacion y las mayusculas correctas. Esta version cubre el grupo de Europa con escritura latina y ha sido evaluada en 114 idiomas.

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-EU`, un encoder de caracteres de aproximadamente 15 millones de parametros, al que se anaden dos cabezas pequenas de clasificacion: una predice la marca de puntuacion tras cada caracter (ninguna, punto, coma, signo de interrogacion, signo de exclamacion) y otra determina si el caracter es mayuscula. Al operar a nivel de caracter, no depende de un tokenizador y tolera grafias inusuales o diacriticos ausentes.

Su relevancia practica radica en el despliegue en dispositivo: con un peso de repositorio de 0,2 GB y 14,99 millones de parametros, es un modelo ligero orientado a inferencia local, con licencia Apache 2.0 y disponibilidad en formatos PyTorch, ONNX y safetensors. El autor indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Punct-1.0`, carpeta `EU/`, manteniendose este repositorio para versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (YellowMIST-Encoder-15M-EU) con dos cabezas de clasificacion de tokens |
| Parametros totales | 14.990.615 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 114 idiomas de escritura latina europea (als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15 millones de parametros con dos cabezas de clasificacion de tokens. La primera cabeza etiqueta, para cada caracter, la marca de puntuacion que le sigue (ninguna, punto, coma, signo de interrogacion o signo de exclamacion); la segunda determina si el caracter debe ir en mayuscula. Al procesar caracteres en lugar de subpalabras, el modelo no depende de un tokenizador y tolera variantes ortograficas y marcas ausentes.

El modelo base es `olaverse/YellowMIST-Encoder-15M-EU`, y esta version es un finetune del mismo. La evaluacion se realiza sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento: la entrada es el texto en minusculas y sin puntuacion, y el modelo debe restaurar ambas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Restauracion de puntuacion a nivel de caracter: inserta punto, coma, signo de interrogacion y signo de exclamacion en la posicion correcta.
- Truecasing: recupera las mayusculas en cada caracter.
- Operacion sobre texto sin puntuacion ni mayusculas procedente de ASR, chat o transcripciones rapidas.
- Cobertura multilingue de 114 idiomas de escritura latina europea, con marcas propias de cada lengua.
- Clasificacion de tokens (pipeline `token-classification`) con salida por caracter.
- Inferencia en dispositivo (on-device) por su tamano reducido.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que emite texto sin puntuacion ni mayusculas, el modelo restaura ambas para entregar subtitulos o actas legibles, aprovechando su naturaleza de caracter que no depende de tokenizador.
- Normalizacion de mensajes de chat: en plataformas con mensajes escritos en minusculas y sin puntuacion, se aplica el modelo para producir texto presentable antes de almacenarlo o mostrarlo.
- Limpieza de datos para entrenamiento: en corpus web o de foros con puntuacion degradada, el modelo puede usarse para reconstruir el formato antes de alimentar otros modelos.
- Procesado en dispositivo para privacidad: al ser un modelo de 15 millones de parametros y 0,2 GB, puede ejecutarse localmente en moviles o equipos sin enviar texto sensible a la nube.
- Subtitulado y transcripcion en tiempo real: su tamano permite integrarlo en pipelines de baja latencia para video o audio en directo en lenguas europeas.
- Preparacion de texto para TTS: la restauracion de puntuacion y mayusculas mejora la prosodia y la lectura de un sintetizador de voz al recibir texto previamente sin marcas.
- Normalizacion de formularios y registros: en bases de datos con campos escritos sin puntuacion, el modelo puede homogeneizar el formato para busquedas y presentacion.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (entrada en minusculas y sin puntuacion; la F1 de puntuacion cuenta una marca como correcta solo si es la marca correcta en la posicion correcta):

- F1 media de puntuacion: 58,3 %
- F1 media de mayusculas: 73,0 %

Comparativa frente a `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mas grande) en el mismo subconjunto (primeros 200 fragmentos por idioma):

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) | Marcas comparadas |
|---|---|---|---|---|---|
| `deu_Latn` | 90,0 % | 93,3 % | 97,1 % | 98,5 % | 330 |
| `ekk_Latn` | 70,7 % | 71,7 % | 70,8 % | 70,2 % | 676 |
| `eng_Latn` | 70,2 % | 48,2 % | 91,5 % | 74,8 % | 798 |
| `fin_Latn` | 81,0 % | 84,5 % | 86,8 % | 92,0 % | 378 |
| `fra_Latn` | 61,6 % | 57,6 % | 84,0 % | 77,4 % | 665 |
| `hrv_Latn` | 67,1 % | 65,9 % | 76,0 % | 76,1 % | 631 |
| `hun_Latn` | 87,7 % | 90,9 % | 94,2 % | 96,7 % | 330 |
| `isl_Latn` | 91,6 % | 51,3 % | 94,1 % | 67,9 % | 558 |
| `ita_Latn` | 80,9 % | 78,7 % | 94,0 % | 91,8 % | 283 |
| `lit_Latn` | 77,7 % | 83,7 % | 89,1 % | 92,9 % | 467 |
| `lvs_Latn` | 68,2 % | 74,5 % | 68,2 % | 75,7 % | 846 |
| `nld_Latn` | 52,3 % | 59,2 % | 70,0 % | 79,4 % | 629 |
| `pol_Latn` | 75,3 % | 80,3 % | 79,7 % | 87,1 % | 577 |
| `por_Latn` | 59,2 % | 60,1 % | 75,3 % | 71,0 % | 907 |
| `ron_Latn` | 75,1 % | 77,4 % | 82,8 % | 90,0 % | 339 |
| `spa_Latn` | 66,4 % | 67,7 % | 85,0 % | 86,9 % | 597 |
| `tur_Latn` | 63,4 % | 60,1 % | 83,5 % | 75,6 % | 675 |

Resultados completos por idioma (seleccion de la tabla disponible):

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| `frp_Latn` | 16,3 % | 26,1 % | 2907 |
| `rmc_Latn` | 61,8 % | 61,0 % | 2583 |
| `glv_Latn` | 15,3 % | 6,5 % | 2396 |
| `non_Latn` | 70,0 % | 79,0 % | 2340 |
| `pms_Latn` | 52,4 % | 72,0 % | 2299 |
| `sgs_Latn` | 58,3 % | 73,5 % | 2279 |
| `srp_Latn` | 54,3 % | 72,5 % | 2139 |
| `eml_Latn` | 4,6 % | 40,4 % | 2081 |
| `szl_Latn` | 56,8 % | 61,3 % | 2008 |
| `gmh_Latn` | 48,4 % | 56,3 % | 1943 |
| `vec_Latn` | 37,3 % | 72,0 % | 1929 |
| `fur_Latn` | 49,5 % | 62,9 % | 1912 |
| `por_Latn` | 59,5 % | 79,4 % | 1907 |
| `lvs_Latn` | 69,0 % | 63,4 % | 1894 |
| `diq_Latn` | 53,4 % | 73,2 % | 1884 |
| `ast_Latn` | 33,2 % | 42,3 % | 1852 |
| `fao_Latn` | 68,6 % | 81,0 % | 1803 |
| `sco_Latn` | 32,5 % | 65,9 % | 1780 |
| `lad_Latn` | 44,0 % | 69,7 % | 1753 |
| `lat_Latn` | 40,3 % | 57,6 % | 1686 |
| `eng_Latn` | 68,8 % | 91,5 % | 1663 |
| `cor_Latn` | 43,6 % | 67,1 % | 1644 |
| `scn_Latn` | 52,2 % | 69,5 % | 1622 |
| `als_Latn` | 63,2 % | 72,7 % | 1604 |
| `nds_Latn` | 54,4 % | 80,0 % | 1590 |
| `ekk_Latn` | 67,6 % | 66,1 % | 1565 |
| `fra_Latn` | 63,5 % | 85,2 % | 1541 |
| `lim_Latn` | 57,5 % | 69,5 % | 1534 |
| `csb_Latn` | 59,9 % | 72,7 % | 1531 |
| `rus_Latn` | 61,4 % | 68,3 % | 1516 |
| `slv_Latn` | 77,1 % | 76,3 % | 1515 |
| `kmr_Latn` | 58,0 % | 72,7 % | 1515 |
| `fry_Latn` | 57,5 % | 65,7 % | 1509 |
| `eus_Latn` | 56,3 % | 58,2 % | 1500 |
| `nno_Latn` | 62,8 % | 77,2 % | 1435 |
| `pfl_Latn` | 60,0 % | 86,8 % | 1435 |
| `srd_Latn` | 48,2 % | 60,4 % | 1424 |
| `hrv_Latn` | 65,5 % | 77,0 % | 1423 |
| `crh_Latn` | 64,0 % | 83,4 % | 1417 |
| `nap_Latn` | 32,9 % | 39,0 % | 1409 |
| `gos_Latn` | 58,2 % | 71,3 % | 1399 |
| `ces_Latn` | 71,1 % | 56,7 % | 1392 |
| `isl_Latn` | 67,5 % | 81,8 % | 1388 |
| `slk_Latn` | 69,6 % | 77,1 % | 1381 |
| `arg_Latn` | 55,8 % | 63,1 % | 1367 |
| `fit_Latn` | 49,2 % | 64,4 % | 1365 |
| `bos_Latn` | 59,4 % | 72,5 % | 1364 |
| `cat_Latn` | 60,6 % | 78,1 % | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 14,99 millones de parametros en precision completa ocupa aproximadamente 60 MB de pesos, y en FP16 unos 30 MB, mas las activaciones.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, y tambien en CPU y dispositivos moviles, segun la orientacion on-device del autor.
- Opciones de despliegue: el repositorio incluye formatos PyTorch, ONNX y safetensors; la libreria `yellowmist` carga el modelo. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion (media) | Mayusculas (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-EU | 14,99 M | No disponible | 58,3 % | 73,0 % | Apache 2.0 | Hugging Face (PyTorch, ONNX, safetensors) |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | Aproximadamente 18 veces mayor | No disponible | No disponible (comparativa por idioma en tabla anterior) | No disponible (comparativa por idioma en tabla anterior) | No disponible | Hugging Face |
| Alternativas adicionales | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento es muy desigual entre idiomas: en lenguas con pocos datos como `eml_Latn` (F1 de puntuacion 4,6 %) o `glv_Latn` (15,3 %) la calidad es baja, mientras que en `deu_Latn` o `isl_Latn` supera el 90 %.
- En varios idiomas el modelo queda por debajo del XLM-RoBERTa mucho mayor (por ejemplo, `nld_Latn` 52,3 % frente a 59,2 % en puntuacion), por lo que no siempre compensa la diferencia de tamano.
- La F1 media de puntuacion (58,3 %) indica que una parte sustancial de las marcas se coloca de forma incorrecta o en la posicion equivocada.
- El modelo solo cubre escritura latina europea; no maneja otras escrituras ni marcas como el danda o los signos arabes.
- No se han documentado sesgos especificos ni tasas de alucinacion, pero al ser un modelo de clasificacion por caracter no genera texto libre; los errores se manifiestan como marcas o mayusculas mal asignadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `EU/`); este repositorio se mantiene para versiones antiguas de la libreria `yellowmist`.
- No se dispone de informacion sobre longitud de contexto, cuantizacion ni latencia, lo que dificulta planificar despliegues con requisitos estrictos.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-EU
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta EU: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/EU
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
