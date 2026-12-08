# sulabhkatiyar/indic-tiny-tts-malayalam

## Resumen

Indic Tiny TTS: Malayalam es un modelo de síntesis de voz (text-to-speech) de dominio público desarrollado por sulabhkatiyar, diseñado específicamente para leer texto en malabar (malayalam) con dos voces, una femenina y otra masculina. Con solo 8,9 millones de parámetros reales en safetensors (la model card declara 22,5 millones, cifra que no coincide con el recuento del repositorio), resuelve el problema de la síntesis de voz en lenguas indias con recursos limitados sin necesidad de GPU: funciona en CPU con un factor de tiempo real de 0,026 (38 veces más rápido que tiempo real) en un solo hilo de Apple M1 y de 0,136 (7 veces más rápido) en un hilo de CPU x86.

El modelo forma parte de la colección Indic Tiny TTS Models, compuesta por 12 modelos abiertos, uno por idioma, que cubren 11 lenguas indias y el inglés indio. Se entrenó sobre los conjuntos de datos sulabhkatiyar/indic-tts-mini-24k, sulabhkatiyar/indic-tts-multilingual-prepared y ai4bharat/Rasa, con audio a 24 kHz. Su relevancia actual radica en que iguala o supera en tasa de error de caracteres (CER) a modelos mucho mayores, como IndicF5 (350,6 M de parámetros) o indic-parler-tts (937,8 M), a una fracción del coste computacional.

La arquitectura exacta no se detalla en la información disponible; la model card solo indica que es un modelo TTS ligero con pesos en safetensors y ONNX, pensado para inferencia en dispositivo (on-device) y en CPU. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS ligero; pesos en safetensors y ONNX) |
| Parámetros totales | 8.934.153 (según safetensors); la model card declara 22,5 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | Malabar (ml) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo (no se indica si es un transformer, un modelo acústico tipo VITS, un diffusion model o un híbrido). La model card únicamente describe un modelo TTS "diminuto" con 22,5 millones de parámetros declarados, dos voces (femenina y masculina) y salida de audio a 24 kHz, con soporte de inferencia tanto en PyTorch como en ONNX Runtime.

El entrenamiento se realizó sobre los conjuntos sulabhkatiyar/indic-tts-mini-24k (voces femenina y masculina de AI4Bharat Rasa en malabar, a 24 kHz), sulabhkatiyar/indic-tts-multilingual-prepared y ai4bharat/Rasa. No se detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del enfoque de eficiencia: inferencia en CPU sin GPU con factores de tiempo real muy bajos.

## Capacidades

- Síntesis de voz a partir de texto en escritura malabar, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con PyTorch u ONNX Runtime.
- Ejecución en dispositivo (on-device), orientada a entornos con recursos limitados.
- Rendimiento en tiempo real: 38 veces más rápido que tiempo real en un hilo de Apple M1 y 7 veces en un hilo de CPU x86.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y contenido web en malabar: el modelo sintetiza frases de FLORES-200 con un CER del 2,37 %, lo que lo hace adecuado para convertir artículos o boletines en audio con calidad de pronunciación alta.
- Asistentes de voz en dispositivos de gama baja: al ejecutarse en CPU con un factor de tiempo real de 0,026 en M1, puede integrarse en aplicaciones móviles o de escritorio sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: lectura de texto en malabar en tiempo real desde pantallas o documentos, con dos voces para distintas preferencias.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz para transporte público, comercios o servicios públicos en malabar, donde el coste de inferencia en CPU es mínimo.
- Audiolibros y contenido educativo: síntesis de material didáctico o narrativo en malabar con voz femenina o masculina, sin depender de servicios en la nube.
- Integración en pipelines de CI/CD para pruebas de voz: al ser un modelo pequeño (0,2 GB de repositorio) y con soporte ONNX, puede ejecutarse en entornos de integración continua para validar la pronunciación de textos antes de desplegar.
- Prototipado rápido de interfaces de voz: desarrolladores que necesiten un TTS en malabar para demos o MVP pueden desplegarlo en un portátil sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de tasa de error de caracteres (CER, menor es mejor) publicados en la model card:

| Modelo | Tamaño | CER en FLORES-200 (%) | CER en frases de test reservadas (%) |
|---|---:|---:|---:|
| **Este modelo** | 22,5 M (declarado) | **2,37** | **5,55** |
| ai4bharat/IndicF5 | 350,6 M | 2,06 | 5,21 |
| Indic-TTS (ml.zip) | 65,6 M | 2,60 | 5,11 |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,94 | 6,24 |
| rhasspy/piper-voices (ml_IN-meera-medium, ml_IN-arjun-medium) | 15,7 M | 3,36 | No disponible |
| ai4bharat/indic-parler-tts | 937,8 M | 4,05 | 5,21 (40 frases) |
| facebook/mms-tts-mal | 29,1 M | 7,95 | 14,02 |
| multilingual-tts/VITS-OpenBible-Malayalam | 29,1 M | 13,11 | No disponible |

En velocidad, la model card reporta un factor de tiempo real de 0,136 en CPU x86 (Intel Xeon a 2,20 GHz, 4 vCPU, PyTorch, 1 hilo), 0,026 en Apple M1 (CPU, PyTorch, 1 hilo) y 0,016 en GPU NVIDIA T4 (PyTorch). Según el autor, iguala la tasa de error de indic-parler-tts con 1/42 del tamaño y unas 111 veces más rápido en T4, y la de IndicF5 con 1/16 del tamaño y unas 172 veces más rápido en T4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU y no requiere GPU.
- GPU recomendadas: no necesarias; se ha probado en NVIDIA T4 con un factor de tiempo real de 0,016.
- Cabe en GPU de consumo: sí, por su tamaño reducido (8,9 M de parámetros reales, repositorio de 0,2 GB), aunque no se especifican requisitos mínimos de VRAM.
- Opciones de despliegue: PyTorch y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo de CPU x86, 0,026 en un hilo de Apple M1 y 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS: Malayalam** | 8,9 M reales (22,5 M declarados) | No disponible | 2,37 % | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | No disponible | 2,06 % | No disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No disponible | 4,05 % | No disponible en la información | Hugging Face |
| facebook/mms-tts-mal | 29,1 M | No disponible | 7,95 % | No disponible en la información | Hugging Face |
| rhasspy/piper-voices (ml_IN) | 15,7 M | No disponible | 3,36 % | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo soporta malabar (ml); no es multilingüe.
- La model card declara 22,5 millones de parámetros, pero el recuento real de safetensors es de 8.934.153; esta discrepancia debe tenerse en cuenta al planificar recursos.
- No se documentan sesgos conocidos, pero al entrenarse con voces de AI4Bharat Rasa, puede heredar sesgos de ese corpus (registro, género, variedad dialectal).
- Riesgo de alucinación no aplica en el sentido de texto generado, pero puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en textos con grafías poco frecuentes.
- No se especifican limitaciones de longitud de contexto ni de número máximo de caracteres por síntesis.
- La licencia CC-BY-4.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- No se documentan capacidades de control de prosodia, emoción ni velocidad más allá de la selección de voz.
- El modelo tiene pocas descargas (701) y un solo "like", lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-malayalam
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset indic-tts-mini-24k: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset indic-tts-multilingual-prepared: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/vits_rasa_13: https://huggingface.co/ai4bharat/vits_rasa_13
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-mal: https://huggingface.co/facebook/mms-tts-mal
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- rhasspy/piper-voices: https://huggingface.co/rhasspy/piper-voices
