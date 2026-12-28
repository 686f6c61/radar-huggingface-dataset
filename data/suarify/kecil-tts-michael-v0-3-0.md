# Suarify/kecil-tts-michael-v0.3.0

## Resumen

Kecil-TTS Michael v0.3.0 es un modelo de sintesis de voz (text-to-speech) en bahasa melayu con voz masculina, desarrollado por Suarify, que ocupa 8,5 MB en un unico fichero ONNX. Deriva del modelo base Paradee-8M v1.3 de Sahil Mahendrakar y ha sido entrenado como estudiante de 7,9 millones de parametros sobre 1.261 clips de audio malayo (87 minutos) generados con Chatterbox Multilingual y convertidos de voz.

Su relevancia radica en el despliegue extremo: el modelo corre en una pestana de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos fuera del dispositivo. La version v0.3.0 es la primera exportada desde los checkpoints reales de entrenamiento, lo que corrige los problemas de temporizacion de las versiones anteriores (vocales sostenidas de 400 ms frente a fonemas reales de 1-8 frames).

Es el hermano masculino de Kecil-TTS Yati v0.4.1 (voz femenina). Genera audio mono a 24 kHz con una entrada de `input_ids` y un parametro `speed`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal de sintesis de voz tipo student, con front end fonetico basado en reglas y vocabulario de 178 simbolos; no se detalla la arquitectura interna exacta (no disponible) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, no por tokens de texto) |
| Tipos de cuantizacion | ONNX int8 (fichero `onnx/model_quantized.onnx`, 8,47 MB); pesos exportados en precision completa antes de la cuantizacion |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malaya |
| Licencia | Apache-2.0 (los lexicos `lexicon_e.json` derivan de Wiktionary y son CC BY-SA 4.0) |
| Formato de pesos | ONNX (opset 17, compatible con WebGPU, sin operadores float64) |

## Arquitectura y entrenamiento

El pipeline parte de un front end de texto-a-fonemas basado en reglas para malayo (`kecil_tts/`, portado a `js/`), que convierte la entrada en fonemas dentro de un vocabulario de 178 simbolos. La entrada al modelo es `input_ids` (int64 `[1,T]`) mas `speed` (float32 `[1]`). El modelo es un student de 8 M parametros entrenado en una T4: decoder 16.000 pasos (continuado desde el decoder de Yati v0.4) y lado de texto unos 8.000 pasos efectivos, con seleccion de checkpoint basada en duracion y reconocimiento.

Los datos de entrenamiento son 1.261 clips de malayo (87 minutos) generados con Chatterbox Multilingual y convertidos a la voz masculina; 767 de ellos se regeneraron dos veces con seleccion basada en CER (character error rate). El camino de sintesis incluye 128 armonicos, ruido de respiracion enmascarado entre parciales, 22 ms de hangover para consonantes, suavizado de ganancia de ruido en 3 frames y un shelf de aire de +3 dB por encima de 6,5 kHz. En v0.3.0 se anaden +4.000 pasos de decoder y +4.500 de texto sobre el conjunto fusionado (perdida espectral en held-out de 2,545 a 2,497) y un clamp de temporizacion de 75-200 ms por fonema.

## Capacidades

- Generacion de voz masculina en bahasa melayu a 24 kHz mono.
- Entrada por fonemas con control de velocidad (`speed`).
- Ejecucion en navegador mediante transformers.js (WebGPU o WASM) y en Python/Node con ONNX Runtime.
- Despliegue offline: un unico fichero, funciona sin internet en Python/Node; en navegador requiere carga inicial y luego queda cacheado.
- Procesamiento local: nada sale del dispositivo.
- No dispone de control de emocion, estilo ni de multi-voz; una sola voz sintetica.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo de texto).

## Casos de uso

- Narracion en aplicaciones web offline: integrar el ONNX en una pestana con transformers.js para leer texto malayo sin backend, aprovechando que funciona con WebGPU (~4,5x tiempo real) o WASM y sin salida de datos.
- Asistentes de voz para dispositivos embebidos o con poca CPU: con ~19x tiempo real en un solo hilo de onnxruntime, cabe en Raspberry Pi o microcontrolador con CPU moderada para respuestas cortas en malayo.
- Accesibilidad y lectura de pantalla en malayo: generar audio para lectores de pantalla o interfaces de accesibilidad en aplicaciones locales o navegador, con la ventaja de ser un fichero de 8,47 MB.
- Sistemas de megafonia y avisos en comercios o transporte en Malasia: anuncios cortos de sala o estacion generados en local con coste de inferencia cero (sin API ni servidor).
- Prototipado de interfaces de voz para desarrolladores que testean UX en malayo antes de contratar un servicio TTS de pago.
- Educacion y aprendizaje de malayo: ejercicios de pronunciacion generando audio de referencia local, con control de velocidad mediante el parametro `speed` (respetando que es voz sintetica y debe declararse como tal).
- Contenido multimedia de bajo coste: locuciones de pruebas en proyectos de video, podcastircos o juegos en malayo, con inferencia gratuita y offline; el autor indica coste de inferencia RM 0.

## Benchmarks y rendimiento

Datos de reconocimiento (ASR large-v3, character error rate; menor es mejor). Medidos sobre los pesos desde los que continua la version (checkpoint C4); los pesos exactos de v0.3.0 no se habian re-evaluado a 2026-11-17:

| Modelo | Test (200 frases) | Held-out (60 frases) | Porcentaje <= 8% CER (test) |
|---|---|---|---|
| Michael v0.2 (antes de datos C4) | 8,7% / 14,3% | 7,1% / 14,3% | 49% |
| Michael C4 -> v0.3.0 | 6,9% / 10,6% | 2,2% / 8,2% | 55% |
| Yati v0.4 (femenina, referencia) | 5,5% / 9,5% | 4,8% / 8,5% | 68% |

Mediana / media acotada. El propio reconocedor falla aproximadamente el 9% de los caracteres de los clips de entrenamiento, por lo que ningun modelo obtiene 0.

Textura de sonido (6 frases, misma sesion de liberacion):

| Metrica | Objetivos de referencia Chatterbox | Yati v0.4.1 | Michael v0.2.2 | Michael v0.3.0 |
|---|---|---|---|---|
| Periodicidad (claridad de tono) | 0,699 | 0,751 | 0,634 | 0,662 |
| Planitud espectral 2-6 kHz | 0,621 | 0,597 | 0,470 | 0,440 |
| Energia por encima de 4 kHz | 0,080 | 0,025 | 0,095 | 0,091 |
| Energia por encima de 7 kHz | no disponible | 0,003 | 0,043 | 0,043 |

| Aspecto | Michael v0.3.0 | Yati v0.4.1 |
|---|---|---|
| Tamano | 8,47 MB | 8,46 MB |
| Parametros | 7,9 M | 7,9 M |
| Velocidad CPU (1 hilo onnxruntime) | ~19x tiempo real | ~21x tiempo real |
| Velocidad navegador (WebGPU) | ~4,5x tiempo real | ~4-5x tiempo real |
| Primera carga en navegador | ~7-10 s | ~7-10 s |
| Coste de entrenamiento GPU | ~15 min T4 para +4.000/+4.500 pasos; ~35 min T4 para base 12.000/7.500 pasos | ~60 min T4 base |
| Coste de inferencia | RM 0 | RM 0 |

## Requisitos de hardware

- VRAM: el unico fichero pesa 8,47 MB en int8; la inferencia en CPU no requiere VRAM y en WebGPU la huella es minima (no se publica cifra exacta).
- GPU recomendadas: no se requieren GPU; funciona en cualquier GPU con WebGPU para navegador. El entrenamiento original se hizo en T4.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo corre en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime en Python/Node (un hilo CPU ~19x tiempo real), transformers.js en navegador (WebGPU o WASM), rueda Python `kecil_tts_8m-0.3.0-py3-none-any.whl`. Ejemplos `examples/stream_python.py` y `examples/stream_node.mjs`.
- Latencia y throughput: ~19x tiempo real en CPU con 1 hilo; ~4,5x tiempo real en navegador con WebGPU; primera carga en navegador de ~7-10 s (cacheada despues).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Michael v0.3.0 | 7,9 M | 8,47 MB | fonemas (178 simbolos) | Apache-2.0 | Hugging Face, ONNX |
| Kecil-TTS Yati v0.4.1 (misma familia, voz femenina) | 7,9 M | 8,46 MB | fonemas | Apache-2.0 | Hugging Face |
| Paradee-8M v1.3 (modelo base) | 8 M aprox. | no disponible | no disponible | no disponible | Hugging Face (sahilmahendrakar) |
| Chatterbox Multilingual (generador de datos de entrenamiento) | no disponible | no disponible | no disponible | no disponible | Resemble AI |

Alternativas directas del mismo tamano para TTS en malayo no estan documentadas en la informacion disponible; dentro de la familia, Michael v0.3.0 tiene CER peor que Yati v0.4 (6,9%/10,6% frente a 5,5%/9,5% en test) pero mayor energia en altas frecuencias (0,091 frente a 0,025 por encima de 4 kHz) y menor periodicidad (0,662 frente a 0,751).

## Limitaciones y advertencias

- La temporizacion esta fijada por clamp: fonemas muy cortos duran como minimo 75 ms; usar `speed` para acelerar la entrega.
- Las palabras en ingles y las frases largas son puntos debiles (ver tabla CER).
- El timbre conserva el caracter de doble conversion de voz del audio de entrenamiento (ligeramente apagado en vocales largas) y es menos periodico que Yati.
- Una sola voz masculina sintetica, sin control de emocion ni estilo.
- Es voz sintetica: el autor pide indicarlo explicitamente al usarla.
- Sin garantia: el modelo y sus salidas se ofrecen "AS IS", sin garantia de ningun tipo, expresa o implicita; Suarify no ofrece cobertura de responsabilidad.
- Los lexicos `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` derivan de Wiktionary y estan bajo CC BY-SA 4.0, no Apache-2.0; revisar cumplimiento si se redistribuyen.
- Los benchmarks de reconocimiento corresponden al checkpoint C4, no se habian re-evaluado sobre los pesos exactos de v0.3.0.
- No dispone de mecanismos de control estilistico ni de deteccion de contenido; el texto de entrada debe preprocesarse con el front end de reglas del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.0
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Hermano femenino: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Rueda Python: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.0/resolve/main/dist/kecil_tts_8m-0.3.0-py3-none-any.whl
- Creditos citados en la model card: Paradee-8M (Sahil Mahendrakar), Kokoro-82M (hexgrad), Chatterbox Multilingual (Resemble AI), misaki, WikiPron, g2p-id, Tatoeba y Wikipedia en malayo.
