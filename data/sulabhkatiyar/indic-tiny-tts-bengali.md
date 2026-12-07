# sulabhkatiyar/indic-tiny-tts-bengali

## Resumen

Indic Tiny TTS: Bengali es un modelo de síntesis de voz (text-to-speech) extremadamente compacto, desarrollado por sulabhkatiyar, especializado en la lectura de texto en escritura bengalí. Con 8,9 millones de parámetros en los pesos safetensors publicados (la model card cita 22,5 millones como cifra de referencia del sistema completo), resuelve el problema de la síntesis de voz de calidad en bengalí sin necesidad de GPU, algo relevante para despliegues en dispositivos y aplicaciones de accesibilidad en regiones con infraestructura limitada.

Forma parte de la colección INDIC TINY TTS MODELS, que agrupa 12 modelos pequeños, uno por idioma, para 11 lenguas indias y el inglés indio. El modelo ofrece dos voces, femenina y masculina, y se distribuye en formato ONNX y safetensors, lo que facilita su integración tanto en PyTorch como en ONNX Runtime.

Su relevancia actual radica en la relación calidad/tamaño: en las pruebas publicadas por el autor, obtiene una tasa de error de caracteres (CER) de 2,10 % en frases de noticias de FLORES-200, inferior a la de cinco modelos abiertos de bengalí de tamaño similar o mayor, y comparable a la de modelos 16 y 42 veces más grandes, con una velocidad de 38 veces tiempo real en un solo hilo de CPU Apple M1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS ligero; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.932.745 en safetensors (la model card cita 22,5 M como cifra del sistema) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors y ONNX |
| Idiomas soportados | Bengalí (bn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es VITS, FastSpeech, un transformer ligero u otra familia). Se trata de un modelo de síntesis de voz condicionado por texto, con dos voces (femenina y masculina) seleccionables mediante el parámetro `voice`, y entrenado sobre audio a 24 kHz.

Los datos de entrenamiento proceden del dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de bengalí de AI4Bharat Rasa a 24 kHz, derivadas a su vez del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia el dataset ai4bharat/Rasa. No se indica en la información disponible el número de tokens, horas de audio ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La innovación destacable es la eficiencia: inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime, y un factor de tiempo real de 0,026 en un hilo de CPU M1.

## Capacidades

- Síntesis de voz a partir de texto en escritura bengalí, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en dispositivos de recursos limitados (on-device), gracias a su tamaño reducido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo exclusivamente TTS.
- Capacidad multilingüe limitada al bengalí; no se indica soporte de otras lenguas.

## Casos de uso

- Lectura de noticias y contenido web en bengalí: el modelo sintetiza frases de noticias con un CER del 2,10 % en FLORES-200, adecuado para servicios de lectura automática de artículos.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU a 38 veces tiempo real en un M1, puede integrarse en lectores de pantalla locales sin depender de la nube.
- Asistentes de voz en dispositivos de gama baja: su tamaño (8,9 M de parámetros en safetensors) permite desplegarlo en teléfonos y dispositivos embebidos con recursos limitados.
- Audiolibros y contenido educativo: las dos voces permiten alternar narradores en materiales formativos o cuentos en bengalí.
- Sistemas de anuncios y avisos automatizados: generación de avisos hablados en transporte, sanidad o administración pública para población bengalí.
- Integración en aplicaciones de mensajería y chatbots de voz: la inferencia rápida en CPU facilita respuestas de voz en tiempo real en servidores modestos.
- Pruebas de concepto y prototipado de productos de voz para el mercado de Bengala: la licencia CC BY 4.0 permite uso comercial con atribución, lo que reduce la fricción legal en prototipos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (CER = tasa de error de caracteres, menor es mejor).

Frases de noticias de FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 2,10 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,70 | Mejor el suyo |
| ai4bharat/indic-parler-tts | 937,8 M | 2,27 | Igual |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,18 | Mejor el nuestro |
| SYSPIN/vits_Bengali_Female + Male | 29,1 M | 3,50 | Mejor el nuestro |
| facebook/mms-tts-ben | 29,1 M | 4,86 | Mejor el nuestro |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | 5,48 | Mejor el nuestro |
| AI4Bharat/Indic-TTS (bn.zip) | 65,6 M | 5,52 | Mejor el nuestro |

Frases de test reservadas (300 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,58 | — |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | 7,13 | Mejor el nuestro |
| AI4Bharat/Indic-TTS (bn.zip) | 65,6 M | 7,99 | Mejor el nuestro |
| SYSPIN/vits_Bengali_Female + Male | 29,1 M | 8,49 | Mejor el nuestro |
| facebook/mms-tts-ben | 29,1 M | 9,01 | Mejor el nuestro |
| ai4bharat/vits_rasa_13 | 31,3 M | 5,00 | Mejor el nuestro |

Comparación con modelos mayores en las mismas frases reservadas (40 frases): mismo CER que ai4bharat/IndicF5 (3,78 % frente a 4,08 % de este modelo) con 1/16 del tamaño y unas 180 veces más rápido en una T4; mismo CER que ai4bharat/indic-parler-tts (7,05 % frente a 4,08 %) con 1/42 del tamaño y unas 123 veces más rápido en una T4.

Velocidad:

| Hardware | Configuracion | Factor de tiempo real | Veces mas rapido que tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU, Kaggle) | PyTorch, 1 hilo | 0,136 | 7x |
| CPU Apple M1 (portatil) | PyTorch, 1 hilo | 0,026 | 38x |
| GPU NVIDIA T4 | PyTorch | 0,016 | 62x |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa unos 0,2 GB en el repositorio y los pesos safetensors suman 8,9 M de parámetros, por lo que cabe holgadamente en memoria de cualquier dispositivo.
- GPU recomendadas: no son necesarias; si se usa GPU, una NVIDIA T4 ya ofrece 62 veces tiempo real.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo núcleo; en un hilo de CPU x86 alcanza 7 veces tiempo real.
- Opciones de despliegue: PyTorch y ONNX Runtime según la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a este TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en CPU x86 de un hilo, 0,026 en CPU M1 y 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLORES-200, % | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M (8,9 M en safetensors) | No aplica | 2,10 | CC BY 4.0 | Hugging Face (safetensors y ONNX) |
| ai4bharat/IndicF5 | 350,6 M | No aplica | 1,70 | No disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No aplica | 2,27 | No disponible en la informacion | Hugging Face |
| facebook/mms-tts-ben | 29,1 M | No aplica | 4,86 | No disponible en la informacion | Hugging Face |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | No aplica | 5,48 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo soporta bengalí (bn); no se documentan otras lenguas.
- El CER de 2,10 % en FLORES-200 sube a 3,58 % en frases de test reservadas, por lo que la calidad puede degradarse con dominios alejados del entrenamiento.
- No se detalla la arquitectura ni el proceso de entrenamiento, lo que dificulta evaluar sesgos acústicos o de pronunciación.
- No hay información sobre sesgos de género, dialecto o registro; las dos voces disponibles son femenina y masculina, sin variedades regionales documentadas.
- Riesgo de errores de pronunciación en nombres propios, siglas y números no presentes en los datos de entrenamiento; la model card no documenta normalización de texto.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar al autor y la licencia.
- No se documentan limitaciones de longitud de entrada; al ser un modelo TTS, la longitud se gestiona por fragmentos de texto, no por ventana de contexto.
- La cifra de parámetros difiere entre la model card (22,5 M) y los safetensors publicados (8,9 M); conviene verificar qué artefacto se usa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo comparable ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo comparable ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparable facebook/mms-tts-ben: https://huggingface.co/facebook/mms-tts-ben
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
