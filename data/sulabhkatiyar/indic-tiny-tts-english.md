# sulabhkatiyar/indic-tiny-tts-english

## Resumen

Indic Tiny TTS English es un modelo de síntesis de voz (text-to-speech) de dominio público desarrollado por sulabhkatiyar, diseñado específicamente para inglés indio (Indian English). Con 8,9 millones de parámetros según los pesos en safetensors (la model card declara 22,5 millones, discrepancia que conviene verificar), es un modelo extremadamente compacto orientado a inferencia en CPU y dispositivos sin GPU. Forma parte de la colección INDIC TINY TTS MODELS, que agrupa 12 modelos pequeños, uno por idioma, para 11 lenguas indias y el inglés indio.

El modelo resuelve el problema de la síntesis de voz de calidad para inglés con acento indio en entornos con recursos limitados. Según la model card, en frases de noticias de FLORES-200 obtiene un 1,08 % de tasa de error de caracteres (CER), mejor que cuatro modelos abiertos de inglés indio comparados, y en 300 frases de test retenidas logra un 2,94 % de CER. Su relevancia actual radica en que ofrece una alternativa de 22,5 M de parámetros que iguala en tasa de error a modelos hasta 42 veces más grandes, con una velocidad de 38 veces tiempo real en un solo hilo de CPU Apple M1.

El modelo lee únicamente script latino, dispone de voces femenina y masculina, y se distribuye en formatos PyTorch y ONNX Runtime. Está entrenado sobre las voces inglesas del corpus LIMMITS / SYSPIN del Indian Institute of Science, a 24 kHz, y se publica bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parámetros totales | 8.932.873 según safetensors; la model card declara 22,5 M (dato discrepante) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye en PyTorch y ONNX Runtime; no se documentan cuantizaciones) |
| Idiomas soportados | en (inglés, con acento indio; solo script latino) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es un VITS, un modelo basado en difusión, un transformer acústico o un híbrido). Lo que sí se documenta es que el modelo funciona tanto en PyTorch como en ONNX Runtime, que opera a 24 kHz y que dispone de dos voces seleccionables mediante el parámetro `voice` (`female` y `male`). El tamaño del repositorio es de 0,2 GB, coherente con un modelo de menos de 10 millones de parámetros en safetensors.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que corresponde a las voces femenina y masculina en inglés del corpus LIMMITS / SYSPIN del Indian Institute of Science, muestreado a 24 kHz. También se referencia el dataset iAkashPaul/limmits-2024. No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). No se mencionan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz a partir de texto en inglés con acento indio, en script latino.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Salida de audio a 24 kHz.
- Inferencia en CPU sin necesidad de GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en dispositivos de recursos limitados (on-device), gracias a su tamaño reducido.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step (no aplica a un modelo TTS).
- No se documentan capacidades multilingües más allá del inglés; el modelo solo lee script latino.
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Síntesis de voz en dispositivos móviles y embebidos: el modelo cabe en menos de 0,2 GB y funciona en CPU, por lo que puede integrarse en aplicaciones Android o iOS para lectura de texto sin conexión, sin depender de servicios en la nube.
- Accesibilidad y lectores de pantalla: con 38× tiempo real en un hilo de CPU M1, puede narrar contenido largo (artículos, notificaciones) con latencia baja y sin GPU, lo que lo hace adecuado para lectores de pantalla en portátiles modestos.
- Generación de audio para contenido informativo con acento indio: suitable para noticias, boletines o podcasts automatizados dirigidos a audiencias del subcontinente indio, donde el acento nativo mejora la naturalidad percibida.
- Atención al cliente automatizada por voz: puede generar respuestas habladas en inglés indio en sistemas IVR o asistentes telefónicos, donde el coste por inferencia en CPU es mínimo y no requiere infraestructura GPU.
- Pruebas y prototipado de pipelines TTS: al ser un modelo pequeño con licencia CC-BY-4.0, sirve para validar arquitecturas de síntesis, integración con ONNX Runtime o comparativas de calidad antes de escalar a modelos mayores.
- Sistemas de anuncios y señalética hablada: en entornos como estaciones, aeropuertos o comercios de India, puede generar anuncios pregrabados o dinámicos en inglés indio con una huella de hardware mínima.
- Investigación en TTS de bajos recursos: su tamaño y su licencia permisiva lo convierten en una línea base reproducible para experimentos de destilación, cuantización o evaluación de CER en inglés indio.

## Benchmarks y rendimiento

Resultados de CER (character error rate, menor es mejor) publicados en la model card:

| Modelo | Tamaño | CER FLORES-200 (%) | CER test retenido (%) |
|---|---:|---:|---:|
| **Indic Tiny TTS English** | 22,5 M | **1,08** | **2,94** |
| hexgrad/Kokoro-82M (af_heart, am_fenrir) | 81,8 M | 0,46 | 2,06 |
| ai4bharat/indic-parler-tts | 937,8 M | 1,06 | no disponible |
| AI4Bharat/Indic-TTS (en.zip) | 65,6 M | 2,09 | 6,10 |
| myshell-ai/MeloTTS-English (EN_INDIA) | 152,4 M | 3,07 | 7,99 |
| coqui/XTTS-v2 | 466,9 M | 3,60 | no disponible |
| facebook/mms-tts-eng | 29 M | 4,22 | 9,02 |
| SYSPIN/vits_English_Female + Male | 29,1 M | 14,82 | 14,01 |

En las 40 frases retenidas comparadas con modelos mayores, el modelo obtiene un 2,80 % de CER frente al 3,79 % de coqui/XTTS-v2 y el 3,22 % de ai4bharat/indic-parler-tts, diferencias no significativas según los intervalos de confianza publicados.

Velocidad declarada:

| Hardware | Configuración | Factor de tiempo real | Veces más rápido que tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 0,136 | 7× |
| Apple M1, CPU | PyTorch, 1 hilo | 0,026 | 38× |
| NVIDIA T4, GPU | PyTorch | 0,016 | 62× |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en caso de usarla, el modelo ocupa menos de 0,2 GB en pesos, por lo que cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: NVIDIA T4 (62× tiempo real según la model card), A100 o H100 para despliegues de alto throughput; RTX 4090 también válida pero sobredimensionada.
- Cabe en cualquier GPU de consumo, e incluso en CPU: 7× tiempo real en un solo hilo de Intel Xeon y 38× en un hilo de Apple M1.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,136 en CPU x86 de 1 hilo, 0,026 en M1 y 0,016 en T4; el modelo es aproximadamente 110× más rápido que indic-parler-tts en T4 según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER FLORES-200 (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS English** | 22,5 M (safetensors: 8,9 M) | en (indio) | 1,08 | CC-BY-4.0 | Hugging Face, ONNX |
| hexgrad/Kokoro-82M | 81,8 M | en (varios acentos) | 0,46 | no disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | lenguas indias + en | 1,06 | no disponible en la información | Hugging Face |
| facebook/mms-tts-eng | 29 M | en | 4,22 | no disponible en la información | Hugging Face |
| coqui/XTTS-v2 | 466,9 M | multilingüe | 3,60 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Discrepancia de tamaño: los safetensors indican 8.932.873 parámetros, mientras que la model card declara 22,5 M; conviene verificar cuál es el recuento real antes de citar cifras.
- Solo lee script latino y solo inglés con acento indio; no soporta otras escrituras ni otros idiomas.
- El CER en frases de test retenidas (2,94 %) es superior al de Kokoro-82M (2,06 %), por lo que no es el modelo de menor error en todos los conjuntos.
- Riesgo de errores de pronunciación en nombres propios, siglas, números y palabras no nativas del inglés indio; la model card no documenta un mecanismo de normalización de texto.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus de hablantes concretos (voces femenina y masculina del corpus LIMMITS/SYSPIN), la diversidad de voces es limitada a dos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia en productos derivados.
- No se documentan garantías de calidad en dominios distintos al de entrenamiento (noticias y frases de test), por lo que en producción conviene evaluar con un conjunto propio.
- La model card marca `inference: false` en los metadatos, lo que puede indicar que el widget de Hugging Face no está habilitado, no que el modelo no sea inferible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-english
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset LIMMITS 2024: https://huggingface.co/datasets/iAkashPaul/limmits-2024
- Modelo comparable Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo comparable indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparable MeloTTS-English: https://huggingface.co/myshell-ai/MeloTTS-English
- Modelo comparable XTTS-v2: https://huggingface.co/coqui/XTTS-v2
- Modelo comparable mms-tts-eng: https://huggingface.co/facebook/mms-tts-eng
- Repositorio Indic-TTS de AI4Bharat: https://github.com/AI4Bharat/Indic-TTS
