# Suarify/kecil-tts-michael-v0.3.1

## Resumen

Kecil-TTS Michael v0.3.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo de muy pequeño tamaño — 7,9 millones de parámetros y un único fichero ONNX de 8,47 MB cuantizado a int8 — derivado del modelo base `sahilmahendrakar/Paradee-8M-v1.3`. Su propuesta principal es ofrecer TTS offline de bajo coste computacional: puede ejecutarse en una pestaña de navegador mediante transformers.js con WebGPU o WASM, o en un solo hilo de CPU en Python.

La relevancia de esta versión radica en que corrige una limitación de temporización presente en v0.3.0: se elimina el «clamp» temporal que forzaba a cada fonema a durar al menos 75 ms y que ralentizaba el habla aproximadamente un 22 %. Además, se emplea la salida cruda del vocoder sin procesamiento posterior (sin enmascarado de huecos, control de ráfagas, suavizado de ganancia ni realce de aire), lo que en pruebas de escucha resultó más limpio. Es el equivalente masculino de Kecil-TTS Yati v0.4.1 (voz femenina).

El modelo genera audio mono a 24 kHz a partir de tokens de texto, con control de velocidad mediante una entrada escalar `speed`, y está pensado para despliegues donde la privacidad y el coste cero de inferencia son prioritarios: nada sale del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech neuronal (modelo de duraciones de fonemas + vocoder de 128 armónicos); detalles completos de capas no disponibles |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada secuencial de tokens de texto `input_ids` de longitud T) |
| Tipos de cuantizacion | int8 (fichero `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | ms (bahasa melayu de Malasia), con palabras en inglés de uso común en el habla malasia |
| Licencia | CC BY 4.0; `lexicon_e.json` derivado de Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX; compatible con transformers.js |
| Frecuencia de salida | 24 kHz mono |
| Libreria | transformers.js |
| Ejecucion | WebGPU/WASM en navegador; onnxruntime en CPU (Python/Node) |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 |

## Arquitectura y entrenamiento

El modelo es un sistema TTS en dos etapas: un modelo de texto que predice duraciones a nivel de fonema (con duraciones de 1 a 8 tramas) y un vocoder que sintetiza la forma de onda. El vocoder emplea 128 armónicos, ruido de respiración enmascarado entre parciales, un «burst hangover» de 22 ms para consonantes, suavizado de ganancia de ruido en 3 tramas y un realce de aire de +3 dB por encima de 6,5 kHz. La salida vocoder cruda se entrega sin procesado adicional en v0.3.1.

En v0.3.0 se corrigió un problema de distorsión temporal mediante una exportación a precisión completa: el modelo de texto produce fonemas de 1 a 8 tramas, mientras que reconstrucciones anteriores generaban vocales sostenidas de 16 tramas (400 ms). v0.3.1 mantiene esos pesos y elimina únicamente el clamp de 75–200 ms por fonema, usando las duraciones propias del modelo. No se dispone de información detallada sobre el corpus de entrenamiento, el número de tokens ni el uso de técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa melayu con voz masculina sintética.
- Generación de audio mono a 24 kHz a partir de texto tokenizado.
- Control de velocidad de habla mediante la entrada `speed` (float32).
- Procesamiento de palabras en inglés de uso común en el habla malasia.
- Ejecución en navegador con transformers.js (WebGPU o WASM) y en Python/Node con onnxruntime.
- Inferencia completamente offline una vez cargado el modelo (en navegador, tras la primera carga en caché).
- No soporta tool calling, agentes, visión, audio de entrada ni control de emoción o estilo.

## Casos de uso

- Locución offline en aplicaciones web: integración vía transformers.js para leer en voz alta contenido en bahasa melayu sin enviar datos a servidores, con inferencia a ~4,5× tiempo real en WebGPU.
- Sistemas de accesibilidad en dispositivos de bajo recursos: lectura de texto en pantalla con un único fichero de 8,47 MB que funciona en CPU con un solo hilo de onnxruntime.
- Generación de avisos y notificaciones de voz en kioscos o terminales locales: el modelo produce audio mono a 24 kHz a ~19× tiempo real en CPU, adecuado para mensajes cortos repetitivos.
- Prototipado y demos de TTS en malasio: al ser un modelo diminuto y de coste cero (RM 0, sin servidor ni API), sirve para validar flujos de voz masculina antes de escalar a modelos mayores.
- Aplicaciones educativas o de lectura de contenidos en malasio con requisitos de privacidad: el audio se genera íntegramente en el dispositivo.
- Pruebas de pipelines de voz con control de velocidad: la entrada `speed` permite ajustar la cadencia de entrega en función del contexto de la aplicación.

## Benchmarks y rendimiento

Resultados publicados por el autor (los pesos de v0.3.0 son los mismos que los de v0.3.1; solo cambia la temporización, por lo que se espera que las cifras se mantengan en este rango).

### Reconocimiento (ASR large-v3, tasa de error de caracteres; menor es mejor)

| Modelo | Conjunto de test (200 frases) | Held-out (60 frases) | % ≤ 8 % CER (test) |
|---|---|---|---|
| Michael v0.2 (pesos anteriores) | 8,7 % / 14,3 % | 7,1 % / 14,3 % | 49 % |
| **Michael v0.3.0** | **6,9 % / 10,6 %** | **2,2 % / 8,2 %** | **55 %** |
| Yati v0.4 (femenina, referencia) | 5,5 % / 9,5 % | 4,8 % / 8,5 % | 68 % |

Mediana / media truncada. El propio reconocedor comete errores en algunas entradas, por lo que ningún modelo alcanza 0.

### Textura sonora (mismas 6 frases)

| Metrica | Yati v0.4.1 | Michael v0.2.2 | **Michael v0.3.0** |
|---|---|---|---|
| Periodicidad (claridad de tono) | **0,751** | 0,634 | 0,662 |
| Planitud espectral 2–6 kHz | 0,597 | 0,470 | 0,440 |
| Proporcion de energia > 4 kHz | 0,025 | 0,095 | **0,091** |
| Proporcion de energia > 7 kHz | 0,003 | 0,043 | **0,043** |

Michael es más brillante y articulado que Yati (más energía de alta frecuencia y de consonantes) pero menos periódico.

### Tamano, velocidad, coste y modo offline

| Metrica | Michael v0.3.0 | Yati v0.4.1 |
|---|---|---|
| Fichero del modelo | 8,47 MB | 8,46 MB |
| Parametros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo onnxruntime) | **~19× tiempo real** | ~21× tiempo real |
| Velocidad en navegador (transformers.js, WebGPU) | **~4,5× tiempo real** | ~4–5× tiempo real |
| Primera carga en navegador | ~7–10 s (en caché despues) | ~7–10 s |
| Coste de inferencia | **RM 0** — sin servidor ni API | RM 0 |
| Offline | **si** — un fichero; funciona sin internet en Python/Node | si |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 8,47 MB (int8) y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se especifican; en navegador se usa WebGPU, y en entornos sin GPU funciona WASM/CPU.
- Cabe en cualquier GPU consumer y en CPU convencional: un solo hilo de onnxruntime alcanza ~19× tiempo real.
- Opciones de despliegue: onnxruntime (Python/Node), transformers.js (WebGPU/WASM en navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~19× tiempo real en CPU con 1 hilo; ~4,5× tiempo real en navegador con WebGPU; primera carga en navegador de ~7–10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Fichero | CER test (mediana/media) | Periodicidad | Licencia |
|---|---|---|---|---|---|
| **Kecil-TTS Michael v0.3.1** | 7,9 M | 8,47 MB (ONNX int8) | 6,9 % / 10,6 % | 0,662 | CC BY 4.0 |
| Kecil-TTS Yati v0.4.1 (femenina) | 7,9 M | 8,46 MB (ONNX int8) | 5,5 % / 9,5 % | 0,751 | CC BY 4.0 |
| Kecil-TTS Michael v0.2 (anterior) | no disponible | no disponible | 8,7 % / 14,3 % | 0,634 | no disponible |

No se dispone de datos de comparación con otros modelos TTS de bahasa melayu en la información proporcionada.

## Limitaciones y advertencias

- Temporización: el clamp se eliminó en v0.3.1, pero la documentación de limitaciones aún advierte de que las duraciones muy cortas se ven afectadas; se recomienda usar `speed` para una entrega más rápida.
- Las palabras en inglés y las frases largas son los puntos débiles del modelo (véase la tabla de CER).
- El timbre puede sonar ligeramente apagado en las vocales largas.
- Una única voz masculina sintética, sin control de emoción ni de estilo.
- Es voz sintética: el autor pide indicarlo explícitamente en los usos.
- Posible riesgo de alucinación de audio o errores de pronunciación en entradas fuera de distribución; no disponible información sobre sesgos más allá de la limitación de idioma.
- Licencia CC BY 4.0 (uso comercial permitido con atribución); los ficheros de léxico derivados de Wiktionary quedan bajo CC BY-SA 4.0. Sin garantías (modelo y salidas entregados «AS IS»).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.1
- Modelo hermano (voz femenina): https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
