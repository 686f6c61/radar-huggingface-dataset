# NikitHamal/shrota-tiny-v9

## Resumen

Shrota Tiny v9 es un modelo de reconocimiento automatico del habla (ASR) en nepalí desarrollado por Nikit Hamal. Se trata de un Conformer-CTC de 27,7 millones de parametros disenado especificamente para transcripcion en streaming, con un tamano de solo 31,1 MB en formato ONNX cuantizado a INT8. El modelo produce texto en escritura devanagari y se distribuye junto a un modelo de lenguaje de 3-gramas en nepalí para mejorar la precision del decodificado.

Su principal valor reside en la eficiencia: procesa fragmentos de audio de 320 ms en aproximadamente 7,9 ms en CPU, lo que supone unas 40 veces mas rapido que el tiempo real. Esto lo hace adecuado para aplicaciones en dispositivos con recursos limitados, navegadores web (via ONNX Runtime Web) y entornos de produccion donde la latencia y el consumo de memoria son criticos.

El modelo se publica bajo la licencia Shrota Model License v1.0, que permite uso personal, educativo, de investigacion y comercial con atribucion, pero prohibe la redistribucion de pesos modificados y el entrenamiento de otros modelos de voz sobre sus pesos o salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC en streaming, 14 capas, d_model=288, 4 cabezas, kernel 31 |
| Parametros totales | 27,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); fragmento de streaming de 320 ms (8 frames submuestreados, 32 fragmentos a la izquierda) |
| Tipos de cuantizacion | INT8 (modelos ONNX) |
| Idiomas soportados | Nepalí (ne), salida en devanagari |
| Licencia | Shrota Model License v1.0 |
| Formato de pesos | ONNX (INT8); modelo de lenguaje 3-gramas en binario comprimido (gzip) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer-CTC de 14 capas con dimension de modelo 288, 4 cabezas de atencion y kernel de convolucion de tamano 31. La entrada de audio es PCM mono a 16.000 Hz, convertida a espectrograma log-mel de 80 bins con normalizacion CMVN (media y varianza cepstral). El modelo esta disenado para funcionar en modo streaming, procesando fragmentos de 320 ms con un cache de 32 fragmentos a la izquierda, lo que permite transcripcion incremental con latencia baja.

El decodificado puede realizarse de forma voraz (greedy CTC) o mediante busqueda de prefijos con haz de 16 y un modelo de lenguaje de 3-gramas en nepalí (29,61 MB comprimido). El repositorio incluye dos variantes del modelo acustico: una offline (`model.int8.onnx`, 31,13 MB) y una de streaming (`model.stream.int8.onnx`, 30,99 MB). No se dispone de informacion detallada sobre el conjunto de datos de entrenamiento, el numero de horas de audio utilizadas ni si se aplicaron tecnicas de aumento de datos o ajuste fino.

## Capacidades

- Reconocimiento automatico del habla en nepalí con salida en escritura devanagari.
- Modo streaming con fragmentos de 320 ms para transcripcion en tiempo real.
- Decodificado CTC voraz o con busqueda de prefijos (haz de 16) y modelo de lenguaje de 3-gramas en nepalí.
- Conversion de devanagari a romanizacion (disponible en el repositorio de referencia).
- Ejecucion en CPU con alto rendimiento (aproximadamente 40x tiempo real).
- Compatibilidad con ONNX Runtime en Python, C++, Node.js y ONNX Runtime Web.
- No soporta tool calling, agentes, vision, audio de salida ni razonamiento multi-paso (es un modelo puramente ASR).

## Casos de uso

- Transcripcion en tiempo real en navegador: gracias a su formato ONNX y a ONNX Runtime Web, el modelo puede ejecutarse integramente en el cliente sin servidor, procesando audio del microfono en fragmentos de 320 ms con latencia minima.
- Subtitulado de video en nepalí: el modo streaming permite generar subtitulos incrementales para contenido audiovisual en nepalí, con un coste computacional muy bajo en CPU.
- Asistentes de voz en dispositivos con recursos limitados: el modelo de 31 MB cabe en memoria de dispositivos moviles o embebidos, permitiendo reconocimiento de voz offline sin conexion a internet.
- Automatizacion de atencion al cliente en nepalí: integrado en un pipeline de telefonia o VoIP, puede transcribir llamadas en tiempo real para su analisis posterior o para alimentar sistemas de respuesta automatica.
- Investigacion en ASR de bajos recursos: el modelo y su modelo de lenguaje asociado sirven como linea base reproducible para experimentos en nepalí, con benchmarks publicados en varios conjuntos de datos.
- Indexacion y busqueda de audio en nepalí: la transcripcion rapida en CPU permite procesar grandes volumenes de grabaciones para generar indices de texto buscables.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en nepalí, con despliegue sencillo en entornos web.

## Benchmarks y rendimiento

Resultados de WER (Word Error Rate, menor es mejor) en porcentaje, evaluados sobre particiones de test con normalizacion de texto identica para todos los sistemas:

| Particion | Clips de test | WER greedy | WER beam + LM 3-gramas | CER beam + LM |
|---|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,84% | 19,89% | 6,34% |
| FLEURS (ne_np) | 726 | 33,65% | 31,96% | 11,60% |
| Common Voice 17 | 283 | 34,35% | 32,67% | 9,26% |
| IndicVoices (text-disjoint) | 2.181 | 35,90% | 34,79% | 13,35% |
| IndicVoices (official valid) | 125 | 36,45% | 34,53% | 14,55% |

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo acustico ocupa aproximadamente 31 MB en INT8; el modelo de lenguaje 3-gramas ocupa 29,61 MB comprimido. El consumo total de memoria es inferior a 200 MB en la mayoria de configuraciones.
- GPU recomendadas: no requiere GPU; esta optimizado para CPU. Puede ejecutarse en cualquier GPU via ONNX Runtime, pero no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; tambien funciona en navegadores via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js, Web). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput: procesa fragmentos de 320 ms en aproximadamente 7,9 ms en CPU, lo que equivale a unas 40 veces el tiempo real.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en nepalí en la informacion proporcionada. Como referencia general, los modelos ASR multilingues de gran tamano (como Whisper) cubren nepalí pero con tamanos de cientos de millones a miles de millones de parametros y sin modo streaming nativo, mientras que Shrota Tiny v9 esta especializado en nepalí con 27,7 M de parametros y streaming nativo. No se dispone de cifras de rendimiento de esos modelos en nepalí para una comparacion directa.

## Limitaciones y advertencias

- El modelo solo soporta nepalí; no reconoce otros idiomas.
- El WER en conjuntos de datos fuera del dominio de entrenamiento (FLEURS, Common Voice, IndicVoices) supera el 30%, lo que indica una precision limitada en condiciones acusticas diversas.
- No se dispone de informacion sobre sesgos acusticos, dialectos o variaciones regionales del nepalí.
- Riesgo de alucinacion inherente a los modelos CTC con modelo de lenguaje: el LM de 3-gramas puede introducir palabras plausibles pero incorrectas.
- La licencia Shrota Model License v1.0 permite uso comercial con atribucion, pero prohibe redistribuir pesos modificados y entrenar otros modelos de voz sobre sus pesos o salidas; es necesario revisar los terminos exactos antes de integrarlo en produccion.
- No se han publicado detalles sobre el conjunto de entrenamiento, lo que dificulta evaluar su cobertura y posibles sesgos.
- El modelo esta disenado para audio mono a 16 kHz; audio con otras frecuencias de muestreo requiere remuestreo previo.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/shrota-tiny-v9
- Repositorio GitHub: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia de modelos: https://github.com/NikitHamal/asr/blob/main/LICENSE-MODELS.md
