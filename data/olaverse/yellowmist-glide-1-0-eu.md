# olaverse/YellowMIST-Glide-1.0-EU

## Resumen

YellowMIST-Glide-1.0-EU es un modelo de prediccion de la siguiente palabra (autocompletado) disenado especificamente para teclados y campos de texto en dispositivos, desarrollado por Olaverse Labs. Forma parte de la familia YellowMIST, donde cada modelo Glide cubre una region o grupo de escritura concreto; esta version abarca el grupo `latn-europe`, que agrupa 120 lenguas de escritura latina europea, incluyendo el espanol, aleman, frances, italiano, portugues, polaco, neerlandes, turco, checo, sueco, rumano, noruego, hungaro, danes, finlandes, eslovaco, lituano, albanes y bosnio, entre muchas otras.

El modelo resuelve un problema concreto: los teclados de telefonia ofrecen un autocompletado deficiente para lenguas minoritarias o de menor recursos digitales. Con aproximadamente 15 millones de parametros y un peso de unos 20 MB en formato int8 ONNX, esta pensado para ejecutarse en el propio dispositivo (CPU) con una latencia de unos 20 ms por sugerencia, sin necesidad de conexion a la nube.

Arquitectonicamente es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en aplicaciones comerciales y su adaptacion mediante fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX) |
| Idiomas soportados | 120 lenguas latinas europeas (als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch checkpoint (`next.pt`), tokenizer BPE byte-level de 16.384 tokens |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo GPT-2 con 8 capas, dimension de modelo 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. El tokenizador es un BPE byte-level con un vocabulario de 16.384 tokens. La entrada al modelo consiste en un token de lenguaje (por ejemplo `spa_Latn`) seguido del texto ya escrito, y la salida son logits sobre el vocabulario para predecir la siguiente pieza de texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas de RLHF o DPO. La model card menciona que el modelo se entrena para continuar predicciones de siguiente palabra y que la libreria `yellowmist` anade un mecanismo de beam search sobre las piezas que completan una palabra a medio escribir, ademas de un fallback a una lista de palabras y bigramas (`bigram/<label>.tsv.gz`). Tambien se ofrece un cuaderno de fine-tuning para continuar el preentrenamiento y ajustar el modelo a textos propios.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 120 lenguas latinas europeas.
- Completado de palabras a medio escribir mediante beam search sobre las piezas del tokenizador.
- Generacion de texto corto condicionada por el token de lenguaje, con capacidad de continuar mientras el modelo se muestra seguro.
- Soporte de inferencia en dispositivo (on-device) mediante ONNX Runtime en CPU.
- Parametro de "eagerness" (0-1) para controlar cuantas sugerencias se muestran, con ajuste calibrado por lengua en `calibration.json`.
- Fallback a una lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Teclados moviles: integracion del modelo en el teclado de Android o iOS para ofrecer sugerencias de siguiente palabra en lenguas europeas minoritarias, ejecutandose en el dispositivo con ~20 MB de peso int8 y sin conexion a la nube.
- Campos de texto en aplicaciones web: uso de la libreria `yellowmist` (npm) para autocompletar formularios y cuadros de busqueda en tiempo real con latencia de unos 20 ms por sugerencia.
- Procesamiento de texto en el navegador: despliegue del modelo ONNX int8 mediante ONNX Runtime Web para autocompletado sin enviar datos del usuario al servidor.
- Aplicaciones de accesibilidad: asistencia a usuarios con dificultades motoras o de escritura mediante sugerencias de siguiente palabra que reducen las pulsaciones necesarias.
- Herramientas de escritura multilingue: autocompletado en editores de texto y correo electronico que necesitan cubrir varias lenguas latinas europeas con un unico modelo regional.
- Investigacion en PLN de bajos recursos: uso del cuaderno de fine-tuning para adaptar el modelo a variedades dialectales o dominios especificos con textos propios.
- Sistemas empotrados y dispositivos con recursos limitados: despliegue en hardware con poca memoria gracias al tamano reducido del modelo y a la inferencia en CPU.

## Benchmarks y rendimiento

La model card incluye resultados de YellowMIST-Bench (next track) sobre texto tecleado, medidos como porcentaje de pulsaciones ahorradas con Tab. Se comparan el modo por defecto (Glide con umbral fijo de 0,4), el modo calibrado (ajustes de `calibration.json`) y una linea base de bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Precisión calibrada | Ahorro bigrama | Uso |
|---|---|---|---|---|---|
| deu_Latn | 0,6% | 1,6% | 39,1% | 1,4% | glide + bigram fallback |
| spa_Latn | 2,4% | 4,8% | 43,6% | 2,4% | glide + bigram fallback |
| fra_Latn | 1,2% | 4,6% | 48,1% | 3,3% | glide + bigram fallback |
| ita_Latn | 1,1% | 1,7% | 50,0% | 1,9% | glide only |
| por_Latn | 1,4% | 4,1% | 49,2% | 2,9% | glide + bigram fallback |
| pol_Latn | 2,0% | 4,7% | 49,1% | 3,2% | glide + bigram fallback |
| nld_Latn | 0,9% | 3,6% | 46,2% | 2,6% | glide + bigram fallback |
| tur_Latn | 1,0% | 1,4% | 66,7% | 1,5% | glide only |
| ces_Latn | 0,9% | 2,3% | 54,7% | 3,1% | glide + bigram fallback |
| swe_Latn | 11,9% | 14,9% | 58,2% | 3,1% | glide + bigram fallback |
| ron_Latn | 0,5% | 1,9% | 47,4% | 1,5% | glide + bigram fallback |
| nob_Latn | 1,1% | 3,5% | 62,0% | 2,9% | glide + bigram fallback |
| hun_Latn | 1,0% | 1,0% | 74,1% | 1,6% | glide only |
| dan_Latn | 1,5% | 4,4% | 44,1% | 2,7% | glide + bigram fallback |
| fin_Latn | 0,1% | 2,4% | 39,6% | 3,0% | glide + bigram fallback |
| slk_Latn | 0,5% | 3,9% | 45,5% | 3,4% | glide + bigram fallback |
| lit_Latn | 0,4% | 0,8% | 51,5% | 1,8% | glide only |
| ekk_Latn | 0,7% | 1,7% | 49,3% | 2,5% | glide + bigram fallback |
| bos_Latn | 0,7% | 0,8% | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar de PLN (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ONNX ocupa unos 20 MB y esta pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU en dispositivo.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) e incluso en dispositivos moviles y sistemas empotrados, aunque no se recomienda su uso en GPU por su tamano reducido.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python y npm), CLI `yellowmist suggest`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 20 ms por sugerencia en CPU segun la model card.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia cualitativa, la propia model card incluye una linea base de bigramas (`bigram/<label>.tsv.gz`) que sirve como alternativa mas sencilla y que el modelo supera en la mayoria de lenguas evaluadas en YellowMIST-Bench.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-EU | 15,16 M | 512 | Apache 2.0 | ONNX, PyTorch |
| Linea base de bigramas | no disponible | no disponible | no disponible | incluida en la libreria yellowmist |

## Limitaciones y advertencias

- El modelo esta especializado en prediccion de siguiente palabra y autocompletado; no es adecuado para generacion de texto largo, razonamiento, codigo ni matematicas.
- La ventana de contexto es de solo 512 tokens, suficiente para autocompletado pero insuficiente para tareas que requieran contexto extenso.
- Los ahorros de pulsaciones medidos son modestos en varias lenguas (por debajo del 5% en muchos casos), por lo que el beneficio practico depende del idioma y del ajuste de calibracion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de filtrado del dataset de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el mecanismo de umbral de confianza y el fallback a bigramas mitigan parcialmente las sugerencias erroneas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni condiciones adicionales.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- La model card esta fechada en diciembre de 2026 y el modelo tiene un numero muy bajo de descargas (16) y likes (0), por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-EU
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
