# remixerdec/Chotu-TTS-v0.3-GGUF

## Resumen

Chotu-TTS-v0.3-GGUF es la conversión a formato GGUF del modelo de síntesis de voz Chotu-TTS v0.3, desarrollado originalmente por KingNish y portado a C++/GGML por el usuario remixerdec para su ejecución en el runtime NanoVoice.cpp. Se trata de un modelo TTS en streaming de muy pequeño tamaño (806K parámetros entrenados, 882K contados por el Hub incluyendo tablas fijas) que genera audio a 24 kHz con ocho voces en inglés, sin necesidad de Python, ONNX Runtime, spaCy ni eSpeak en inferencia.

El modelo está diseñado específicamente para edge AI y microcontroladores, con soporte declarado para ESP32-S3. Su relevancia radica en que demuestra que es posible ejecutar síntesis de voz de calidad razonable (UTMOS 4.18-4.38) en dispositivos con recursos muy limitados, con pesos que ocupan entre 0,42 MB (Q2_K) y 3,53 MB (F32). La arquitectura combina un transformer con pesos compartidos que predice duraciones y características acústicas, seguido de una red ConvNeXt y un vocoder source-filter de pulso y ruido basado en FFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos (predicción de duraciones y features acústicas) + ConvNeXt + vocoder source-filter pulso-ruido basado en FFT |
| Parametros totales | 806K entrenados (882K contados por el Hub, incluyendo 76K valores fijos de tablas del vocoder, frecuencias RoPE y estadísticas); la model card upstream indica 792K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por fonemas; commit de 8 fonemas por llamada en upstream, hasta 32 en NanoVoice, con 8 de lookahead) |
| Tipos de cuantizacion | F32 (lossless), Q8_0, Q4_0 calibrado, Q2_K calibrado (encoder y capas más sensibles en Q4_0) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería ggml); el modelo original upstream se distribuye solo en ONNX |

## Arquitectura y entrenamiento

Chotu-TTS es un modelo de streaming: cada llamada confirma una secuencia de fonemas y lee los 8 siguientes como lookahead, de modo que las frases largas empiezan a reproducirse antes de terminar de procesarse. El núcleo es un transformer con pesos compartidos que predice duraciones y características acústicas; a continuación, una red ConvNeXt pequeña alimenta un vocoder source-filter de pulso y ruido construido sobre una FFT. El modelo incluye ocho voces de 224 floats cada una (af_heart, af_bella, af_nicole y otras cinco).

La conversión a GGUF es lossless desde el export fp32 ONNX fijado: los mismos pesos con nombres estables y matrices almacenadas en formato `[out, in]`. El port en C++ coincide con ONNX Runtime en torno a 1e-6 en cada tensor de la red. La ruta de duración (embedding de fonemas, encoder y cabeza de duración) se mantiene en F16 porque las duraciones se redondean a frames enteros. Las cuantizaciones Q4_0 y Q2_K son calibradas: los códigos y escalas se eligen para minimizar el error de salida de cada capa sobre entradas grabadas, no el error de redondeo propio de cada peso. Q2_K mantiene el encoder y sus cuatro capas más sensibles en Q4_0. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con ocho voces seleccionables (af_heart, af_bella, af_nicole y cinco adicionales).
- Streaming de audio: reproduce antes de completar la frase gracias al esquema de commit por fonemas con lookahead.
- Inferencia completamente local sin dependencias de Python, ONNX Runtime, spaCy ni eSpeak.
- Ejecución en CPU y en microcontroladores (ESP32-S3 declarado).
- Lexicón de pronunciación externo (`lexicon.alx`, 8,25 MB) leído bajo demanda y no cargado en RAM.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 0,42 MB en Q2_K y puede ejecutarse en un ESP32-S3 para dar respuestas habladas a comandos locales sin conexión a la nube.
- Sistemas de megafonía o avisos en tiempo real: el streaming por fonemas permite iniciar la reproducción antes de completar la frase, adecuado para anuncios dinámicos en transporte o comercio.
- Interfaces de accesibilidad en hardware de bajo coste: lectura de texto en pantalla para dispositivos con CPU modesta, sin necesidad de instalar runtimes pesados.
- Prototipado de agentes conversacionales en local: combinado con un LLM pequeño en la misma máquina, sirve para ciclos de voz completos sin salir del dispositivo.
- Juguetes interactivos y dispositivos IoT: ocho voces permiten personalizar la identidad sonora del producto con un coste de almacenamiento mínimo.
- Pruebas de integración continua de pipelines de audio: el tamaño reducido (0,42-3,53 MB) permite versionar los pesos en repositorios y ejecutar tests de síntesis en runners sin GPU.
- Educación y demos técnicas: útil para ilustrar inferencia TTS en microcontroladores en cursos de edge AI.

## Benchmarks y rendimiento

| Fichero | Contenido | Tamano | UTMOS | Feature SNR | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f32` | Conversión F32 lossless, ocho voces | 3,53 MB | 4,379 | lossless | 0 de 110 | 1,32 dB | 0,680 | 11,39 Hz | 0,844 |
| `q8_0` | Q8_0, ruta de duración en F16 | 1,16 MB | 4,377 | 44,6 dB | 0 de 110 | 1,31 dB | 0,678 | 11,11 Hz | 0,844 |
| `q4_0` | Q4_0 calibrado, ruta de duración en F16 | 0,75 MB | 4,354 | 28,4 dB | 0 de 110 | 1,35 dB | 0,696 | 11,03 Hz | 0,836 |
| `q2_k` | Q2_K calibrado, encoder y salida en Q4_0 | 0,42 MB | 4,180 | 17,2 dB | 14 de 110 | 1,62 dB | 0,809 | 13,08 Hz | 0,790 |

Las métricas UTMOS (UTMOS22 strong), MCD, Mel80 L1 y F0 se miden sobre las ocho muestras de voz frente a las muestras del modelo original del mismo texto; el modelo original reporta un UTMOS medio de 4,348. Feature SNR y duraciones se miden frente a F32 sobre las llamadas de test; un fonema dentro del redondeo F16 de un límite de frame no cuenta como cambiado.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,42 MB (Q2_K) y 3,53 MB (F32) de pesos; el runtime expande filas cuantizadas a scratch durante la multiplicación, por lo que el consumo de pesos se aproxima al tamaño del fichero.
- GPU recomendadas: no es necesario GPU; el modelo está orientado a CPU y microcontroladores. No se han publicado requisitos específicos de GPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con holgura extrema, así como en CPU de gama baja y en ESP32-S3.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo declara inferencia TTS en tiempo real en ESP32-S3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chotu-TTS-v0.3-GGUF | 806K entrenados (882K contados) | No disponible | UTMOS 4,18-4,38 | Apache-2.0 | GGUF en Hugging Face; runtime NanoVoice.cpp |
| Chotu-TTS-v0.3 (upstream) | 792K | No disponible | UTMOS medio 4,348 | Apache-2.0 | Solo ONNX en Hugging Face |
| Otros modelos TTS ligeros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- La cuantización Q2_K degrada notablemente las métricas: 14 de 110 duraciones cambian, Feature SNR baja a 17,2 dB y UTMOS cae a 4,180 frente a 4,379 en F32.
- El campo `inference: false` en la model card indica que la inferencia gestionada de Hugging Face no está habilitada; requiere el runtime NanoVoice.cpp.
- El lexicón de pronunciación `lexicon.alx` (8,25 MB) no está incluido en el tamaño del modelo y debe gestionarse aparte; se lee bajo demanda.
- Riesgo de alucinación y sesgos: no se ha publicado información sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo upstream.
- No se dispone de información sobre latencia, throughput ni estabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/remixerdec/Chotu-TTS-v0.3-GGUF
- Modelo base upstream: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantización: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_chotu.py
- Comunidad (Telegram): https://t.me/genaimon
