# sulabhkatiyar/indic-tiny-tts-odia

## Resumen

Indic Tiny TTS: Odia es un modelo de síntesis de voz (text-to-speech) específico para el idioma odia, desarrollado por sulabhkatiyar como parte de la colección INDIC TINY TTS MODELS, que agrupa doce modelos pequeños, uno por idioma, para once lenguas indias y el inglés indio. El modelo convierte texto en escritura odia en audio de 24 kHz con dos voces disponibles, femenina y masculina, y está diseñado explícitamente para ejecución en CPU y en dispositivos sin GPU.

La propuesta central es la eficiencia extrema: el modelo declara 22,5 millones de parámetros en su model card (aunque el recuento real de pesos en safetensors es de 8.933.129 parámetros), lo que lo sitúa muy por debajo de alternativas como IndicF5 (350,6 M) o indic-parler-tts (937,8 M). A pesar de ese tamaño reducido, el autor reporta una tasa de error de caracteres (CER) de 2,68 % en frases de noticias de FLORES-200 y de 3,97 % en un conjunto de test reservado, resultados que igualan o superan a modelos mucho mayores en la misma tarea.

El modelo es relevante ahora porque demuestra que la síntesis de voz de calidad aceptable para lenguas de bajos recursos puede lograrse con modelos de menos de 25 millones de parámetros que corren 38 veces más rápido que tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo de CPU x86. Está publicado con licencia CC-BY-4.0, lo que permite uso comercial con atribución, y se distribuye en formatos PyTorch y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; no se detalla en la model card) |
| Parametros totales | 8.933.129 (recuento real en safetensors); la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | odia (or) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no indica si es un transformer, un modelo basado en difusión, un VITS o una arquitectura híbrida). Lo que sí se documenta es que el modelo produce audio a 24 kHz y que dispone de dos voces, femenina y masculina, seleccionables mediante el parámetro `voice`.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de odia del corpus AI4Bharat Rasa a 24 kHz, derivado a su vez del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. No se detalla en la información disponible el número de tokens, horas de audio, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco menciona innovaciones técnicas concretas como decodificación especulativa o atención lineal; la innovación declarada es la reducción extrema del tamaño manteniendo la calidad.

## Capacidades

- Síntesis de voz a partir de texto en escritura odia, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Ejecución en CPU sin necesidad de GPU, con soporte para PyTorch y ONNX Runtime.
- Inferencia en dispositivos de bajos recursos (on-device), gracias a su tamaño reducido.
- Rendimiento en tiempo real muy superior al requerido: factor de tiempo real de 0,026 en Apple M1 y 0,136 en CPU x86.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de contenido en odia para aplicaciones de accesibilidad: el modelo puede convertir artículos, noticias o documentos en audio para personas con discapacidad visual, ejecutándose en el propio dispositivo sin depender de servicios en la nube.
- Asistentes de voz embebidos en aplicaciones móviles: al caber en CPU y requerir pocos recursos, puede integrarse en apps Android o iOS para dar respuestas habladas en odia sin conexión.
- Sistemas de navegación o avisos por voz en odia: la baja latencia (factor de tiempo real de 0,026 en M1) permite generar avisos cortos de forma instantánea en dispositivos de automoción o wearables.
- Atención al cliente automatizada en odia: el modelo puede generar respuestas habladas para sistemas IVR o chatbots telefónicos, con dos voces para adaptarse al contexto o al usuario.
- Generación de audiolibros y contenido educativo: la velocidad de síntesis (38 veces más rápido que tiempo real en un hilo de CPU) permite procesar grandes volúmenes de texto en poco tiempo y sin GPU.
- Pruebas de concepto y prototipado de productos de voz para el mercado odia: al ser un modelo pequeño y con licencia permisiva, es adecuado para validar ideas antes de invertir en modelos mayores.
- Investigación en TTS para lenguas de bajos recursos: sirve como línea base ligera para comparar técnicas de compresión o destilación en odia.

## Benchmarks y rendimiento

La model card reporta resultados de CER (character error rate, menor es mejor) en dos conjuntos de evaluación:

**FLORES-200, frases de noticias (100 frases):**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **2,68** | — |
| AI4Bharat/Indic-TTS (or.zip) | 65,6 M | 2,35 | igual |
| ai4bharat/IndicF5 | 350,6 M | 2,48 | igual |
| ai4bharat/indic-parler-tts | 937,8 M | 3,66 | este modelo mejor |
| facebook/mms-tts-ory | 29,1 M | 5,57 | este modelo mejor |

**Conjunto de test reservado (300 frases):**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **3,97** | — |
| AI4Bharat/Indic-TTS (or.zip) | 65,6 M | 5,15 | este modelo mejor |
| facebook/mms-tts-ory | 29,1 M | 11,03 | este modelo mejor |

**Comparación con modelos mayores en las mismas frases reservadas:**

| Modelo | Tamano | Frases | CER, % | CER de este modelo en las mismas frases, % | Resultado |
|---|---:|---:|---:|---:|---|
| ai4bharat/IndicF5 | 350,6 M | 40 | 4,33 | 4,33 | igual |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 23,01 | 4,33 | igual |

**Velocidad:**

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU, Kaggle) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4, GPU | PyTorch | 62x | 0,016 |

El autor indica que el modelo logra la misma tasa de error que indic-parler-tts con 1/42 del tamaño y aproximadamente 118 veces más rápido en T4, y la misma que IndicF5 con 1/16 del tamaño y unas 165 veces más rápido en T4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no es necesario GPU; el autor reporta ejecución en NVIDIA T4 con factor de tiempo real de 0,016, pero el enfoque principal es CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU; el tamaño del repo es de 0,2 GB.
- Opciones de despliegue: PyTorch y ONNX Runtime, según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,026 en un hilo de CPU Apple M1 (38 veces más rápido que tiempo real) y 0,136 en un hilo de CPU x86 Intel Xeon a 2,20 GHz (7 veces más rápido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS: Odia** | 8,9 M (real) / 22,5 M (declarado) | no disponible | 2,68 % | CC-BY-4.0 | Hugging Face, ONNX y safetensors |
| AI4Bharat/Indic-TTS (or.zip) | 65,6 M | no disponible | 2,35 % | no disponible en la informacion | GitHub AI4Bharat |
| ai4bharat/IndicF5 | 350,6 M | no disponible | 2,48 % | no disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | no disponible | 3,66 % | no disponible en la informacion | Hugging Face |
| facebook/mms-tts-ory | 29,1 M | no disponible | 5,57 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta odia; no es multilingüe y no puede sintetizar otros idiomas.
- Solo dispone de dos voces (femenina y masculina); no se documenta control de estilo, emoción, prosodia ni velocidad.
- La model card no detalla sesgos conocidos del dataset de entrenamiento (AI4Bharat Rasa), por lo que no se puede evaluar el sesgo de género, dialectal o de registro.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en nombres propios.
- No se especifica la longitud máxima de texto de entrada ni el comportamiento con entradas muy largas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la licencia; no se documentan restricciones adicionales.
- El recuento de parámetros de la model card (22,5 M) no coincide con el recuento real de safetensors (8,9 M); conviene verificar el tamaño efectivo antes de planificar recursos.
- No se documentan resultados de benchmarks en otros conjuntos además de FLORES-200 y el test reservado, ni evaluaciones subjetivas de calidad (MOS).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingüe: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-ory: https://huggingface.co/facebook/mms-tts-ory
