# Suarify/kecil-tts-michael-v0.3.1

## Resumen

Kecil-TTS Michael v0.3.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo muy pequeno, de 7,9 millones de parametros y apenas 8,47 MB en su variante cuantizada int8, derivado del modelo Paradee-8M-v1.3 de sahilmahendrakar mediante destilacion y entrenamiento sobre un corpus de voz sintetica. Su propuesta de valor es la eficiencia extrema: un unico fichero ONNX que se ejecuta en una pestana del navegador (transformers.js con WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos a ningun servidor.

El modelo resuelve el problema de dotar de voz a aplicaciones en malayo sin depender de APIs en la nube ni de infraestructura GPU. Con un rendimiento de aproximadamente 19 veces el tiempo real en CPU de un solo hilo y 4,5 veces en navegador, permite sintesis local y offline con un coste de inferencia nulo. Es la variante masculina de Kecil-TTS Yati v0.4.1 (voz femenina) del mismo autor, y su voz se aproxima a la de `am_michael` de Kokoro.

La version v0.3.1 mantiene los pesos de v0.3.0 pero elimina el limitador de duracion que ralentizaba el habla un 22 %. La salida es audio mono a 24 kHz. El modelo esta pensado para casos de uso ligeros, embebidos y de privacidad estricta, no para síntesis de alta fidelidad o con control expresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (destilado de Paradee-8M-v1.3), front end basado en reglas y vocoder de 128 armonicos con ruido de respiracion |
| Parametros totales | 7,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, vocabulario de 178 simbolos estilo Kokoro) |
| Tipos de cuantizacion | int8 (fichero `onnx/model_quantized.onnx`, 8,47 MB); pesos originales de entrenamiento en precision completa para exportacion |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas de uso comun en el habla malasia |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (cuantizado int8); ejecutable via transformers.js y onnxruntime |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Vocabulario | 178 simbolos (fonemas, estilo Kokoro) |
| Tamano del repo | 0,0 GB (fichero de 8,47 MB) |

## Arquitectura y entrenamiento

El modelo es un TTS neuronal destilado del estudiante Paradee-8M-v1.3. El pipeline consta de un front end basado en reglas para malayo (paquete `kecil_tts/`, portado a JavaScript en `js/`) que convierte texto en fonemas dentro del vocabulario de 178 simbolos de Kokoro. La parte acustica predice duraciones y caracteristicas, y un vocoder genera la forma de onda con 128 armonicos, ruido de respiracion enmascarado entre parciales, un hangover de 22 ms para consonantes, suavizado de ganancia de ruido de 3 tramas y un estante de aire de +3 dB por encima de 6,5 kHz.

El entrenamiento se realizo sobre 1.261 clips de malayo (87 minutos) generados con Chatterbox Multilingual y convertidos a la voz masculina; 767 de ellos se regeneraron dos veces con seleccion basada en CER. El decoder se entreno durante 16.000 pasos (continuando desde el decoder de Yati v0.4) y el lado de texto unos 8.000 pasos efectivos, con seleccion de checkpoint por duracion y reconocimiento. Todo el entrenamiento se hizo en una T4: unos 35 minutos para la ejecucion base y unos 15 minutos para la continuacion de +4.000/+4.500 pasos de esta version. La innovacion principal es la exportacion desde los checkpoints reales de entrenamiento en lugar de reconstruir desde el ONNX int8, lo que corrigio la distorsion temporal (fonemas de 1-8 tramas frente a las 16 tramas de 400 ms de la reconstruccion).

## Capacidades

- Sintesis de voz a partir de texto en bahasa melayu, con salida mono a 24 kHz.
- Pronunciacion de palabras inglesas comunes en el habla malasia.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecucion en navegador con transformers.js (WebGPU o WASM) y en Python/Node con onnxruntime.
- Funcionamiento completamente offline: un unico fichero, sin llamadas a red tras la primera carga.
- Inferencia en un solo hilo de CPU (~19x tiempo real) o en GPU integrada via WebGPU (~4,5x tiempo real).
- Voz masculina unica, sin control de emocion ni de estilo.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de textos en malayo en aplicaciones web: el modelo se ejecuta en la pestana del navegador con transformers.js y WebGPU, permitiendo leer articulos o notificaciones sin enviar texto a ningun servidor y con una latencia de 4,5x tiempo real.
- Asistentes de voz embebidos en dispositivos de bajos recursos: con 8,47 MB y 7,9 M de parametros, cabe en microcontroladores o moviles y funciona en un solo hilo de CPU a ~19x tiempo real, ideal para avisos y respuestas cortas en malayo.
- Accesibilidad para personas con discapacidad visual: sintesis local en aplicaciones de lectura de pantalla para usuarios malasios, con privacidad total al no salir el texto del dispositivo.
- Atencion al cliente automatizada en malayo: integracion en IVR o chatbots que generan respuestas habladas localmente, reduciendo coste de API a cero (RM 0) y funcionando sin conexion.
- Sistemas de megafonia y anuncios en comercios de Malasia: generacion de avisos pregrabados o dinamicos en bahasa melayu con voz masculina consistente, desplegable en un mini-PC sin GPU.
- Prototipado rapido de interfaces de voz: gracias a la carga en navegador (~7-10 s la primera vez, luego cacheada) y a los ejemplos `stream_python.py` y `stream_node.mjs`, permite validar experiencias de voz en malayo sin infraestructura.
- Aplicaciones de privacidad estricta (sanidad, legal): la sintesis ocurre integramente en el dispositivo, cumpliendo requisitos de no exfiltracion de datos.

## Benchmarks y rendimiento

Reconocimiento (Whisper large-v3, character error rate; menor es mejor):

| Modelo | Test (200 frases) | Held-out (60 frases) | Proporcion <= 8 % CER (test) |
|---|---|---|---|
| Michael v0.2 (antes de datos C4) | 8,7 % / 14,3 % | 7,1 % / 14,3 % | 49 % |
| Michael C4 -> v0.3.0 | 6,9 % / 10,6 % | 2,2 % / 8,2 % | 55 % |
| Yati v0.4 (femenina, referencia) | 5,5 % / 9,5 % | 4,8 % / 8,5 % | 68 % |

Mediana / media recortada. El reconocedor confunde alrededor del 9 % de los caracteres de los clips de entrenamiento, por lo que ningun modelo puntua 0. Los pesos exactos de v0.3.0 no se han re-evaluado a fecha de 2026-11-17.

Textura sonora (6 frases, sesion de esta release):

| Metrica | Objetivos Chatterbox | Yati v0.4.1 | Michael v0.2.2 | Michael v0.3.0 |
|---|---|---|---|---|
| Periodicidad (claridad de tono) | 0,699 | 0,751 | 0,634 | 0,662 |
| Planitud espectral 2-6 kHz | 0,621 | 0,597 | 0,470 | 0,440 |
| Energia por encima de 4 kHz | 0,080 | 0,025 | 0,095 | 0,091 |
| Energia por encima de 7 kHz | no disponible | 0,003 | 0,043 | 0,043 |

Tamano, velocidad y coste:

| Metrica | Michael v0.3.0 | Yati v0.4.1 |
|---|---|---|
| Fichero del modelo | 8,47 MB | 8,46 MB |
| Parametros | 7,9 M | 7,9 M |
| Velocidad CPU (1 hilo onnxruntime) | ~19x tiempo real | ~21x tiempo real |
| Velocidad navegador (transformers.js, WebGPU) | ~4,5x tiempo real | ~4-5x tiempo real |
| Primera carga en navegador | ~7-10 s (cacheada despues) | ~7-10 s |
| Coste de entrenamiento GPU | ~15 min T4 continuacion; ~35 min ejecucion base | ~60 min T4 ejecucion base |
| Coste de inferencia | RM 0 | RM 0 |
| Offline | si | si |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el fichero int8 ocupa 8,47 MB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier CPU moderna. En navegador se acelera con WebGPU (GPU integrada o dedicada).
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo, incluidos moviles y microcontroladores con onnxruntime.
- Opciones de despliegue: onnxruntime (Python/Node), transformers.js (navegador, WebGPU o WASM), paquete `kecil_tts` para Python.
- Latencia y throughput: ~19x tiempo real en un hilo de CPU; ~4,5x tiempo real en navegador con WebGPU; primera carga en navegador de ~7-10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idioma | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kecil-TTS Michael v0.3.1 | 7,9 M | fonemas (178 simbolos) | ms | CC-BY-4.0 | ONNX, navegador, CPU |
| Kecil-TTS Yati v0.4.1 | 7,9 M | fonemas (178 simbolos) | ms | CC-BY-4.0 | ONNX, navegador, CPU |
| Paradee-8M-v1.3 (base) | ~8 M | no disponible | no disponible | no disponible | no disponible |
| Chatterbox Multilingual | no disponible | no disponible | multilingue | no disponible | servidor |

Frente a Yati v0.4.1, la variante femenina del mismo autor, Michael ofrece una voz masculina con mas energia en altas frecuencias (0,091 frente a 0,025 por encima de 4 kHz) pero menor periodicidad (0,662 frente a 0,751) y peor CER (6,9 % frente a 5,5 % en test). Ambos comparten tamano y velocidad casi identicos. Frente a Paradee-8M-v1.3, del que deriva, Michael anade el front end de malayo y el vocoder especifico. Chatterbox Multilingual se uso para generar los datos de entrenamiento, pero no es un competidor directo por tamano ni por despliegue local.

## Limitaciones y advertencias

- La temporizacion esta limitada: los fonemas muy cortos duran al menos 75 ms; usar `speed` para una entrega mas rapida.
- Las palabras en ingles y las frases largas son los puntos debiles (ver tabla CER).
- El timbre conserva el caracter de doble conversion de voz del audio de entrenamiento (ligeramente apagado en vocales largas).
- Una unica voz masculina sintetica, sin control de emocion ni de estilo.
- Es habla sintetica: debe indicarse cuando se use.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; revisar los terminos de atribucion exigidos.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en texto fuera del dominio de entrenamiento (malayo coloquial, siglas, numeros).
- No soporta tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Variante femenina: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Repositorio/ejemplos: `examples/stream_python.py`, `examples/stream_node.mjs` (incluidos en el repo del modelo)
- Space web: no disponible como URL directa en la informacion proporcionada
