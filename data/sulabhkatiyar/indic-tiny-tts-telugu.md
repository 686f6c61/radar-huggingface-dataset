# sulabhkatiyar/indic-tiny-tts-telugu

## Resumen

Indic Tiny TTS: Telugu es un modelo de síntesis de voz (text-to-speech) específico para el idioma telugu, desarrollado por el autor independiente sulabhkatiyar como parte de la colección Indic Tiny TTS Models, que cubre once lenguas indias y el inglés indio. El modelo convierte texto en escritura telugu en audio de 24 kHz con dos voces disponibles, femenina y masculina, y está diseñado explícitamente para inferencia en CPU y dispositivos sin GPU.

La propuesta central es la eficiencia: con un tamaño de repositorio de 0,2 GB y un recuento de parámetros que la model card cifra en 22,5 millones (frente a los 8.932.745 parámetros reales reportados en los safetensors), el modelo alcanza una tasa de error de carácter (CER) competitiva frente a alternativas mucho mayores. En el conjunto de frases de noticias FLORES-200 obtiene un CER del 1,99 %, y en 300 frases de test retenidas un 4,66 %, con resultados estadísticamente comparables a modelos de hasta 937 millones de parámetros.

Su relevancia actual reside en la combinación de licencia permisiva (CC-BY-4.0), disponibilidad en formato ONNX y safetensors, y velocidad de inferencia muy superior al tiempo real en hardware modesto, lo que lo hace adecuado para despliegues en producción de bajo coste, aplicaciones móviles y sistemas de accesibilidad para telugu.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parámetros totales | 8.932.745 según safetensors; la model card indica 22,5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | femenina y masculina |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 0,2 GB |
| Descargas | 1.308 |
| Fecha de creación | 2026-10-23 |
| Última actualización | 2026-12-06 |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de red, mecanismo de atención, decoder acústico o vocoder). Lo que sí se documenta es el esquema de entrenamiento: el modelo se entrenó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de telugu de AI4Bharat Rasa a 24 kHz, derivadas a su vez del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia el dataset ai4bharat/Rasa como fuente original.

El modelo se distribuye en dos formatos de pesos, safetensors y ONNX, lo que permite inferencia tanto con PyTorch como con ONNX Runtime. La model card destaca explícitamente la orientación a ejecución en CPU y en dispositivo (on-device), sin necesidad de GPU. No se detalla en la información disponible si hubo etapas de ajuste fino con RLHF, DPO u otras técnicas de alineación, ni el número total de tokens o horas de audio empleados en el entrenamiento.

## Capacidades

- Síntesis de voz a partir de texto en escritura telugu, con salida de audio a 24 kHz.
- Dos voces seleccionables mediante el parámetro `voice`: `female` y `male`.
- Ejecución en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Inferencia en dispositivo (on-device), orientada a entornos con recursos limitados.
- Rendimiento muy superior al tiempo real: factor de tiempo real de 0,026 en un hilo de CPU Apple M1 y 0,136 en un hilo de CPU x86.
- No se documentan capacidades de clonación de voz, control de prosodia avanzado, emoción, tool calling ni razonamiento multi-paso; es un modelo estrictamente de síntesis de voz.

## Casos de uso

- Lectura de noticias y contenidos web en telugu: el modelo convierte artículos y textos de actualidad en audio inteligible, con un CER del 1,99 % en frases de noticias FLORES-200, adecuado para servicios de lectura por voz.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla y aplicaciones móviles que necesiten sintetizar texto telugu en tiempo real sin depender de conectividad ni de GPU.
- Asistentes de voz para atención al cliente: generación de respuestas habladas en telugu en sistemas IVR o chatbots telefónicos, donde la baja latencia en CPU (7× tiempo real en x86) permite respuestas fluidas.
- Audiolibros y contenido educativo: síntesis de materiales didácticos y textos largos con dos voces disponibles para alternar narradores.
- Sistemas de navegación y avisos hablados en dispositivos empotrados: el formato ONNX y el reducido tamaño del repositorio (0,2 GB) facilitan el despliegue en hardware de bajos recursos.
- Localización de contenidos para el mercado telugu: conversión de textos traducidos al telugu en audio para vídeos, pódcast o presentaciones, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- Prototipado e investigación en TTS para lenguas indias: el modelo sirve como referencia ligera y reproducible para comparar técnicas de síntesis en entornos académicos.

## Benchmarks y rendimiento

Resultados de tasa de error de carácter (CER, menor es mejor) reportados en la model card.

Frases de noticias FLORES-200 (100 frases):

| Modelo | Tamaño | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,99 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,29 | mejor el suyo |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | 2,00 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,12 | equivalente |
| SYSPIN/vits_Telugu_Female + Male | 29,1 M | 2,39 | equivalente |
| rhasspy/piper-voices (te_IN) | 15,9 M | 2,97 | mejor este modelo |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,56 | mejor este modelo |
| facebook/mms-tts-tel | 29,1 M | 4,59 | mejor este modelo |

Frases de test retenidas (300 frases):

| Modelo | Tamaño | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 4,66 | — |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | 5,20 | equivalente |
| rhasspy/piper-voices (te_IN) | 15,9 M | 6,67 | mejor este modelo |
| ai4bharat/vits_rasa_13 | 31,3 M | 6,78 | mejor este modelo |
| SYSPIN/vits_Telugu_Female + Male | 29,1 M | 8,82 | mejor este modelo |
| facebook/mms-tts-tel | 29,1 M | 10,02 | mejor este modelo |

Comparación con modelos mayores en las mismas frases retenidas:

| Modelo | Tamaño | Frases | CER, % | Este modelo, mismas frases, % | Resultado |
|---|---:|---:|---:|---:|---|
| ai4bharat/IndicF5 | 350,6 M | 40 | 2,64 | 4,69 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 3,15 | 4,69 | mejor el suyo |

Velocidad de inferencia:

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

La model card indica además que es aproximadamente 120× más rápido que ai4bharat/indic-parler-tts en T4, y que iguala la tasa de error de ai4bharat/IndicF5 con 1/16 de su tamaño y unas 169× más rápido en T4.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 0,2 GB en el repositorio y puede ejecutarse íntegramente en memoria de sistema.
- GPU recomendadas: no son necesarias; en caso de usarse, una NVIDIA T4 ofrece un factor de tiempo real de 0,016.
- CPU: funciona en CPU x86 de un solo hilo (7× tiempo real en Intel Xeon @ 2,20 GHz) y en CPU Apple M1 de un solo hilo (38× tiempo real).
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; no se requiere una RTX 4090 ni similar.
- Opciones de despliegue: PyTorch y ONNX Runtime, según los formatos de pesos disponibles (safetensors y ONNX). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo TTS.
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo x86 y 0,026 en un hilo M1; la model card no proporciona cifras de throughput en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | CER FLORES-200, % | CER test retenido, % | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Este modelo | 22,5 M (card) / 8,932 M (safetensors) | telugu | 1,99 | 4,66 | CC-BY-4.0 | Hugging Face, ONNX y safetensors |
| ai4bharat/IndicF5 | 350,6 M | indio (incl. telugu) | 1,29 | 2,64 (40 frases) | no disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | multilingüe indio | 2,12 | 3,15 (40 frases) | no disponible en la información | Hugging Face |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | telugu | 2,00 | 5,20 | no disponible en la información | GitHub |
| rhasspy/piper-voices (te_IN) | 15,9 M | telugu | 2,97 | 6,67 | no disponible en la información | Hugging Face |
| facebook/mms-tts-tel | 29,1 M | telugu | 4,59 | 10,02 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo soporta telugu; no es multilingüe y no debe emplearse con texto en otras lenguas.
- Es un modelo exclusivamente TTS: no genera texto, no razona, no hace tool calling ni procesa imágenes o audio de entrada.
- Existe una discrepancia entre el número de parámetros de la model card (22,5 M) y el recuento real de safetensors (8.932.745); conviene verificar cuál corresponde al artefacto desplegado.
- La arquitectura interna no está documentada, lo que dificulta la reproducibilidad y el ajuste fino.
- No se detallan sesgos de voz, prosodia ni cobertura de dialectos del telugu; la calidad puede degradarse en dominios alejados de los datos de entrenamiento (noticias y frases de Rasa).
- Riesgo de errores de pronunciación en nombres propios, siglas, números y préstamos del inglés, no cuantificado en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige conservar la autoría; no se especifican restricciones adicionales.
- No se documentan limitaciones de longitud de texto de entrada ni de contexto; conviene trocear textos largos en producción.
- El autor marca `inference: false` en los metadatos de la model card, lo que puede afectar a la carga automática en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-telugu
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset original AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo comparable ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo comparable ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparable facebook/mms-tts-tel: https://huggingface.co/facebook/mms-tts-tel
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Voces Piper para telugu: https://huggingface.co/rhasspy/piper-voices
