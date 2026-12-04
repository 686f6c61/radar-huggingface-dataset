# sulabhkatiyar/indic-tiny-tts-odia

## Resumen

Indic Tiny TTS: Odia es un modelo de síntesis de voz (text-to-speech) específico para el idioma odia (oriya), desarrollado por el usuario independiente sulabhkatiyar. Forma parte de la colección INDIC TINY TTS MODELS, compuesta por doce modelos minúsculos, uno por idioma, que cubren once lenguas indias y el inglés indio. El modelo convierte texto en escritura odia en audio inteligible con dos voces disponibles, femenina y masculina, y está diseñado explícitamente para ejecutarse en CPU sin necesidad de GPU.

La propuesta central es la eficiencia extrema: el autor declara 22,5 millones de parámetros en la model card, aunque el recuento real de safetensors asciende a 8.933.129 parámetros. Con ese tamaño, el modelo logra una tasa de error de caracteres (CER) de 2,68 % en frases de noticias de FLORES-200 y de 3,97 % en un conjunto de prueba retenido, resultados que el autor sitúa a la altura de modelos entre 16 y 42 veces más grandes. Se distribuye en formatos PyTorch y ONNX Runtime, con un repositorio de solo 0,2 GB.

El modelo es relevante para escenarios de despliegue en dispositivos con recursos limitados, aplicaciones offline y servicios de accesibilidad para hablantes de odia, una lengua con escasa cobertura en el ecosistema TTS abierto. Su licencia CC-BY-4.0 permite uso comercial con atribución, lo que facilita su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; no se detalla en la model card) |
| Parametros totales | 8.933.129 (safetensors); la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | odia (or) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de encoder, decoder, vocoder o si emplea difusión, autoregresión o un esquema no autorregresivo). Tampoco detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas. Lo que sí se documenta es que el entrenamiento se realizó sobre sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de odia del corpus AI4Bharat Rasa a 24 kHz, derivadas a su vez del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia el dataset ai4bharat/Rasa.

El modelo soporta dos voces seleccionables mediante el parámetro `voice` ("female" o "male") y lee directamente escritura odia. No se documenta el uso de RLHF, DPO ni técnicas de alineación; se trata de un modelo de síntesis entrenado de forma supervisada sobre pares texto-audio. La innovación destacable no es arquitectónica sino de escala y eficiencia: el autor reporta que iguala la tasa de error de modelos mucho mayores con una fracción de su tamaño y con un factor de tiempo real muy bajo.

## Capacidades

- Síntesis de voz a partir de texto en escritura odia, con salida de audio a 24 kHz.
- Dos voces predefinidas: femenina y masculina, seleccionables por parámetro.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en dispositivo (on-device) gracias a su tamaño reducido (repositorio de 0,2 GB).
- Rendimiento en tiempo real: 38× más rápido que tiempo real en un hilo de CPU Apple M1 y 7× en un hilo de CPU x86.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en odia: el modelo convierte texto periodístico en audio con una CER de 2,68 % en frases de FLORES-200, adecuado para servicios de lectura automática de contenido informativo.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU y en dispositivo, puede integrarse en lectores de pantalla locales para hablantes de odia sin depender de conectividad ni de servidores externos.
- Asistentes de voz offline en dispositivos embebidos: su tamaño (8,9 M de parámetros reales) y su velocidad (7× tiempo real en un hilo x86) permiten desplegarlo en hardware modesto, como Raspberry Pi o portátiles antiguos.
- Aplicaciones educativas de aprendizaje de odia: la disponibilidad de voces femenina y masculina permite generar material de escucha para estudiantes de la lengua con pronunciación consistente.
- Audiolibros y contenido narrado: la síntesis rápida (62× tiempo real en T4) facilita procesar por lotes grandes volúmenes de texto para generar narraciones en odia.
- Integración en pipelines de CI/CD para pruebas de accesibilidad: al ser un modelo ONNX ligero, puede ejecutarse en contenedores sin GPU para validar la salida de voz en pruebas automatizadas.
- Sistemas de anuncios públicos y señalización: generación de avisos hablados en odia para estaciones, aeropuertos o edificios públicos con hardware de bajo coste.

## Benchmarks y rendimiento

Resultados de tasa de error de caracteres (CER, menor es mejor) reportados por el autor:

| Modelo | Tamaño | CER en FLORES-200 (100 frases), % | CER en test retenido (300 frases), % |
|---|---:|---:|---:|
| **Este modelo** | 22,5 M (declarado) | **2,68** | **3,97** |
| AI4Bharat Indic-TTS (or.zip) | 65,6 M | 2,35 | 5,15 |
| ai4bharat/IndicF5 | 350,6 M | 2,48 | no disponible |
| ai4bharat/indic-parler-tts | 937,8 M | 3,66 | no disponible |
| facebook/mms-tts-ory | 29,1 M | 5,57 | 11,03 |

Comparación con modelos mayores en las mismas frases retenidas:

| Modelo | Tamaño | Frases | CER, % | CER de este modelo en las mismas frases, % |
|---|---:|---:|---:|---:|
| ai4bharat/IndicF5 | 350,6 M | 40 | 4,33 | 4,33 |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 23,01 | 4,33 |

Velocidad de síntesis (factor de tiempo real, menor es más rápido):

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cabe holgadamente en memoria RAM de cualquier equipo actual (repositorio de 0,2 GB, 8,9 M de parámetros reales).
- GPU recomendadas: ninguna obligatoria; funciona en CPU. En GPU, una NVIDIA T4 ofrece 62× tiempo real.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, aunque no es necesario usarla.
- Opciones de despliegue: PyTorch y ONNX Runtime, según la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo x86, 0,026 en Apple M1 y 0,016 en T4, medidos sobre 30 frases retenidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | CER (FLORES-200) | Disponibilidad |
|---|---:|---|---|---:|---|
| **Indic Tiny TTS: Odia** | 8,9 M reales (22,5 M declarados) | Odia | CC-BY-4.0 | 2,68 % | Hugging Face, safetensors y ONNX |
| AI4Bharat Indic-TTS (or.zip) | 65,6 M | Odia | no disponible en la información | 2,35 % | GitHub AI4Bharat |
| ai4bharat/IndicF5 | 350,6 M | Varias lenguas indias | no disponible en la información | 2,48 % | Hugging Face |
| facebook/mms-tts-ory | 29,1 M | Odia | no disponible en la información | 5,57 % | Hugging Face |

El modelo destaca por su relación tamaño-rendimiento: iguala o supera en CER a alternativas entre 3 y 100 veces más grandes, y es el único de la comparativa con despliegue documentado en CPU y formato ONNX para ejecución en dispositivo.

## Limitaciones y advertencias

- Solo soporta odia; no es multilingüe y no puede sintetizar otras lenguas.
- La model card declara 22,5 M de parámetros, pero el recuento real de safetensors es de 8.933.129; existe una discrepancia de más del doble que conviene verificar antes de dimensionar recursos.
- No se documenta la arquitectura interna, lo que dificulta evaluar riesgos de robustez ante texto fuera de dominio, números, siglas o puntuación atípica.
- El CER se midió con reconocimiento automático sobre frases de noticias y un conjunto retenido; el rendimiento en dominios muy distintos (técnico, nombres propios, código) no está evaluado.
- Riesgo de pronunciación incorrecta en palabras poco frecuentes, neologismos y préstamos del inglés, habitual en modelos TTS de vocabulario limitado.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y conservar el aviso de licencia; no hay restricciones adicionales documentadas.
- El autor no reporta sesgos demográficos ni de género en las dos voces disponibles; la voz se limita a femenina y masculina sin variantes regionales.
- No se documentan mecanismos de control de prosodia, emoción ni velocidad más allá de la selección de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento principal: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-ory: https://huggingface.co/facebook/mms-tts-ory
