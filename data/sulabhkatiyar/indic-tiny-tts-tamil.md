# sulabhkatiyar/indic-tiny-tts-tamil

## Resumen

Indic Tiny TTS: Tamil es un modelo de síntesis de voz (text-to-speech) extremadamente compacto, desarrollado por el autor independiente sulabhkatiyar, especializado en la lectura de texto en escritura tamil. Con 8.931.465 parámetros reales según los pesos safetensors (la model card declara 22,5 millones, discrepancia que conviene tener en cuenta), el modelo ofrece dos voces, femenina y masculina, y está diseñado para inferencia en CPU sin necesidad de GPU. Forma parte de la colección Indic Tiny TTS Models, compuesta por doce modelos pequeños, uno por idioma, que cubren once lenguas indias y el inglés indio.

El problema que resuelve es la falta de sintetizadores de voz tamil ligeros y de calidad aceptable que puedan ejecutarse en dispositivos de gama baja o en entornos sin acelerador hardware. Frente a alternativas de cientos de millones de parámetros, este modelo logra tasas de error de carácter (CER) competitivas con un coste computacional mínimo: 38 veces más rápido que tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo x86.

Es relevante ahora porque demuestra que un modelo por debajo de los 10 millones de parámetros puede igualar en precisión a modelos hasta 40 veces más grandes en tareas de lectura de noticias, lo que abre la puerta a despliegues en movilidad, sistemas embebidos y aplicaciones de accesibilidad sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS tipo VITS/feed-forward, inferido por el ecosistema, no confirmado en la model card) |
| Parametros totales | 8.931.465 (safetensors); la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors y ONNX |
| Idiomas soportados | tamil (ta) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo | 24 kHz |
| Voces | femenina y masculina |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que se trata de un modelo TTS ligero con soporte para PyTorch y ONNX Runtime. Por el tamaño y el ecosistema de modelos indios comparables (VITS, Piper), es plausible que siga una arquitectura de síntesis extremo a extremo con codificador de texto, predictor de duración y decodificador de audio, pero este dato no está confirmado en la información proporcionada. El modelo produce audio a 24 kHz y ofrece dos voces diferenciadas seleccionables mediante el parámetro `voice`.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de AI4Bharat Rasa en tamil a 24 kHz, derivadas a su vez del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared. También se menciona el dataset ai4bharat/Rasa como fuente. No se especifica el número de tokens, horas de audio ni si hubo etapas de ajuste fino con RLHF o DPO, algo esperable en TTS pero no documentado aquí. La innovación principal es la relación calidad/tamaño: el modelo iguala en CER a IndicF5 (350,6 M) con una fracción del coste.

## Capacidades

- Síntesis de voz en tamil a partir de texto en escritura tamil, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en un solo hilo de CPU, lo que permite despliegue en dispositivos con recursos muy limitados.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión, audio de entrada ni capacidades multimodales más allá de la síntesis.
- Capacidad multilingüe limitada exclusivamente al tamil; no se documentan otros idiomas.
- No se documenta control de prosodia, emoción ni velocidad más allá de la selección de voz.

## Casos de uso

- Lectura de noticias y artículos en tamil: el modelo obtiene un CER del 2,05 % en frases de noticias FLORES-200, por lo que es adecuado para convertir titulares y párrafos periodísticos en audio inteligible con entonación aceptable.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU a 38× tiempo real en un M1, puede integrarse en lectores de pantalla locales que sinteticen texto tamil sin conexión a internet.
- Asistentes de voz embebidos: su tamaño inferior a 10 millones de parámetros permite incluirlo en firmware de dispositivos IoT o routers con CPU limitada, donde un modelo de 350 M no cabría.
- Aplicaciones móviles offline: el formato ONNX y la inferencia en un hilo de CPU facilitan su empaquetado en apps Android o iOS que necesiten pronunciar texto tamil sin depender de servicios cloud.
- Generación de audiolibros y contenido educativo: con dos voces disponibles, se pueden narrar materiales didácticos en tamil alternando voces femenina y masculina para diálogos o secciones.
- Sistemas de anuncios públicos y transporte: síntesis de avisos en tamil en paneles o altavoces con hardware de bajo coste, donde la latencia de 0,136 de factor de tiempo real en x86 es suficiente para anuncios en tiempo real.
- Pruebas de integración en pipelines de CI/CD: al ser ligero y determinista, sirve como componente de pruebas en sistemas de generación de audio sin requerir GPUs en el runner.

## Benchmarks y rendimiento

Resultados de CER (character error rate, menor es mejor) en frases de noticias FLORES-200 (100 frases):

| Modelo | Tamano | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M (declarado) | 2,05 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,74 | mismo rendimiento |
| AI4Bharat/Indic-TTS (ta.zip) | 65,6 M | 1,96 | mismo rendimiento |
| tinisoft/piper-ta_IN-rasa (female+male) | 15,9 M | 2,49 | este modelo mejor |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,87 | este modelo mejor |
| ai4bharat/indic-parler-tts | 937,8 M | 3,03 | este modelo mejor |
| facebook/mms-tts-tam | 29,1 M | 4,57 | este modelo mejor |
| Jeyaram-K/piper-tamil-voices | 15,9 M | 5,70 | este modelo mejor |
| multilingual-tts/VITS-OpenBible-Tamil | 29,1 M | 6,20 | este modelo mejor |

Resultados en 299 frases de test reservadas:

| Modelo | Tamano | CER (%) | Resultado |
|---|---:|---:|---|
| Este modelo | 22,5 M | 4,88 | — |
| AI4Bharat/Indic-TTS (ta.zip) | 65,6 M | 6,63 | este modelo mejor |
| tinisoft/piper-ta_IN-rasa | 15,9 M | 5,95 | este modelo mejor |
| ai4bharat/vits_rasa_13 | 31,3 M | 6,09 | este modelo mejor |
| Jeyaram-K/piper-tamil-voices | 15,9 M | 10,94 | este modelo mejor |
| facebook/mms-tts-tam | 29,1 M | 12,03 | este modelo mejor |
| multilingual-tts/VITS-OpenBible-Tamil | 29,1 M | 15,96 | este modelo mejor |

Comparación con modelos grandes en las mismas frases reservadas:

| Modelo | Tamano | CER (%) | CER de este modelo en las mismas frases (%) | Resultado |
|---|---:|---:|---:|---|
| ai4bharat/indic-parler-tts | 937,8 M | 7,45 | 4,94 | este modelo mejor |
| ai4bharat/IndicF5 | 350,6 M | 4,98 | 4,18 | mismo rendimiento |

Velocidad de síntesis:

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

Según la model card, es aproximadamente 116× más rápido que ai4bharat/indic-parler-tts en una T4 y 174× más rápido que IndicF5 en la misma GPU, con la misma tasa de error que este último a 1/16 de su tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el repositorio completo ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA T4, RTX 3060, RTX 4090 o superiores; funciona también en GPUs integradas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también funciona en CPU sin GPU.
- CPU: un solo hilo es suficiente; 7× tiempo real en un Xeon a 2,20 GHz y 38× en un Apple M1.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM y no aplican a este tipo de modelo TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en x86 de un hilo, 0,026 en M1 y 0,016 en T4; es decir, sintetiza entre 7 y 62 veces más rápido de lo que dura el audio generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLORES-200 (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 8,9 M (safetensors) / 22,5 M (declarado) | no aplica | 2,05 | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | no aplica | 1,74 | no disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | no aplica | 3,03 | no disponible en la informacion | Hugging Face |
| facebook/mms-tts-tam | 29,1 M | no aplica | 4,57 | no disponible en la informacion | Hugging Face |
| tinisoft/piper-ta_IN-rasa (female+male) | 15,9 M | no aplica | 2,49 | no disponible en la informacion | Hugging Face |

La ventaja competitiva del modelo es la relación entre tamaño, velocidad y precisión: iguala a IndicF5 en CER con 16 veces menos parámetros y es dos órdenes de magnitud más rápido en T4, aunque IndicF5 obtiene un CER ligeramente inferior en FLORES-200.

## Limitaciones y advertencias

- Solo soporta tamil; no es multilingüe y no se documentan capacidades en otros idiomas indios pese a pertenecer a una colección multilingüe.
- La discrepancia entre los 8,9 M de parámetros de los safetensors y los 22,5 M declarados en la model card debe verificarse antes de dimensionar despliegues.
- No se documentan sesgos de género, acento o dialecto; las dos voces provienen de un único corpus (AI4Bharat Rasa), lo que puede limitar la variedad de habla.
- Riesgo de errores de pronunciación en nombres propios, siglas, números y palabras no nativas del tamil; el CER del 4,88 % en test reservado implica aproximadamente un error cada veinte caracteres.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del dataset de origen (AI4Bharat Rasa) para usos derivados.
- No se documenta control de prosodia, emoción, velocidad ni énfasis, lo que limita aplicaciones que requieran entonación expresiva.
- El campo `inference: false` en la model card indica que la inferencia no está habilitada en el widget de Hugging Face; es necesario descargar los pesos y ejecutarlos localmente.
- No hay información sobre el proceso de evaluación subjetiva (MOS) ni sobre naturalidad percibida por hablantes nativos, solo métricas objetivas de reconocimiento automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo comparado IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo comparado indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparado mms-tts-tam: https://huggingface.co/facebook/mms-tts-tam
- Repositorio Indic-TTS de AI4Bharat: https://github.com/AI4Bharat/Indic-TTS
- Muestras de audio femeninas: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil/resolve/main/samples/female_1.wav y https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil/resolve/main/samples/female_2.wav
