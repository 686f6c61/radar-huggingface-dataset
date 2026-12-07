# sulabhkatiyar/indic-tiny-tts-hindi

## Resumen

Indic Tiny TTS: Hindi es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por sulabhkatiyar, pensado para inferencia en CPU y dispositivos de bajos recursos. Con 8,9 millones de parámetros según los pesos en safetensors (la model card declara 22,5 M), ofrece dos voces (femenina y masculina) y lee directamente escritura devanagari. Forma parte de la colección Indic Tiny TTS Models, compuesta por 12 modelos pequeños, uno por idioma, para 11 lenguas indias y el inglés indio.

El modelo resuelve el problema de la síntesis de voz en hindi sin depender de GPU: según el autor, sintetiza 38 veces más rápido que el tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo x86, tanto con PyTorch como con ONNX Runtime. En la evaluación con frases de noticias de FLORES-200 obtiene un CER del 1,64 %, mejor que cuatro modelos abiertos de hindi comparados y equivalente a uno de mayor tamaño.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva (CC BY 4.0) y calidad competitiva frente a modelos de cientos de millones de parámetros, lo que lo hace adecuado para despliegues en producción de bajo coste, aplicaciones móviles y sistemas de lectura en hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; pesos en PyTorch y ONNX) |
| Parametros totales | 8.933.641 según safetensors; la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se trata de un modelo TTS neuronal de muy pequeño tamaño (8,9 M de parámetros en safetensors) que genera audio a 24 kHz, con dos voces diferenciadas seleccionables mediante el parámetro `voice` ("female" o "male"). Los pesos se ofrecen en formato safetensors para PyTorch y en ONNX para inferencia con ONNX Runtime.

El entrenamiento se realizó sobre el subconjunto de 8 horas por voz (`index/pilot.parquet`) del dataset sulabhkatiyar/indic-tts-mini-24k, derivado de las voces femenina y masculina en hindi de AI4Bharat Rasa a 24 kHz, a su vez extraído del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura devanagari.
- Dos voces seleccionables: femenina y masculina.
- Audio de salida a 24 kHz.
- Inferencia en CPU sin GPU, con soporte de PyTorch y ONNX Runtime.
- Ejecución en un solo hilo de CPU, lo que permite despliegue en dispositivos de bajos recursos.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de noticias y contenidos web en hindi: el modelo obtiene un CER del 1,64 % en frases de noticias de FLORES-200, por lo que es adecuado para convertir artículos o boletines en audio de forma automatizada.
- Asistentes de voz en aplicaciones móviles: al ejecutarse en CPU y en un solo hilo, puede integrarse en apps Android o iOS sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: lectura de textos en devanagari en dispositivos de bajo coste, como lectores de pantalla o dispositivos dedicados.
- Sistemas de anuncios y avisos públicos: generación de mensajes hablados en hindi para transporte, aeropuertos o servicios municipales, con dos voces para alternar locutores.
- Integración en pipelines de CI/CD para generar audiolibros o material educativo: el bajo coste computacional permite sintetizar grandes volúmenes de texto en servidores sin GPU.
- Prototipado e investigación en TTS para lenguas indias: sirve como línea base ligera y reproducible (con datasets públicos asociados) para comparar técnicas de síntesis en hindi.
- Atención al cliente automatizada en hindi: generación de respuestas habladas en sistemas IVR con latencia baja gracias a su velocidad de síntesis (factor de tiempo real de 0,026 en M1).

## Benchmarks y rendimiento

Resultados de CER (character error rate, menor es mejor) publicados en la model card.

Frases de noticias de FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,64 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,02 | mejor |
| AI4Bharat/Indic-TTS (hi.zip) | 65,6 M | 1,33 | mejor |
| hexgrad/Kokoro-82M | 81,8 M | 1,56 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,23 | peor |
| coqui/XTTS-v2 | 466,9 M | 2,37 | peor |
| facebook/mms-tts-hin | 29,1 M | 3,83 | peor |
| SYSPIN/vits_Hindi_Female + Male | 29,1 M | 5,58 | peor |

Frases de test reservadas (300 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,03 | — |
| AI4Bharat/Indic-TTS (hi.zip) | 65,6 M | 3,21 | equivalente |
| hexgrad/Kokoro-82M | 81,8 M | 3,29 | equivalente |
| rhasspy/piper-voices (hi_IN-rohan-medium) | 15,8 M | 3,80 | peor |
| rhasspy/piper-voices (hi_IN-priyamvada-medium) | 15,8 M | 4,53 | peor |
| facebook/mms-tts-hin | 29,1 M | 9,00 | peor |
| SYSPIN/vits_Hindi_Female + Male | 29,1 M | 11,82 | peor |

Comparación con modelos mayores en las mismas frases reservadas:

| Modelo | Tamano | CER, % | Resultado |
|---|---:|---:|---|
| coqui/XTTS-v2 | 466,9 M | 21,33 | peor que este modelo (3,03 %) |
| ai4bharat/IndicF5 | 350,6 M | 1,99 | equivalente (2,15 % en las mismas 40 frases) |
| ai4bharat/indic-parler-tts | 937,8 M | 2,22 | equivalente (2,15 % en las mismas 40 frases) |

Velocidad de síntesis:

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU, Kaggle) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1 (portatil, CPU) | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa unos 0,2 GB en el repositorio, por lo que la inferencia en CPU necesita muy poca memoria (del orden de cientos de MB).
- GPU recomendadas: no necesarias; con GPU, una NVIDIA T4 ya ofrece 62 veces el tiempo real.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de portátil o servidor.
- Opciones de despliegue: PyTorch y ONNX Runtime; también es compatible con el ecosistema de Hugging Face (pipeline text-to-speech).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo x86 y 0,026 en un hilo de Apple M1; 37 veces más rápido que coqui/XTTS-v2 en CPU y unas 110-170 veces más rápido que indic-parler-tts e IndicF5 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 8,9 M / 22,5 M | no disponible | 1,64 % | CC BY 4.0 | Hugging Face |
| hexgrad/Kokoro-82M | 81,8 M | no disponible | 1,56 % | no disponible en la informacion | Hugging Face |
| facebook/mms-tts-hin | 29,1 M | no disponible | 3,83 % | no disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | no disponible | 2,23 % | no disponible en la informacion | Hugging Face |
| coqui/XTTS-v2 | 466,9 M | no disponible | 2,37 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo soporta hindi; no se documentan otros idiomas.
- No se detallan sesgos conocidos ni la composición demográfica de las voces de entrenamiento (AI4Bharat Rasa), por lo que pueden existir sesgos de pronunciación o prosodia no evaluados.
- Riesgo de errores de pronunciación en palabras fuera del dominio de entrenamiento (8 horas por voz), especialmente en nombres propios, siglas y términos técnicos.
- El CER en frases reservadas (3,03 %) es superior al de FLORES-200 (1,64 %), lo que indica variabilidad según el dominio del texto.
- No se documentan limitaciones de longitud de contexto ni de número máximo de caracteres por síntesis.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- La discrepancia entre los parámetros declarados en la model card (22,5 M) y los pesos reales (8,9 M) debe tenerse en cuenta al planificar recursos.
- No se especifican cuantizaciones disponibles más allá de los formatos safetensors y ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset indic-tts-mini-24k: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset indic-tts-multilingual-prepared: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
