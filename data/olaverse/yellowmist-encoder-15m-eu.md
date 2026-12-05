# olaverse/YellowMIST-Encoder-15M-EU

## Resumen

YellowMIST-Encoder-15M-EU es un codificador (encoder) de caracteres de pequeno tamano (15,0 M de parametros) desarrollado por olaverse, disenado especificamente para tareas de etiquetado y correccion de texto en el dispositivo (on-device) sobre 120 lenguas europeas de escritura latina. No es un modelo generativo: su funcion es rellenar caracteres enmascarados, restaurar marcas diacriticas, puntuacion y mayusculas, y servir como base para ajuste fino en tareas como deteccion de cambio de codigo, segmentacion de palabras, autocorreccion o reconocimiento de entidades nombradas de alcance reducido.

La arquitectura es un hibrido "Dew" de 6 capas con patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. Opera directamente sobre puntos de codigo Unicode (NFC), sin tokenizador, lo que le permite manejar cualquier ortografia o marca tonal de su script. El contexto de entrenamiento es de 512 caracteres y el primer token del texto actua como etiqueta de idioma.

Su relevancia actual radica en que ofrece una alternativa extremadamente ligera (60 MB en fp32, unos 15 MB en int8) para procesamiento de texto multilingue en entornos con recursos limitados, como moviles, navegadores o dispositivos embebidos. Con 67,9 % de acierto en relleno de caracteres enmascarados en documentos no vistos y resultados de restauracion de marcas del 92,3 % de palabras correctas de media en 94 lenguas, cubre un nicho que los grandes modelos generativos no atienden de forma eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas con patron GGAGGA (4 capas bidireccionales Gated DeltaNet + 2 capas de atencion), bloque feed-forward SwiGLU denso, hidden size 320 |
| Parametros totales | 14.988.368 (15,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre texto mas largo |
| Tipos de cuantizacion | fp32 (60 MB); int8 (~15 MB) mencionado en la model card pero no exportado aun |
| Idiomas soportados | 120 lenguas europeas de escritura latina (als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada Dew, compuesta por 6 capas con el patron GGAGGA: cuatro capas de Gated DeltaNet con lectura bidireccional de una memoria de tamano fijo y dos capas de atencion convencional, intercaladas. Cada capa incorpora un bloque feed-forward SwiGLU denso y una dimension oculta de 320. La eleccion de esta disposicion se justifica en la model card con un piloto de 3 semillas sobre datos de Africa Occidental, donde el hibrido Dew supero a un encoder transformer del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07), con diferencias superiores a la dispersion entre semillas.

El entrenamiento se realizo con un objetivo de caracteres enmascarados: se ocultan fragmentos de 3 caracteres en el 15 % de las posiciones y el modelo debe rellenarlos. Los datos provienen del corpus YellowMIST (texto web y de chat filtrado por licencia), con 17,39 mil millones de caracteres unicos en este grupo linguistico; el modelo se entreno sobre 8,0 mil millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas minoritarias se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. El primer token del texto es una etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Restauracion de marcas diacriticas y tonales (92,3 % de palabras correctas de media en 94 lenguas).
- Restauracion de puntuacion (F1 45,0) y mayusculas (F1 66,2) mediante ajuste fino corto.
- Deteccion de cambio de codigo (code-switching) entre lenguas europeas.
- Segmentacion de palabras y autocorreccion.
- Reconocimiento de entidades nombradas de alcance reducido (small NER).
- Procesamiento bidireccional del texto, adecuado para etiquetado y correccion, no para generacion.
- Soporte de 120 lenguas europeas de escritura latina, incluidas lenguas minoritarias y regionales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Autocorreccion y restauracion de diacriticos en teclados moviles: el modelo puede ejecutarse en el dispositivo (15 MB en int8) para restaurar tildes, dieresis y marcas tonales en lenguas como el espanol, el portugues o el rumano mientras el usuario escribe, sin enviar texto a la nube.
- Normalizacion de mayusculas y puntuacion en transcripciones ASR: tras un sistema de reconocimiento de voz, el encoder puede insertar puntuacion y capitalizacion (F1 45,0 y 66,2 respectivamente) en texto sin formato, mejorando la legibilidad de subtitulos y actas.
- Deteccion de cambio de codigo en entornos multilingues: en comunidades donde se mezclan lenguas (por ejemplo, catalan-castellano o euskera-castellano), el modelo puede etiquetar segmentos por lengua gracias a su etiqueta de idioma inicial y su entrenamiento sobre 120 lenguas.
- Segmentacion de palabras en lenguas sin separadores claros o con compuestos: util en preprocesamiento para motores de busqueda o analisis morfologico en lenguas como el aleman o el neerlandes.
- Reconocimiento de entidades nombradas ligero en el dispositivo: para extraer nombres, lugares y organizaciones en aplicaciones moviles de agenda o correo, con un modelo de 15 M de parametros que cabe en cualquier telefono.
- Preprocesamiento para pipelines de NLP de lenguas minoritarias: como base para ajuste fino en lenguas con pocos recursos (p. ej., friulano, romanche, sardo, sami) donde los modelos grandes no estan disponibles o son inviables por coste.
- Correccion ortografica en editores de texto embebidos: integracion en procesadores de texto o IDE para lenguas europeas de escritura latina, con latencia muy baja gracias al reducido numero de parametros.

## Benchmarks y rendimiento

Resultados en documentos reservados (no vistos en entrenamiento), segun la model card:

| Metrica | Resultado |
|---|---|
| Caracteres enmascarados rellenados correctamente | 67,9 % |
| Restauracion de marcas (media 94 lenguas) | 92,3 % de palabras correctas |
| F1 de puntuacion | 45,0 |
| F1 de mayusculas | 66,2 |

Resultados por lengua (seleccion):

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| deu_Latn | 76,0 | 96,9 | 77,0 | 93,6 | 330M |
| spa_Latn | 75,6 | 96,6 | 68,3 | 78,2 | 344M |
| fra_Latn | 77,4 | 96,0 | 54,0 | 78,6 | 333M |
| ita_Latn | 86,0 | 98,8 | 77,8 | 94,8 | 326M |
| por_Latn | 76,7 | 96,4 | 34,0 | 71,5 | 342M |
| pol_Latn | 78,1 | 93,7 | 57,4 | 68,7 | 341M |
| tur_Latn | 73,1 | 93,9 | 70,8 | 85,7 | 329M |
| ces_Latn | 69,9 | 82,8 | 62,2 | 62,6 | 347M |
| ron_Latn | 70,6 | 82,5 | 31,4 | 68,7 | 340M |
| hun_Latn | 68,8 | 82,1 | 55,2 | 41,0 | 308M |
| fin_Latn | 65,7 | 96,0 | 54,0 | 65,4 | 393M |
| epo_Latn | 73,0 | 96,8 | 82,0 | 91,9 | 308M |
| bar_Latn | 58,3 | 96,4 | 34,9 | 70,7 | 46M |
| nap_Latn | 63,6 | 91,8 | 20,5 | 31,2 | 60M |

Comparacion de arquitectura (piloto de 3 semillas sobre datos de Africa Occidental):

| Modelo (15M, mismos datos y pasos) | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es generativo y no aplica a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~60 MB en fp32, ~15 MB en int8 (esta ultima cuantizacion no esta exportada aun).
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integrada; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y en CPU sin problemas; tambien en dispositivos moviles y embebidos.
- Opciones de despliegue: transformers (libreria nativa), ONNX Runtime, llama.cpp (si se exporta a GGUF), ejecucion en navegador via WebGPU/WASM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (15 M de parametros) se espera latencia inferior a milisegundos por lote en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-EU | 15,0 M | 512 caracteres | Encoder de caracteres, 120 lenguas europeas latinas | Apache 2.0 | Hugging Face |
| BERT-base multilingue | 178 M | 512 tokens | Encoder de subpalabras, 104 lenguas | Apache 2.0 | Hugging Face |
| DistilBERT multilingue | 135 M | 512 tokens | Encoder de subpalabras destilado, 104 lenguas | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 tokens | Encoder de subpalabras, 100 lenguas | MIT | Hugging Face |

El modelo de olaverse es aproximadamente 9-18 veces mas pequeno que los encoders multilingues de referencia, opera a nivel de caracter (sin tokenizador) y cubre lenguas europeas minoritarias que los modelos multilingues generales suelen infrarrepresentar. No se dispone de comparaciones directas de rendimiento con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre, mantener conversaciones ni razonar; solo etiqueta, corrige o rellena texto.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre texto web y de chat, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: limitado al relleno de caracteres; puede insertar caracteres incorrectos en contextos ambiguos, especialmente en lenguas con pocos datos (p. ej., bar_Latn con 58,3 % de acierto en caracteres enmascarados).
- Limitaciones de contexto: 512 caracteres en entrenamiento; el rendimiento puede degradarse en textos mas largos.
- Limitaciones de idioma: solo cubre escritura latina; no soporta griego, cirilico ni otras escrituras, aunque algunas lenguas del listado puedan emplear alfabetos alternativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del corpus YellowMIST subyacente.
- Caveat para produccion: la cuantizacion int8 esta mencionada pero no exportada; el modelo tiene 0 descargas y 0 likes, por lo que carece de validacion externa.
- El rendimiento en lenguas con menos de 50 M de caracteres unicos (p. ej., gmh_Latn, tat_Latn, hsb_Latn) es notablemente inferior y debe evaluarse antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
