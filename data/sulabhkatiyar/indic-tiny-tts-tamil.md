# sulabhkatiyar/indic-tiny-tts-tamil

## Resumen

Indic Tiny TTS: Tamil es un modelo de síntesis de voz (text-to-speech) para tamil, desarrollado por sulabhkatiyar dentro de la colección Indic Tiny TTS Models. Convierte texto en escritura tamil en audio de 24 kHz con dos voces disponibles (femenina y masculina). Su propuesta central es la eficiencia: con 8,9 millones de parámetros en los pesos safetensors (la model card declara 22,5 millones incluyendo componentes adicionales del pipeline) ofrece una tasa de error de caracteres (CER) competitiva frente a modelos mucho mayores, y funciona en CPU sin GPU.

El modelo está pensado para despliegue en dispositivo (on-device) y en servidores sin acelerador. Según la model card, corre 38 veces más rápido que el tiempo real en un solo hilo de CPU Apple M1, 7 veces en un hilo de CPU x86 y 62 veces en una GPU T4. Se distribuye en formato ONNX y safetensors, lo que facilita su integración en aplicaciones locales y pipelines ligeros.

Es relevante ahora porque cubre una laguna práctica: TTS de calidad aceptable para una lengua india con recursos limitados, sin depender de infraestructura GPU ni de modelos de cientos de millones de parámetros. La licencia CC-BY-4.0 permite uso comercial con atribución, lo que amplía su aplicabilidad en productos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS ligero; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.931.465 (safetensors); la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | tamil (ta) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es un transformer, un modelo acústico basado en VITS, FastSpeech u otra familia). Lo que sí se documenta es el pipeline: síntesis de texto a audio a 24 kHz con dos voces, femenina y masculina, y ejecución tanto en PyTorch como en ONNX Runtime. El tamaño declarado de 22,5 millones de parámetros contrasta con los 8,93 millones registrados en los pesos safetensors, probablemente porque la cifra de la model card incluye componentes adicionales del pipeline (vocoder, embeddings de voz u otros).

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces tamil femenina y masculina de AI4Bharat Rasa a 24 kHz, derivadas del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia ai4bharat/Rasa como fuente. No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (poco habituales en TTS). La innovación destacable es la relación calidad-tamaño-velocidad: la model card reporta un CER del 2,05 % en FLORES-200, comparable al de modelos de 350 M de parámetros, con una huella mucho menor.

## Capacidades

- Síntesis de voz a partir de texto en escritura tamil, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con PyTorch o ONNX Runtime.
- Ejecución en dispositivo (on-device), adecuada para aplicaciones de escritorio y móviles.
- Rendimiento en tiempo real: factor de tiempo real de 0,026 en M1 (38× más rápido que real) y 0,136 en x86 (7× más rápido).
- Soporte de despliegue en GPU para mayor throughput (62× en T4).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en tamil: el modelo sintetiza frases de dominio periodístico con un CER bajo (2,05 % en FLORES-200), adecuado para servicios de lectura por voz en webs y apps de noticias.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla y sistemas operativos en tamil, ejecutándose en CPU local sin depender de la nube.
- Asistentes de voz en dispositivo: respuesta hablada en asistentes embebidos en móviles o altavoces inteligentes, gracias a su velocidad de 38× tiempo real en un solo hilo de M1.
- Audiolibros y contenido educativo: generación por lotes de narraciones en tamil con dos voces para diferenciar narrador y personajes, en servidores sin GPU.
- Sistemas de anuncios y megafonía: síntesis de avisos dinámicos en estaciones, aeropuertos o comercios, con latencia baja en hardware modesto.
- Localización de contenidos: conversión de textos traducidos al tamil en audio para vídeos, pódcast o material formativo, usando el pipeline ONNX en producción.
- Pruebas y prototipado de interfaces de voz: su reducido tamaño (repo de 0,2 GB) permite iterar rápidamente en entornos de desarrollo y CI sin recursos dedicados.

## Benchmarks y rendimiento

Resultados reportados en la model card (CER, menor es mejor):

| Modelo | Tamano | CER FLORES-200, % | CER test retenido, % |
|---|---:|---:|---:|
| **Indic Tiny TTS: Tamil (este modelo)** | 22,5 M | **2,05** | **4,88** |
| ai4bharat/IndicF5 | 350,6 M | 1,74 | 4,98 (en 40 frases) |
| AI4Bharat/Indic-TTS (ta.zip) | 65,6 M | 1,96 | 6,63 |
| tinisoft/piper-ta_IN-rasa (female + male) | 15,9 M | 2,49 | 5,95 |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,87 | 6,09 |
| ai4bharat/indic-parler-tts | 937,8 M | 3,03 | 7,45 |
| facebook/mms-tts-tam | 29,1 M | 4,57 | 12,03 |
| Jeyaram-K/piper-tamil-voices | 15,9 M | 5,70 | 10,94 |
| multilingual-tts/VITS-OpenBible-Tamil | 29,1 M | 6,20 | 15,96 |

Velocidad declarada:

| Hardware | Configuracion | Mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

La model card indica además que es aproximadamente 116× más rápido que ai4bharat/indic-parler-tts en una T4, y unas 174× más rápido que ai4bharat/IndicF5 en la misma GPU.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo es muy pequeño (repo de 0,2 GB), por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: NVIDIA T4 es suficiente (62× tiempo real); A100 y H100 no son necesarias pero aumentarían el throughput en despliegues por lotes.
- GPU de consumo: cabe en cualquier RTX (por ejemplo, RTX 3060, 4060, 4090) e incluso en iGPU y dispositivos embebidos.
- CPU: funciona en un solo hilo; 7× tiempo real en Intel Xeon a 2,20 GHz y 38× en Apple M1.
- Opciones de despliegue: PyTorch y ONNX Runtime documentados; por su formato ONNX es integrable en otros runtimes compatibles. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: factor de tiempo real de 0,016 en T4, 0,026 en M1 y 0,136 en x86 de 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | CER FLORES-200 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Indic Tiny TTS: Tamil | 22,5 M (declarado) | 2,05 % | CC-BY-4.0 | Hugging Face, ONNX y safetensors |
| ai4bharat/IndicF5 | 350,6 M | 1,74 % | no disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | 3,03 % | no disponible en la informacion | Hugging Face |
| facebook/mms-tts-tam | 29,1 M | 4,57 % | no disponible en la informacion | Hugging Face |

Frente a IndicF5, el modelo de este análisis empata en calidad sobre frases retenidas (4,88 % frente a 4,98 %) con una dieciseisava parte del tamaño y unas 174× más velocidad en T4. Frente a indic-parler-tts, obtiene mejor CER (4,94 % frente a 7,45 % en las mismas 295 frases) y es unas 116× más rápido en T4. Frente a mms-tts-tam, mejora el CER en más de dos puntos con un tamaño similar.

## Limitaciones y advertencias

- Solo soporta tamil; no es multilingüe.
- Calidad medida con CER sobre reconocimiento automático; no se reportan métricas de naturalidad percibida (MOS) en la información disponible.
- El CER en frases retenidas del dominio Rasa (4,88 %) es más del doble que en FLORES-200 (2,05 %), lo que sugiere sensibilidad al dominio y al estilo del texto.
- La discrepancia entre los parámetros declarados (22,5 M) y los pesos safetensors (8,93 M) debe tenerse en cuenta al estimar recursos; conviene validar el pipeline completo en el entorno de destino.
- Riesgo de errores de pronunciación en nombres propios, siglas, números y palabras no nativas del tamil; no se documenta normalización de texto explícita.
- No se documentan sesgos de voz ni diversidad de hablantes más allá de las dos voces incluidas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- La model card marca `inference: false` en los metadatos, por lo que la inferencia automática desde el Hub puede no estar habilitada; hay que cargar los pesos manualmente.
- No se documentan garantías de robustez ante texto con ruido, emoticonos o mezcla de escrituras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-tam: https://huggingface.co/facebook/mms-tts-tam
