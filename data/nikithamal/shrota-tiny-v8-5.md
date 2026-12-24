# NikitHamal/shrota-tiny-v8.5

## Resumen

Shrota Tiny v8.5 es un modelo de reconocimiento automatico del habla (ASR) en nepalí desarrollado por Nikit Hamal. Se trata de un modelo Conformer-CTC de 14 capas y 27,7 millones de parametros, disenado especificamente para transcripcion de voz en nepalí con salida en escritura devanagari. Su principal caracteristica es que soporta tanto inferencia offline como streaming en fragmentos de 320 ms, todo ello con un peso ONNX INT8 de unos 31 MB.

El modelo resuelve el problema de la transcripcion en tiempo real de bajo coste en nepalí, un idioma con recursos limitados. Incluye un modelo de lenguaje 3-gram de palabras nepalíes (29,61 MB comprimido) que, combinado con decodificacion beam search, reduce el WER de forma medible respecto a la decodificacion greedy en todos los conjuntos de evaluacion publicados.

Es relevante ahora porque combina un tamano muy reducido (apto para dispositivos de borde y web via ONNX Runtime Web) con evaluacion exhaustiva en varios conjuntos de datos publicos de nepalí (OpenSLR54, FLEURS, Common Voice 17, IndicVoices) y una licencia CC BY 4.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC de 14 capas en streaming (`d_model=288`, 4 cabezas, kernel 31) |
| Parametros totales | 27,7 M (27.946.707 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de streaming de 320 ms con 32 fragmentos izquierdos) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Nepalí (`ne`, salida en devanagari) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.stream.int8.onnx`), ademas de GGUF segun tags |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer-CTC de 14 capas con dimension de modelo de 288, 4 cabezas de atencion y kernel de convolucion 31. La entrada de audio es PCM mono a 16.000 Hz convertida a espectrograma log-mel de 80 bins, seguida de normalizacion CMVN (estadisticas en `cmvn.json`). Para streaming, procesa fragmentos de 320 ms (8 fotogramas submuestreados, con 32 fragmentos izquierdos de historial). El decodificador puede ser CTC greedy o busqueda de prefijos con 16 haces, opcionalmente combinada con un modelo de lenguaje 3-gram de palabras nepalíes.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La evaluacion se realizo sobre divisiones de test congeladas y no vistas de nepalí con normalizacion de texto identica para todos los sistemas, cubriendo OpenSLR54, FLEURS (`ne_np`), Common Voice 17 e IndicVoices.

## Capacidades

- Reconocimiento automatico del habla en nepalí con salida en escritura devanagari.
- Streaming en tiempo real con fragmentos de 320 ms (`model.stream.int8.onnx`).
- Inferencia offline con `model.int8.onnx`.
- Decodificacion CTC greedy o busqueda de prefijos con beam de 16.
- Soporte de modelo de lenguaje 3-gram nepalí para mejorar la precision del decodificado.
- Conversion de devanagari a romanizado (disponible en el repositorio de referencia).
- Ejecucion en ONNX Runtime (Python, C++, Node.js y ONNX Runtime Web).

## Casos de uso

- Transcripcion de voz en tiempo real en navegador: el modelo de streaming de 31 MB puede ejecutarse con ONNX Runtime Web, permitiendo dictado o subtitulado en directo de audio en nepalí sin servidor.
- Subtitulado y accesibilidad para contenido en nepalí: el modelo offline con beam search y LM 3-gram reduce el WER a 19,15 % en OpenSLR54, adecuado para generar subtitulos de calidad razonable en grabaciones.
- Aplicaciones moviles y de borde: el peso INT8 de 31 MB y los 27,7 M de parametros permiten la inferencia en dispositivos con poca memoria.
- Integracion en pipelines de atencion al cliente en nepalí: la variante streaming de 320 ms permite transcripcion casi en tiempo real de llamadas o mensajes de voz.
- Extraccion de datos de grabaciones para investigacion linguistica: el modelo convierte audio nepalí a texto devanagari para corpus o analisis.
- Sistemas de dictado y busqueda por voz: el modelo combinado con el LM 3-gram ofrece un WER de 32-35 % en conjuntos mas dificiles como Common Voice 17 e IndicVoices, util en entornos donde no existe alternativa ligera.

## Benchmarks y rendimiento

Los resultados publicados en la model card son WER (%) estricto y normalizado (menor es mejor) sobre divisiones de test no vistas:

| Split | Clips de test | WER greedy | WER beam + LM 3-gram | CER beam + LM |
|---|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,95 % | 19,15 % | 6,07 % |
| FLEURS (`ne_np`) | 726 | 34,50 % | 32,08 % | 11,75 % |
| Common Voice 17 | 283 | 35,23 % | 32,98 % | 9,09 % |
| IndicVoices (text-disjoint) | 2.181 | 36,76 % | 34,94 % | 13,51 % |
| IndicVoices (official valid) | 125 | 36,84 % | 33,63 % | 14,62 % |

No se han publicado otros resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo INT8 ocupa unos 31 MB, por lo que cabe en cualquier dispositivo con al menos unos 100-200 MB de memoria disponible (incluyendo modelos LM de 30 MB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes, cualquier GPU consumer (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU y tambien en CPU y en navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js, ONNX Runtime Web); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en nepalí en la informacion proporcionada. Los modelos comparables potenciales (como Whisper de OpenAI) no tienen resultados de evaluacion en nepalí incluidos en esta ficha, por lo que no es posible establecer una comparativa cuantitativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo soporta nepalí; no es multilingue.
- WER elevado en conjuntos de datos con dominio o acento variado: 32-35 % en FLEURS, Common Voice 17 e IndicVoices frente al 19,15 % en OpenSLR54.
- Riesgo de errores de transcripcion y alucinacion en audio ruidoso o fuera de dominio; la decodificacion con LM 3-gram mitiga parcialmente, pero no elimina el problema.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion a Shrota by Nikit Hamal (https://github.com/NikitHamal/asr) e indicar los cambios realizados.
- El modelo emplea un LM 3-gram de palabras nepalíes que puede introducir sesgos hacia el vocabulario del corpus de entrenamiento.
- No se han publicado detalles sobre el dataset de entrenamiento, posibles sesgos demograficos ni limitaciones de contexto/idioma mas alla del nepalí.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/shrota-tiny-v8.5
- Repositorio GitHub: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
