# sulabhkatiyar/indic-tiny-tts-kannada

## Resumen

Indic Tiny TTS: Kannada es un modelo de síntesis de voz (text-to-speech) para el idioma kannada, desarrollado por el usuario independiente sulabhkatiyar como parte de la colección Indic Tiny TTS Models, que agrupa doce modelos minúsculos, uno por idioma, para once lenguas indias y el inglés indio. El modelo convierte texto en escritura kannada en audio de 24 kHz con dos voces (femenina y masculina), y su propuesta central es la eficiencia: con solo 8,9 millones de parámetros en los pesos safetensors (la model card cita 22,5 millones de parámetros totales) y un repositorio de 0,2 GB, está diseñado para inferencia en CPU y en dispositivo, sin necesidad de GPU.

El problema que resuelve es el coste de despliegue de la síntesis de voz en lenguas de bajos recursos: los modelos multilingües grandes como indic-parler-tts (937,8 M de parámetros) o IndicF5 (350,6 M) ofrecen buena calidad pero son caros de ejecutar. Este modelo logra una tasa de error de caracteres (CER) de 1,05 % en frases de noticias de FLORES-200 y de 3,66 % en un conjunto de test reservado, resultados comparables a modelos hasta 42 veces más grandes según las mediciones del autor, con una velocidad de 38 veces tiempo real en un hilo de CPU Apple M1.

Es relevante ahora porque demuestra que la calidad de TTS para lenguas indias puede alcanzar niveles competitivos con arquitecturas muy pequeñas y despliegue en CPU, lo que habilita aplicaciones de accesibilidad, lectura de pantalla y asistentes de voz en dispositivos de gama baja. El modelo se distribuye con licencia CC-BY-4.0 y formatos PyTorch y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS tipo VITS, inferido de las comparativas con otros modelos VITS; no confirmado en la informacion) |
| Parametros totales | 8.933.897 en safetensors; la model card cita 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kannada (kn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | femenina y masculina (`voice="female"` / `voice="male"`) |
| Script de entrada | escritura kannada |
| Tamano del repositorio | 0,2 GB |
| Descargas | 465 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Las comparativas de la model card lo sitúan frente a modelos de la familia VITS (vits_rasa_13, vits_Kannada_Female/Male, VITS-OpenBible-Kannada), lo que sugiere una arquitectura de síntesis extremo a extremo de ese tipo, pero el autor no lo confirma explícitamente. El dato de parametros es inconsistente: los pesos safetensors suman 8.933.897 parámetros, mientras que la model card declara 22,5 millones; la ficha recoge ambos sin resolver la discrepancia.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que combina la voz masculina de AI4Bharat Rasa (derivada de sulabhkatiyar/indic-tts-multilingual-prepared) y la voz femenina del corpus LIMMITS / SYSPIN, todo a 24 kHz. Los datasets de origen citados son ai4bharat/Rasa e iAkashPaul/limmits-2024. No se especifican el número de tokens, horas de audio, composición exacta del dataset ni si hubo etapas de RLHF o ajuste fino preferencial; tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz a partir de texto en escritura kannada, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina y masculina.
- Inferencia en CPU sin GPU, con PyTorch o ONNX Runtime.
- Ejecución en dispositivo (on-device) gracias a su tamano reducido (repositorio de 0,2 GB).
- Rendimiento en tiempo real: 38× tiempo real en un hilo de CPU Apple M1 y 7× en un hilo de CPU x86.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de TTS.
- No tiene capacidades de visión, audio de entrada ni modo de razonamiento (thinking).
- Multilingüismo limitado al kannada; no se documentan otras lenguas.

## Casos de uso

- Lectura de pantalla y accesibilidad: el modelo puede narrar en kannada el contenido de aplicaciones y sitios web en dispositivos de gama baja, ya que funciona en CPU a 7× tiempo real en x86 y no requiere GPU.
- Asistentes de voz integrados en aplicaciones móviles: con un repositorio de 0,2 GB y formato ONNX, puede empaquetarse dentro de una app Android o iOS para respuestas habladas sin conexión.
- Sistemas de anuncios públicos y megafonía: generación de avisos en kannada para estaciones, aeropuertos o comercios, con dos voces para alternar locuciones.
- Audiolibros y contenido educativo: conversión de textos largos en kannada a audio con una velocidad de 38× tiempo real en M1, lo que permite procesar horas de texto en minutos.
- Integración en pipelines de atención al cliente: respuestas pregrabadas o dinámicas en kannada para IVR y chatbots telefónicos, donde el coste por inferencia en CPU es mínimo.
- Prototipado e investigación en TTS para lenguas indias: al ser un modelo pequeño con licencia CC-BY-4.0 y datasets públicos, sirve como base para experimentos de ajuste fino o comparación de arquitecturas.
- Dispositivos IoT y embedded: síntesis de voz local en hardware con recursos limitados, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de tasa de error de caracteres (CER, menor es mejor) publicados por el autor. En FLORES-200 (100 frases de noticias):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,05 | — |
| ai4bharat/IndicF5 | 350,6 M | 0,70 | mejor el suyo |
| Sammy-Mohan/Kokoro-82M-Kannada | 131,4 M | 0,96 | equivalente |
| AI4Bharat/Indic-TTS (kn.zip) | 65,6 M | 1,23 | equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 1,78 | mejor este modelo |
| SYSPIN/vits_Kannada_Female + Male | 29,1 M | 2,13 | mejor este modelo |
| ai4bharat/indic-parler-tts | 937,8 M | 2,30 | mejor este modelo |
| facebook/mms-tts-kan | 29,1 M | 3,31 | mejor este modelo |
| multilingual-tts/VITS-OpenBible-Kannada | 29,1 M | 5,90 | mejor este modelo |

En conjunto de test reservado (299 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,66 | — |
| AI4Bharat/Indic-TTS (kn.zip) | 65,6 M | 3,84 | equivalente |
| Sammy-Mohan/Kokoro-82M-Kannada | 131,4 M | 3,68 | equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 4,12 | equivalente |
| facebook/mms-tts-kan | 29,1 M | 9,42 | mejor este modelo |
| SYSPIN/vits_Kannada_Female + Male | 29,1 M | 6,16 | mejor este modelo |

Comparación con modelos grandes en las mismas frases reservadas: misma tasa de error que indic-parler-tts con 1/42 del tamano y unas 120× más rápido en T4; misma tasa que IndicF5 con 1/16 del tamano y unas 127× más rápido en T4.

Velocidad:

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| CPU Apple M1 | PyTorch, 1 hilo | 38× | 0,026 |
| GPU NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en GPU, el modelo cabe holgadamente en cualquier tarjeta con unos pocos cientos de MB libres (pesos de 8,9 M de parámetros en safetensors, repositorio de 0,2 GB).
- GPU recomendadas: NVIDIA T4 es la única documentada en las pruebas de velocidad; cualquier GPU moderna sirve, pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, aunque el caso de uso previsto es CPU.
- CPU: funciona en un solo hilo, tanto x86 (7× tiempo real) como Apple M1 (38× tiempo real).
- Opciones de despliegue: PyTorch y ONNX Runtime, según la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tamano).
- Latencia y throughput: factor de tiempo real de 0,136 en x86 de 1 hilo, 0,026 en M1 y 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M (card) / 8,9 M (pesos) | no aplica | 1,05 % | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | no aplica | 0,70 % | no disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | no aplica | 2,30 % | no disponible | Hugging Face |
| facebook/mms-tts-kan | 29,1 M | no aplica | 3,31 % | no disponible | Hugging Face |
| ai4bharat/vits_rasa_13 | 31,3 M | no aplica | 1,78 % | no disponible | Hugging Face |

El modelo destaca por su relación calidad-tamano: iguala o supera en CER a modelos de 29 a 938 millones de parámetros y solo queda por detrás de IndicF5 en el conjunto FLORES-200, aunque IndicF5 es 16 veces más grande y unas 127 veces más lento en T4 según el autor.

## Limitaciones y advertencias

- Solo soporta kannada; no es multilingüe y no acepta texto en otras lenguas o scripts.
- Es un modelo exclusivamente de TTS: no genera texto, no razona, no hace tool calling ni procesa imágenes o audio de entrada.
- La model card declara 22,5 M de parámetros, pero los pesos safetensors suman 8,9 M; conviene verificar el dato antes de dimensionar despliegues.
- La arquitectura no está documentada explícitamente; la inferencia de que es VITS se basa en las comparativas y no en una confirmación del autor.
- Riesgo de errores de pronunciación y de prosodia en textos con nombres propios, siglas, números o puntuación atípica, no evaluado en la información disponible.
- No se documentan sesgos de género, dialecto o registro; las dos voces proceden de corpus concretos (Rasa y LIMMITS/SYSPIN) y pueden reflejar sus características.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre los datos de entrenamiento de origen.
- No se han publicado métricas de naturalidad subjetiva (MOS) ni evaluaciones de robustez fuera de los conjuntos citados.
- El campo `inference: false` en los metadatos de la model card indica que la inferencia alojada en Hugging Face no está habilitada; hay que ejecutar el modelo localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingüe: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset LIMMITS 2024: https://huggingface.co/datasets/iAkashPaul/limmits-2024
- Gráfico de benchmarks FLORES-200: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada/resolve/main/assets/bench_flores.png
- Gráfico de benchmarks en test reservado: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada/resolve/main/assets/bench_rasa.png
- Gráfico comparativo con modelos grandes: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada/resolve/main/assets/bench_big.png
- Muestras de audio (voz femenina): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada/resolve/main/samples/female_1.wav y https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada/resolve/main/samples/female_2.wav
