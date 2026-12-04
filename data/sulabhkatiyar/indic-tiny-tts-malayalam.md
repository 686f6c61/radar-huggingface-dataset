# sulabhkatiyar/indic-tiny-tts-malayalam

## Resumen

Indic Tiny TTS: Malayalam es un modelo de síntesis de voz (text-to-speech) desarrollado por sulabhkatiyar, diseñado específicamente para leer texto en escritura malayalam. Con apenas 8,9 millones de parámetros en pesos safetensors (la model card declara 22,5 M en su variante completa), el modelo ofrece dos voces, femenina y masculina, y está pensado para ejecutarse en CPU sin necesidad de GPU. Forma parte de la colección Indic Tiny TTS Models, compuesta por 12 modelos pequeños, uno por idioma, que cubren 11 lenguas indias y el inglés indio.

El modelo resuelve un problema concreto: la síntesis de voz de calidad para malayalam en entornos con recursos limitados. Frente a alternativas mucho mayores como indic-parler-tts (937,8 M) o IndicF5 (350,6 M), este modelo logra tasas de error de carácter (CER) comparables en frases de noticias FLORES-200 (2,37 %) y en el conjunto de prueba reservado (5,55 %), con un factor de tiempo real de 0,136 en un hilo de CPU x86 y 0,026 en un hilo de CPU Apple M1.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva CC-BY-4.0 y capacidad de ejecución en dispositivo (on-device) con ONNX Runtime o PyTorch, lo que lo hace adecuado para aplicaciones de accesibilidad, lectura de pantalla y asistentes de voz en malayalam sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.934.153 (safetensors); la model card declara 22,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Malayalam (ml) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (transformer, VITS, difusión u otra), por lo que este dato no está disponible. El modelo se distribuye en formatos safetensors y ONNX, lo que indica compatibilidad con PyTorch y ONNX Runtime para inferencia en CPU.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de AI4Bharat Rasa a 24 kHz, derivadas del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se menciona el dataset ai4bharat/Rasa. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF/DPO (no aplicable habitualmente en TTS). La innovación técnica destacable es la optimización para ejecución en CPU: 38× más rápido que tiempo real en un hilo de Apple M1 y 7× en un hilo de CPU x86, con soporte para PyTorch y ONNX Runtime.

## Capacidades

- Síntesis de voz en malayalam a partir de texto en escritura malayalam.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Ejecución en CPU sin GPU, con PyTorch o ONNX Runtime.
- Inferencia en dispositivo (on-device) y en entornos de recursos limitados.
- Generación de audio a 24 kHz (según el dataset de entrenamiento).
- Soporte de formato ONNX para despliegue optimizado.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de pantalla y accesibilidad: el modelo puede convertir texto malayalam en voz para aplicaciones de lectores de pantalla en dispositivos de gama baja, gracias a su ejecución en CPU y su reducido tamaño (0,2 GB de repo).
- Asistentes de voz embebidos: integración en dispositivos IoT o móviles sin GPU, usando ONNX Runtime para síntesis en tiempo real (factor 0,136 en CPU x86).
- Sistemas de anuncios públicos: generación de avisos hablados en malayalam para estaciones, aeropuertos o servicios públicos, con dos voces para alternar locuciones.
- Educación y aprendizaje de idiomas: reproducción de frases en malayalam para aplicaciones de aprendizaje, con la ventaja de una baja tasa de error de carácter (2,37 % en FLORES-200).
- Audiolibros y contenido bajo demanda: síntesis de texto largo en malayalam en servidores sin GPU, con throughput suficiente (62× tiempo real en T4, 7× en CPU x86).
- Atención al cliente automatizada: generación de respuestas habladas en malayalam para IVR o chatbots de voz, donde el coste de infraestructura es crítico y no se requiere GPU.
- Pruebas de accesibilidad y localización: generación rápida de muestras de audio en malayalam para validar interfaces y contenidos antes de contratar voces humanas.

## Benchmarks y rendimiento

La model card proporciona resultados de CER (character error rate, menor es mejor) en dos conjuntos: 100 frases de noticias FLORES-200 y 300 frases de prueba reservadas.

**FLORES-200 (100 frases)**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 2,37 | — |
| ai4bharat/IndicF5 | 350,6 M | 2,06 | Igual |
| AI4Bharat/Indic-TTS (ml.zip) | 65,6 M | 2,60 | Igual |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,94 | Este modelo mejor |
| rhasspy/piper-voices (ml_IN-meera-medium, ml_IN-arjun-medium) | 15,7 M | 3,36 | Este modelo mejor |
| ai4bharat/indic-parler-tts | 937,8 M | 4,05 | Este modelo mejor |
| facebook/mms-tts-mal | 29,1 M | 7,95 | Este modelo mejor |
| multilingual-tts/VITS-OpenBible-Malayalam | 29,1 M | 13,11 | Este modelo mejor |

**Frases de prueba reservadas (300)**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 5,55 | — |
| AI4Bharat/Indic-TTS (ml.zip) | 65,6 M | 5,11 | Igual |
| facebook/mms-tts-mal | 29,1 M | 14,02 | Este modelo mejor |
| ai4bharat/vits_rasa_13 | 31,3 M | 6,24 | Igual |

**Modelos mayores, mismas frases reservadas**

| Modelo | Tamano | CER, % | Este modelo, mismas frases, % | Resultado |
|---|---:|---:|---:|---|
| ai4bharat/indic-parler-tts | 937,8 M | 5,21 | 5,71 | Igual |
| ai4bharat/IndicF5 | 350,6 M | 5,21 | 5,71 | Igual |

**Velocidad**

| Hardware | Configuracion | Factor de tiempo real |
|---|---|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 0,136 (7× más rápido que tiempo real) |
| Apple M1, CPU | PyTorch, 1 hilo | 0,026 (38× más rápido) |
| NVIDIA T4 GPU | PyTorch | 0,016 (62× más rápido) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para CPU; en GPU, el tamaño es mínimo (8,9 M de parámetros, menos de 100 MB en fp32).
- GPU recomendadas: NVIDIA T4 (62× tiempo real), aunque no es necesaria; cualquier GPU moderna puede ejecutarlo.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin GPU.
- Opciones de despliegue: PyTorch, ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: factor de tiempo real 0,136 en CPU x86 de 1 hilo, 0,026 en Apple M1, 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 8,9 M (safetensors) / 22,5 M declarados | No disponible | 2,37 % | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | No disponible | 2,06 % | No disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No disponible | 4,05 % | No disponible | Hugging Face |
| facebook/mms-tts-mal | 29,1 M | No disponible | 7,95 % | No disponible | Hugging Face |
| rhasspy/piper-voices (ml_IN) | 15,7 M | No disponible | 3,36 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta malayalam (código `ml`); no es multilingüe.
- La model card no detalla sesgos conocidos; al entrenarse con voces de AI4Bharat Rasa, puede heredar sesgos de ese corpus.
- Riesgo de alucinación no aplicable en el sentido textual, pero puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento (CER de 5,55 % en frases reservadas).
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- No se especifica la arquitectura interna ni los detalles de entrenamiento (tokens, composición), lo que limita la reproducibilidad.
- El modelo está marcado con `inference: false` en la model card, lo que puede indicar que no está habilitado para inferencia automática en Hugging Face.
- No se han publicado datos sobre cuantización ni sobre despliegue en llama.cpp/Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-malayalam
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset indic-tts-mini-24k: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset indic-tts-multilingual-prepared: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
