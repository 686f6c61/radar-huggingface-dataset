# NikitHamal/shrota-swara

## Resumen

Shrota Swara es un modelo de reconocimiento automático del habla (ASR) en nepalí desarrollado por Nikit Hamal. Emplea una arquitectura Conformer-CTC de 14 capas en streaming, con 27,7 millones de parámetros, diseñada para transcribir audio en nepalí (salida en escritura devanagari) tanto de forma offline como en fragmentos de 320 ms.

El modelo resuelve la transcripción de voz en nepalí con un coste computacional muy bajo: los pesos en INT8 ocupan alrededor de 31 MB, lo que permite ejecutarlo en CPU o en navegador mediante ONNX Runtime Web/WASM sin GPU. Incorpora además un decodificador con búsqueda de prefijos en haz (16 haces), un modelo de lenguaje n-grama de 3-gramas en nepalí y un rescorer neuronal de N-best, que reducen el WER frente a la decodificación greedy.

Es relevante porque el nepalí es un idioma con pocos recursos y la mayoría de modelos ASR de calidad requieren GPU. Shrota Swara ofrece una alternativa ligera, offline y con licencia CC BY 4.0, adecuada para despliegues en dispositivos o aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC en streaming, 14 capas, d_model=288, 4 cabezas, kernel 31 |
| Parametros totales | 27,7 M (el rescorer neuronal añade 5,49 MB en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de streaming de 320 ms (8 frames submuestreados, 32 chunks a la izquierda) |
| Tipos de cuantizacion | INT8 (modelos ONNX); el LM es binario comprimido con gzip |
| Idiomas soportados | Nepalí (`ne`, salida en devanagari) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (INT8), LM binario gzip, JSON (tokenizer, CMVN, meta) |

Entrada de audio: PCM mono a 16.000 Hz, espectrograma log-mel de 80 bins con CMVN. Tamaño del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un Conformer-CTC de 14 capas con dimensión de modelo 288, 4 cabezas de atención y kernel de convolución 31, orientado a streaming. Procesa audio a 16 kHz mono convertido a espectrograma log-mel de 80 bins con normalización CMVN. Para streaming utiliza fragmentos de 320 ms con una caché de 32 chunks a la izquierda.

La decodificación puede ser greedy CTC o búsqueda de prefijos en haz de 16 haces combinada con un modelo de lenguaje de 3-gramas de palabras en nepalí (podado) y un rescorer neuronal de atención sobre las hipótesis N-best. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en nepalí con salida en escritura devanagari.
- Modo offline (modelo `model.int8.onnx`) y modo streaming con fragmentos de 320 ms (`model.stream.int8.onnx`).
- Decodificación CTC greedy o búsqueda de prefijos en haz con 16 haces.
- Integración opcional de un modelo de lenguaje de 3-gramas en nepalí y un rescorer neuronal para mejorar la precisión.
- Conversión de devanagari a romanización disponible en el repositorio de referencia.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web/WASM.
- No dispone de capacidades de visión, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripción offline en dispositivos sin GPU: el modelo en INT8 ocupa unos 31 MB y puede ejecutarse en CPU o en el navegador con ONNX Runtime Web, por lo que es apto para aplicación de dictado local sin conexión.
- Subtitulado o transcripción en tiempo casi real: el modelo de streaming procesa fragmentos de 320 ms, adecuado para transcripción incremental de audio en directo en nepalí.
- Aplicaciones web de accesibilidad: integración mediante ONNX Runtime Web permite ofrecer dictado por voz en nepalí dentro del navegador sin enviar audio a servidores externos.
- Procesamiento por lotes de grabaciones en nepalí: el modelo offline permite transcribir archivos de audio en pipelines de servidor con bajo consumo de recursos.
- Investigación en ASR de bajos recursos: el modelo, su LM y el rescorer sirven como punto de partida para fine-tuning o comparación en nepalí bajo licencia CC BY 4.0.
- Sistemas de atención en nepalí con recursos limitados: la combinación de haz de 16 y LM de 3-gramas reduce errores respecto a greedy, útil en entornos con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

WER normalizado en porcentaje (menor es mejor) sobre particiones de test en nepalí no vistas durante el entrenamiento:

| Split | Clips de test | Greedy WER | Beam + LM 3-gramas WER | Beam + LM + Rescorer WER | CER |
|---|---:|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,77 % | 19,39 % | 18,71 % | 5,88 % |
| FLEURS (`ne_np`) | 726 | 33,60 % | 31,97 % | 31,36 % | 11,57 % |
| Common Voice 17 | 283 | 32,54 % | 30,91 % | 30,54 % | 8,01 % |
| IndicVoices (text-disjoint) | 2.181 | 36,48 % | 35,74 % | 34,62 % | 13,35 % |
| IndicVoices (valid oficial) | 125 | 37,40 % | 34,65 % | 33,35 % | 14,77 % |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los modelos ONNX en INT8 ocupan en torno a 31 MB para el acústico y 5,5 MB para el rescorer, y el LM gzip unos 30 MB.
- GPU recomendadas: no aplica, el modelo está orientado a CPU y WAsm; puede ejecutarse en cualquier GPU con soporte ONNX Runtime, sin requisitos específicos.
- Cabe en GPU de consumo y en CPU de gama baja; también en navegador mediante ONNX Runtime Web/WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js, ONNX Runtime Web). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se documenta el tamaño de fragmento de streaming de 320 ms.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: en ASR puede producir transcripciones plausibles pero incorrectas; los WER publicados oscilan entre el 18,71 % y el 37,40 % según el conjunto de datos.
- Limitación de idioma: está entrenado y evaluado únicamente en nepalí (`ne`).
- Restricción de licencia: CC BY 4.0 permite uso comercial, compartir, convertir y hacer fine-tuning, siempre que se acredite a Shrota de Nikit Hamal (https://github.com/NikitHamal/asr) e se indique qué se ha cambiado.
- Requisitos de entrada estrictos: audio resampleado a 16 kHz mono, features log-mel de 80 bins con CMVN; un preprocesado incorrecto degrada la precisión.
- Para emplear el LM de 3-gramas y el rescorer es necesario implementar la búsqueda de prefijos en haz y la integración de ambos; el repositorio de referencia incluye el código.
- Modelo pequeño (27,7 M de parámetros) con WER relativamente alto en algunos conjuntos (IndicVoices), por lo que no es adecuado para transcripción de alta exigencia sin revisión.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/shrota-swara
- Repositorio: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
