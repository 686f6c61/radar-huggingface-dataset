# NikitHamal/shrota-swara

## Resumen

Shrota Swara es un modelo de reconocimiento automatico del habla (ASR) para nepalí desarrollado por Nikit Hamal, publicado en Hugging Face bajo el identificador `NikitHamal/shrota-swara`. Se trata de un modelo Conformer-CTC de 14 capas y 27,7 millones de parametros, disenado especificamente para transcripcion en streaming con fragmentos de 320 ms y para ejecucion offline en CPU o WebAssembly (WASM). La salida se produce en escritura devanagari.

El modelo se distribuye en formato ONNX cuantizado a INT8 (unos 31 MB para el modelo offline y 31 MB para el de streaming), acompanado de un rescorer neuronal de 5,49 MB y un modelo de lenguaje de trigramas de palabras en nepalí de 29,61 MB. Su propuesta de valor es ofrecer ASR nepalí de calidad razonable en dispositivos de bajos recursos, sin necesidad de GPU, mediante decodificacion CTC greedy o busqueda de prefijos con haz de 16 y rescoring neuronal.

Es relevante ahora porque el nepalí cuenta con pocos modelos ASR abiertos y ligeros, y este cubre un nicho concreto: transcripcion en tiempo real sobre CPU con un modelo de menos de 30 millones de parametros y licencia permisiva para uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC de 14 capas en streaming (`d_model=288`, 4 cabezas, kernel 31) |
| Parametros totales | 27,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); fragmento de streaming de 320 ms (8 frames submuestreados, 32 chunks a la izquierda) |
| Tipos de cuantizacion | INT8 (todos los modelos ONNX distribuidos) |
| Idiomas soportados | nepalí (`ne`), salida en devanagari |
| Licencia | Shrota Model License v1.0 (`license: other`) |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.stream.int8.onnx`, `aed_rescorer.int8.onnx`), mas `lm.bin.gz`, `tokenizer.json`, `cmvn.json`, `meta.json` |

## Arquitectura y entrenamiento

El modelo es un Conformer-CTC de 14 capas con dimension de modelo 288, 4 cabezas de atencion y kernel de convolucion 31. La entrada es audio PCM mono a 16 kHz convertido a espectrograma log-mel de 80 bins con normalizacion CMVN. Incluye dos variantes: `model.int8.onnx` para inferencia offline y `model.stream.int8.onnx` para streaming con fragmentos de 320 ms y cache de 32 chunks a la izquierda.

La decodificacion puede hacerse de forma greedy sobre las probabilidades CTC o mediante busqueda de prefijos con haz de 16, combinada con un modelo de lenguaje de trigramas de palabras en nepalí (`lm.bin.gz`) y un rescorer neuronal de atencion (`aed_rescorer.int8.onnx`) que reordena las hipotesis N-best. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en nepalí con salida en devanagari.
- Transcripcion offline de audio completo mediante `model.int8.onnx`.
- Transcripcion en streaming con fragmentos de 320 ms mediante `model.stream.int8.onnx`.
- Decodificacion CTC greedy o busqueda de prefijos con haz de 16.
- Rescoring N-best con modelo de lenguaje de trigramas y rescorer neuronal de atencion.
- Conversion de devanagari a romanizacion (referencia en el repositorio, `js/ctc.js`).
- Ejecucion en CPU y en ONNX Runtime Web (WASM), sin GPU.
- No se mencionan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de voz en tiempo real en el navegador: el modelo de streaming procesa fragmentos de 320 ms en ONNX Runtime Web, lo que permite dictado o subtitulado en aplicaciones web sin servidor y sin GPU.
- Atencion al cliente en nepalí: integracion en centralitas o IVR para transcribir llamadas y alimentar sistemas de analitica o enrutamiento, aprovechando la ejecucion offline en CPU.
- Grabacion y actas de reuniones: transcripcion por lotes con el modelo offline y el LM de trigramas para mejorar la precision en vocabulario comun.
- Accesibilidad: generacion de subtitulos automaticos para contenido audiovisual en nepalí en dispositivos de bajos recursos.
- Aplicaciones moviles o embebidas: el tamano de 31 MB en INT8 permite desplegar ASR nepalí en dispositivos con poca memoria y sin conexion.
- Investigacion en ASR de bajos recursos: el modelo y sus benchmarks sobre OpenSLR54, FLEURS, Common Voice 17 e IndicVoices sirven como linea base reproducible para comparar tecnicas de decodificacion y rescoring.
- Archivado de audio historico: transcripcion offline de grabaciones en nepalí con el pipeline completo (modelo + LM + rescorer) para maximizar la precision.

## Benchmarks y rendimiento

WER (%) normalizado estricto, menor es mejor, sobre particiones de test no vistas con normalizacion de texto identica entre sistemas:

| Split | Clips de test | WER greedy | WER beam + LM 3-gram | WER beam + LM + rescorer | CER |
|---|---:|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,77 % | 19,39 % | 18,71 % | 5,88 % |
| FLEURS (`ne_np`) | 726 | 33,60 % | 31,97 % | 31,36 % | 11,57 % |
| Common Voice 17 | 283 | 32,54 % | 30,91 % | 30,54 % | 8,01 % |
| IndicVoices (text-disjoint) | 2.181 | 36,48 % | 35,74 % | 34,62 % | 13,35 % |
| IndicVoices (official valid) | 125 | 37,40 % | 34,65 % | 33,35 % | 14,77 % |

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; los modelos INT8 ocupan unos 31 MB (offline) y 31 MB (streaming), mas 5,49 MB del rescorer y 29,61 MB del LM comprimido.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU o en ONNX Runtime Web (WASM).
- Cabe en cualquier GPU consumer, aunque no es necesario; el modelo esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, Node.js u ONNX Runtime Web; el repositorio proporciona utilidades en JavaScript (`js/features.js`, `js/engine.js`, `js/ctc.js`, `js/lm.js`).
- Latencia y throughput: no se publican cifras concretas; el streaming opera en fragmentos de 320 ms.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existen modelos ASR multilingues como Whisper (OpenAI) o MMS (Meta) que cubren nepalí, pero no se han incluido sus cifras en esta ficha al no estar en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta nepalí; no es un modelo multilingue.
- El WER en dominios mas dificiles (IndicVoices, FLEURS) supera el 30 %, lo que limita su uso en entornos de alta exigencia sin revision humana.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan sesgos especificos.
- La licencia Shrota Model License v1.0 permite uso personal, educativo, de investigacion y comercial con atribucion ("Powered by Shrota" y enlace al repositorio), pero prohibe redistribuir pesos modificados y entrenar otros modelos de voz con los pesos o las salidas.
- El modelo depende de un pipeline especifico de extraccion de caracteristicas (log-mel de 80 bins + CMVN) y de ficheros auxiliares (`tokenizer.json`, `cmvn.json`, `meta.json`); un uso incorrecto de estos degrada la precision.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre evaluaciones fuera de los splits publicados.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/shrota-swara
- Repositorio GitHub: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia de modelos: https://github.com/NikitHamal/asr/blob/main/LICENSE-MODELS.md
