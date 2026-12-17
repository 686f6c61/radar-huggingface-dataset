# remixerdec/Chotu-TTS-v0.3-GGUF

## Resumen
Chotu-TTS-v0.3-GGUF es la conversion a formato GGUF del modelo de sintesis de voz Chotu-TTS v0.3, desarrollado originalmente por KingNish y convertido por remixerdec para el runtime C++/GGML NanoVoice.cpp. Se trata de un modelo de texto a voz (TTS) en ingles, de tamano muy reducido (aproximadamente 806 000 parametros, 881 955 segun los metadatos del Hub), disenado para ejecutarse en CPU y en dispositivos de borde, incluyendo microcontroladores como el ESP32, sin necesidad de ONNX Runtime, Python, spaCy ni eSpeak en inferencia.

El modelo es de tipo streaming: cada llamada compromete una secuencia de fonemas y lee los 8 siguientes como lookahead, de modo que las frases largas empiezan a reproducirse antes de terminar de generarse. Soporta ocho voces en ingles a 24 kHz y se distribuye en cuatro cuantizaciones (f32, q8_0, q4_0 y q2_k) con tamanos que van de 3,53 MB a 0,42 MB, lo que lo hace relevante para despliegues locales con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos atados para prediccion de duraciones y caracteristicas acusticas, seguido de una red ConvNeXt pequena que controla un vocoder source-filter de pulso y ruido basado en FFT |
| Parametros totales | 881 955 (metadatos del Hub); la model card menciona 806K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por fonemas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | f32 (sin perdida), q8_0, q4_0 calibrado, q2_k calibrado (encoder y capas de salida en Q4_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ggml); modelo base original en ONNX |

## Arquitectura y entrenamiento
Chotu-TTS v0.3 es un modelo de sintesis de voz en streaming. Un transformer con pesos atados predice duraciones y caracteristicas acusticas; a continuacion, una red ConvNeXt pequena impulsa un vocoder source-filter de pulso y ruido construido sobre una FFT. El modelo original se publico unicamente en ONNX por KingNish bajo licencia Apache-2.0. La version GGUF es una conversion sin perdida del export fp32 fijado, con matrices almacenadas en formato `[out, in]`; el port en C++ coincide con ONNX Runtime en torno a 1e-6 en cada tensor de red.

Las cuantizaciones q4_0 y q2_k estan calibradas: los codigos y escalas se eligen para minimizar el error de salida de cada capa sobre entradas grabadas, no el error de redondeo de cada peso. La ruta de duracion (embedding de fonemas, encoder y cabeza de duracion) permanece en F16 porque las duraciones se redondean a frames enteros. q2_k mantiene el encoder y sus cuatro capas mas sensibles en Q4_0. El runtime conserva los bloques cuantizados en memoria y expande filas a scratch durante la multiplicacion, por lo que los pesos ocupan aproximadamente el tamano del archivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Sintesis de voz en ingles a 24 kHz con ocho voces (af_heart, af_bella, af_nicole y otras cinco no listadas en la informacion disponible).
- Generacion en streaming: compromete hasta 32 fonemas por llamada en NanoVoice.cpp (8 en el modelo original) con 8 fonemas de lookahead, permitiendo reproduccion temprana de frases largas.
- Ejecucion local en CPU sin dependencias de Python, ONNX Runtime, spaCy ni eSpeak.
- Despliegue en dispositivos de borde y microcontroladores (etiqueta esp32).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni vision; es exclusivamente un modelo de texto a voz.

## Casos de uso
- Asistentes de voz embebidos en microcontroladores: con 0,42 MB en q2_k o 0,75 MB en q4_0, el modelo cabe en la memoria de un ESP32 y permite generar avisos hablados en ingles sin conexion ni servicios en la nube.
- Interfaces de accesibilidad en dispositivos de bajo coste: lectura en voz alta de notificaciones o mensajes en ingles en pantallas y dispositivos con CPU limitada, aprovechando que no requiere ONNX Runtime ni Python.
- Sistemas de megafonia o avisos en tiempo real: el modo streaming con lookahead de 8 fonemas permite iniciar la reproduccion antes de completar la frase, adecuado para anuncios dinamicos en comercios o transporte.
- Prototipado rapido de aplicaciones TTS en C++: el runtime NanoVoice.cpp y los pesos GGUF permiten integrar sintesis de voz en aplicaciones nativas sin cadena de dependencias Python.
- Juguetes y dispositivos interactivos: las ocho voces en ingles permiten dar respuestas habladas variadas a un coste de almacenamiento inferior a 4 MB en f32.
- Evaluacion de cuantizacion en modelos TTS: los datos de UTMOS, SNR y MCD por cuantizacion permiten comparar el impacto de f32, q8_0, q4_0 y q2_k en calidad de voz para decidir el compromiso tamano/calidad en produccion.

## Benchmarks y rendimiento
La model card incluye metricas de calidad de voz por cuantizacion medidas sobre las ocho muestras de voz, comparadas con las muestras originales del modelo del mismo texto. El modelo original reporta un UTMOS medio de 4.348 en esas muestras.

| Archivo | Contenido | Tamano | UTMOS | SNR de caracteristicas | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| f32 | Conversion F32 sin perdida, ocho voces | 3.53 MB | 4.379 | sin perdida | 0 de 110 | 1.32 dB | 0.680 | 11.39 Hz | 0.844 |
| q8_0 | Q8_0, ruta de duracion en F16 | 1.16 MB | 4.377 | 44.6 dB | 0 de 110 | 1.31 dB | 0.678 | 11.11 Hz | 0.844 |
| q4_0 | Q4_0 calibrado, ruta de duracion en F16 | 0.75 MB | 4.354 | 28.4 dB | 0 de 110 | 1.35 dB | 0.696 | 11.03 Hz | 0.836 |
| q2_k | Q2_K calibrado, encoder y salida en Q4_0 | 0.42 MB | 4.180 | 17.2 dB | 14 de 110 | 1.62 dB | 0.809 | 13.08 Hz | 0.790 |

La SNR de caracteristicas y las duraciones se miden frente a F32 en las llamadas de test; un fonema dentro del redondeo F16 de un limite de frame no cuenta como cambiado.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el sentido habitual; los pesos ocupan aproximadamente el tamano del archivo (de 0,42 MB en q2_k a 3,53 MB en f32), mas el lexicon.alx de 8,25 MB que se lee bajo demanda y no se carga en RAM.
- GPU recomendadas: no se requiere GPU; el modelo esta disenado para CPU y dispositivos de borde.
- Cabe en GPU consumer y en microcontroladores: si, gracias a su tamano inferior a 4 MB en todas las cuantizaciones; la etiqueta esp32 indica compatibilidad con microcontroladores.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base KingNish/Chotu-TTS-v0.3 en formato ONNX, con un UTMOS medio de 4.348 en las ocho muestras, frente a 4.379 del f32 GGUF y 4.180 del q2_k.

| Modelo | Parametros | Contexto | UTMOS | Licencia | Formato |
|---|---:|---|---:|---|---|
| Chotu-TTS-v0.3-GGUF (f32) | ~806K-882K | No disponible | 4.379 | Apache-2.0 | GGUF |
| Chotu-TTS-v0.3-GGUF (q2_k) | ~806K-882K | No disponible | 4.180 | Apache-2.0 | GGUF |
| Chotu-TTS-v0.3 (original) | ~806K-882K | No disponible | 4.348 | Apache-2.0 | ONNX |

## Limitaciones y advertencias
- Solo soporta ingles; no hay capacidades multilingues.
- El modelo es exclusivamente TTS: no genera texto, codigo ni razonamiento, y no soporta tool calling ni agentes.
- La cuantizacion q2_k degrada la calidad de forma apreciable: UTMOS baja a 4.180, la SNR de caracteristicas cae a 17,2 dB y 14 de 110 duraciones cambian respecto a F32.
- El lexicon.alx (8,25 MB) se lee bajo demanda; su disponibilidad es necesaria para la pronunciacion correcta.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base original es de KingNish y cualquier redistribucion debe respetar las condiciones de dicha licencia.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (no aplica en el sentido de generacion de texto, aunque si la pronunciacion incorrecta de palabras fuera del lexicon) ni latencia en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria extensa.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/remixerdec/Chotu-TTS-v0.3-GGUF
- Modelo base original: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantizacion: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_chotu.py
- Perfil del autor original: https://huggingface.co/KingNish
- Canal de noticias del conversor: https://t.me/genaimon
