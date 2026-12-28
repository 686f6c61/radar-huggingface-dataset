# Suarify/kecil-tts-yati-v0.4.1

## Resumen

Kecil-TTS Yati v0.4.1 es un modelo de texto a voz (TTS) en bahasa Melayu (Malasia) desarrollado por Suarify, con 7,9 millones de parametros y un unico archivo ONNX cuantizado de 8,46 MB en int8. Deriva de sahilmahendrakar/Paradee-8M-v1.3 y esta disenado para sintetizar voz femenina ("Yati") en el navegador mediante transformers.js (WebGPU o WASM) o en Python con onnxruntime sobre un solo hilo de CPU.

Su relevancia radica en el extremo bajo consumo de recursos: sintetiza a 24 kHz mono a unas 25 veces tiempo real en un hilo de CPU y unas 15 veces en una pestana de navegador con WebGPU, lo que permite TTS local sin salida de datos del dispositivo. La version 0.4.1 mantiene los pesos de v0.4 y solo modifica la exportacion ONNX para mejorar la textura de sonido (ruido de aspiracion entre parciales armonicos en lugar de superpuestos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador armonico + ruido (harmonic partials con fase aprendida y ruta de ruido de respiracion); exportado a ONNX |
| Parametros totales | 7,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada `input_ids` de hasta T = 402 ids de fonemas |
| Tipos de cuantizacion | int8 (`onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | ms (bahasa Melayu, Malasia) con palabras comunes en ingles usadas en el habla malasia |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (un unico archivo); tambien paquete wheel de Python `kecil_tts-0.4.1-py3-none-any.whl` |

Datos adicionales: salida 24 kHz mono; entradas `input_ids` (int64 `[1,T]`, ids de fonemas con un 0 en cada extremo) y `speed` (float32 `[1]`); libreria declarada transformers.js; tamano del repo 0,0 GB.

## Arquitectura y entrenamiento

El modelo es un TTS neuronal pequeno que separa la sintesis en dos componentes: una parte armonica (pitch y fase aprendida) y una parte de ruido que representa la respiracion. v0.4.1 no reentrena pesos respecto a v0.4: solo cambia la exportacion ONNX, colocando el ruido de respiracion entre los parciales armonicos y limitando la ruta de ruido "burst" rapida a tramas no sonoras. La exportacion es segura para WebGPU: sin operadores float64 (el acumulador de fase de pitch corre en float32), limites de slice de 64 bits con clamping y sin la inversion de ruido innecesaria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card indica que duplicar el habla de entrenamiento no mejoro el rendimiento con palabras en ingles, lo que apunta a una limitacion en el lado de texto/pronunciacion en ingles. Se menciona una conversion de voz a un segundo hablante (voz masculina Michael) que reutiliza la ruta de pitch y sonoridad.

## Capacidades

- Sintesis de voz en bahasa Melayu (Malasia), voz femenina Yati (voz por defecto de la demo Kecil-TTS).
- Salida de audio a 24 kHz mono con control de velocidad mediante el parametro `speed`.
- Entrada basada en ids de fonemas (no texto crudo): requiere un front-end G2P incluido en la demo web (`js/g2p/`).
- Ejecucion en navegador con transformers.js 3.x usando WebGPU si esta disponible y WASM en caso contrario.
- Ejecucion en Python con onnxruntime y numpy, sin depender del framework original.
- Ejecucion en Node (ejemplos en `examples/`).
- Incluye palabras comunes en ingles presentes en el habla malasia.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Locucion en aplicaciones web sin backend: el modelo corre en una pestana con WebGPU/WASM y 8,46 MB, de modo que el texto no sale del dispositivo del usuario.
- Sistemas de atencion al cliente en bahasa Melayu: la categoria de estilo call-centre obtiene 4,3 % de CER mediana, adecuada para mensajes de citas, facturas y entregas.
- Lectura de numeros e importes: la categoria de numeros y dinero ronda el 2,2 % de CER mediana, util para avisos de pago o confirmaciones.
- Asistentes embebidos en dispositivos con CPU limitada: 25 veces tiempo real en un solo hilo de CPU permite sintetizar respuestas largas sin GPU.
- Accesibilidad en interfaces web: narracion de textos cortos y frases de navegacion (la categoria de frases cortas obtiene 4,0 % de CER mediana).
- Generacion de avisos y prompts para telefonos automaticos: la entrada `speed` permite ajustar la velocidad de locucion por caso de uso.
- Prototipado de demos Gradio locales: el ejemplo `examples/gradio_app.py` permite levantar una interfaz de prueba con `pip install gradio`.

## Benchmarks y rendimiento

Evaluacion mediante ASR large-v3 comparando lo reconocido con el texto (CER, menor es mejor), sobre 200 frases de test en la misma sesion. Los valores de v0.4 se trasladan a v0.4.1 por compartir exactamente el pipeline de texto y duracion. El reconocedor comete alrededor de un 9 % de errores sobre los clips de entrenamiento, por lo que diferencias inferiores a 1,5 puntos son ruido.

| Categoria | n | v0.2 | v0.3 | v0.4 / v0.4.1 |
|---|---|---|---|---|
| Texto general (estilo Wikipedia, nombres, lugares) | 70 | 9,9 % / 13,1 % | 6,4 % / 11,2 % | 5,9 % / 10,2 % |
| Estilo call-centre (citas, facturas, entregas) | 60 | 5,2 % / 6,5 % | 4,9 % / 7,3 % | 4,3 % / 6,2 % |
| Numeros y dinero | 30 | 5,0 % / 6,5 % | 0 % / 5,8 % | 2,2 % / 6,0 % |
| Malayo con palabras en ingles | 20 | 18,4 % / 23,9 % | 19,2 % / 26,2 % | 17,9 % / 24,9 % |
| Preguntas | 10 | 1,7 % / 3,3 % | 0 % / 2,4 % | 0 % / 4,3 % |
| Frases cortas | 10 | 13,5 % / 15,9 % | 0 % / 15,4 % | 4,0 % / 10,2 % |
| Total | 200 | 7,5 % / 10,8 % | 5,9 % / 10,5 % | 5,5 % / 9,5 % |

Sobre un conjunto held-out independiente de 60 frases: v0.4 4,8 % / 8,5 %, v0.2 4,9 % / 8,9 %, v0.3 5,6 % / 10,3 %.

Metricas de textura comparadas con la voz de referencia Chatterbox:

| Metrica | Chatterbox ref | v0.4 | v0.4.1 |
|---|---|---|---|
| Periodicidad | 0,699 | 0,745 | 0,750 |
| Planitud espectral 2-6 kHz | 0,621 | 0,698 | 0,598 |
| Cuota de energia > 4 kHz | 0,080 | 0,040 | 0,032 |

Rendimiento: aproximadamente 25 veces tiempo real en un hilo de CPU con onnxruntime; aproximadamente 15 veces en una pestana de navegador con WebGPU (6 veces en la primera llamada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 8,46 MB en int8 y esta disenado para ejecutarse en CPU.
- GPU recomendadas: no disponible; la ejecucion objetivo es CPU o WebGPU en navegador.
- Cabe en cualquier GPU de consumo y en CPU sin GPU.
- Opciones de despliegue: onnxruntime + numpy en Python, transformers.js 3.x en navegador (WebGPU/WASM) y Node, Gradio en local (`examples/gradio_app.py`).
- Latencia y throughput: aproximadamente 25 veces tiempo real en un solo hilo de CPU (onnxruntime); aproximadamente 15 veces en navegador con WebGPU y 6 veces en la primera llamada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card menciona la voz masculina `Suarify/kecil-tts-michael-v0.2` del mismo autor y la voz de referencia Chatterbox usada para medir textura, pero sin especificaciones de parametros, contexto, licencia ni disponibilidad de esos modelos.

## Limitaciones y advertencias

- La atenuacion en alta frecuencia es heredada del entrenamiento del decodificador, no de la exportacion: aunque v0.4.1 elimina la textura "acuosa", el brillo general sigue por debajo de la referencia Chatterbox y puede quedar una cola acuosa al final de las frases.
- El punto debil son las palabras en ingles: las frases mezcladas malayo-ingles puntuan alrededor del 18 % de CER, y duplicar el habla de entrenamiento no mejoro esta cifra.
- El modelo solo cubre bahasa Melayu (Malasia) con palabras comunes en ingles; otros idiomas no estan soportados.
- Es un modelo TTS puro: no genera texto, codigo ni razonamiento.
- La entrada depende de un front-end G2P externo; los errores de ese componente afectan a la salida.
- Licencia cc-by-4.0: permite uso comercial con atribucion.
- Los numeros de CER proceden de evaluacion con ASR large-v3, cuyo propio 9 % de error sobre los clips de entrenamiento hace que diferencias inferiores a 1,5 puntos no sean significativas.
- No se dispone de informacion sobre sesgos, alucinacion o composicion del dataset de entrenamiento.
- El autor no indica cual es su marco original de entrenamiento; la inferencia depende de la exportacion ONNX o del wheel de Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Version anterior con los mismos pesos: https://huggingface.co/Suarify/kecil-tts-yati-v0.4
- Voz masculina Michael: https://huggingface.co/Suarify/kecil-tts-michael-v0.2
- Demo web (Space): https://huggingface.co/spaces/Suarify/suaradee-web
- Modelo base: sahilmahendrakar/Paradee-8M-v1.3
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1/resolve/main/dist/kecil_tts-0.4.1-py3-none-any.whl
