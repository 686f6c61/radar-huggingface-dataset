# sulabhkatiyar/indic-tiny-tts-assamese

## Resumen

Indic Tiny TTS: Assamese es un modelo de síntesis de voz (text-to-speech) desarrollado por sulabhkatiyar, diseñado específicamente para el idioma asamés. Forma parte de la colección INDIC TINY TTS MODELS, compuesta por 12 modelos ligeros, uno por idioma, que cubren 11 lenguas indias y el inglés indio. El modelo convierte texto en asamés (escritura bengalí-asamesa) en audio de 24 kHz con dos voces disponibles, femenina y masculina.

La propuesta central del modelo es la eficiencia extrema: con solo 8,9 millones de parámetros según los pesos en safetensors (la model card indica 22,5 millones, discrepancia que conviene tener en cuenta), es capaz de sintetizar voz a 38 veces la velocidad de tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo de CPU x86, sin necesidad de GPU. Esto lo sitúa como una opción viable para despliegue en dispositivos de bajos recursos, sistemas embebidos o aplicaciones de accesibilidad donde el coste computacional es crítico.

El modelo se entrena sobre los datos de AI4Bharat Rasa (voces femenina y masculina en asamés) a 24 kHz, y se distribuye con licencia CC-BY-4.0, lo que permite uso comercial con atribución. Su relevancia actual radica en que ofrece una calidad de síntesis competitiva (3,07 % CER en FLORES-200) frente a modelos mucho mayores como IndicF5 (350,6 M) o indic-parler-tts (937,8 M), a una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS ligero; se distribuye en ONNX y safetensors) |
| Parametros totales | 8.933.641 (safetensors); la model card indica 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | asamés (as) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema de sintesis de voz ligero optimizado para inferencia en CPU, distribuido tanto en formato safetensors (PyTorch) como ONNX. No se especifica si emplea un esquema tipo VITS, FastSpeech, o un modelo acustico con vocoder neuronal separado. El tag "onnx" y "on-device" sugiere un diseno orientado a despliegue en entornos con recursos limitados.

El entrenamiento se realizo sobre el dataset sulabhkatiyar/indic-tts-mini-24k, derivado de las voces femenina y masculina en asames de AI4Bharat Rasa a 24 kHz, a su vez extraido de sulabhkatiyar/indic-tts-multilingual-prepared. No se especifica el numero de tokens, horas de audio ni si hubo etapas de RLHF o ajuste fino adicional. La model card menciona que el modelo "lee escritura asamesa" y que dispone de dos voces seleccionables mediante el parametro `voice` ("female" o "male").

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en escritura asamesa.
- Dos voces disponibles: femenina (`voice="female"`) y masculina (`voice="male"`).
- Salida de audio a 24 kHz.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecucion en un solo hilo de CPU (optimizado para entornos con pocos recursos).
- Modelo monoidioma: no soporta otros idiomas distintos del asames.
- No se documentan capacidades de clonacion de voz, control de prosodia avanzado, tool calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- **Lectura de noticias y contenido web en asames**: el modelo puede convertir articulos o textos de noticias en audio para consumo pasivo, con una tasa de error de caracteres del 3,07 % en frases de noticias de FLORES-200, adecuada para narracion automatizada.
- **Accesibilidad para personas con discapacidad visual**: integrado en lectores de pantalla o aplicaciones de sintesis de voz en asames, funcionando en CPU de portatiles o moviles sin GPU, lo que reduce el coste del dispositivo.
- **Asistentes de voz en dispositivos embebidos**: al ejecutarse 38 veces mas rapido que tiempo real en un hilo de CPU M1, es viable en altavoces inteligentes, sistemas de infoentretenimiento o terminales de bajo consumo que requieran respuestas habladas en asames.
- **Generacion de audiolibros y contenido educativo**: sintesis por lotes de material didactico o libros en asames, donde el bajo coste computacional permite procesar grandes volumenes de texto en servidores sin GPU.
- **Sistemas de anuncios publicos y senaletica hablada**: generacion de mensajes de audio para estaciones, aeropuertos o edificios publicos en asames, con voces femenina y masculina para distintos contextos.
- **Prototipado rapido de interfaces de voz**: al ser un modelo de 0,2 GB y ejecutable en CPU, permite a desarrolladores iterar sobre productos de voz en asames sin infraestructura GPU dedicada.
- **Investigacion en TTS de bajos recursos**: sirve como linea base ligera para comparar tecnicas de sintesis en lenguas indias con pocos recursos, dado su tamano reducido y su licencia permisiva.

## Benchmarks y rendimiento

Resultados de la model card (CER = tasa de error de caracteres, menor es mejor):

**FLORES-200, frases de noticias (100)**

| Modelo | Tamano | CER, % | Resultado |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **3,07** | — |
| ai4bharat/IndicF5 | 350,6 M | 2,28 | mejor el suyo |
| ai4bharat/indic-parler-tts | 937,8 M | 3,82 | equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 4,15 | mejor el nuestro |
| facebook/mms-tts-asm | 29,1 M | 5,65 | mejor el nuestro |
| AI4Bharat/Indic-TTS (as.zip) | 65,6 M | 6,71 | mejor el nuestro |
| multilingual-tts/VITS-OpenBible-Assamese | 29,1 M | 6,89 | mejor el nuestro |

**Frases de test reservadas (296)**

| Modelo | Tamano | CER, % | Resultado |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **5,93** | — |
| AI4Bharat/Indic-TTS (as.zip) | 65,6 M | 10,46 | mejor el nuestro |
| facebook/mms-tts-asm | 29,1 M | 15,16 | mejor el nuestro |
| ai4bharat/vits_rasa_13 | 31,3 M | 6,69 | equivalente |

**Modelos mayores, mismas frases reservadas**

- Misma tasa de error que ai4bharat/indic-parler-tts con 1/42 del tamano y ~132 veces mas rapido en T4.
- ~145 veces mas rapido que ai4bharat/IndicF5 en T4.

**Velocidad**

| Hardware | Configuracion | Mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo ocupa 0,2 GB en disco y puede ejecutarse integramente en CPU y RAM.
- **GPU recomendadas**: no necesarias. En caso de usarse, una NVIDIA T4 ofrece 62x tiempo real; GPUs mayores no aportan ventaja significativa dado el tamano del modelo.
- **CPU**: funciona en un solo hilo tanto en x86 (7x tiempo real en Intel Xeon @ 2,20 GHz) como en Apple M1 (38x tiempo real).
- **Consumer GPU**: no aplica; el modelo esta pensado para CPU. Cualquier GPU consumer (RTX 4090, etc.) lo ejecutaria sin problema pero no es el escenario objetivo.
- **Opciones de despliegue**: PyTorch y ONNX Runtime (formatos safetensors y ONNX incluidos). No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS).
- **Latencia y throughput**: factor de tiempo real de 0,026 en M1 (38x), 0,136 en x86 (7x) y 0,016 en T4 (62x), medidos sobre 30 frases reservadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | CER FLORES-200, % | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS Assamese** | 22,5 M (card) / 8,9 M (safetensors) | asames | 3,07 | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | indio (multi) | 2,28 | no disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | indio (multi) | 3,82 | no disponible | Hugging Face |
| facebook/mms-tts-asm | 29,1 M | asames | 5,65 | no disponible | Hugging Face |
| ai4bharat/vits_rasa_13 | 31,3 M | asames | 4,15 | no disponible | Hugging Face |

El modelo destaca por su relacion calidad/tamano: iguala o supera en CER a modelos de 29-65 M y se aproxima a modelos de 350-937 M, con un coste de inferencia orders de magnitud menor. IndicF5 obtiene mejor CER (2,28 %) pero es 15 veces mayor y ~145 veces mas lento en T4.

## Limitaciones y advertencias

- **Monoidioma**: solo sintetiza asames; no soporta otros idiomas ni transliteracion automatica.
- **Discrepancia de parametros**: la model card indica 22,5 M pero los safetensors contienen 8.933.641 parametros; conviene verificar el conteo real antes de planificar recursos.
- **Riesgo de alucinacion acustica**: como todo TTS, puede producir pronunciaciones erroneas en palabras fuera de dominio, nombres propios o numeros; el CER del 5,93 % en test reservado indica errores no despreciables.
- **Sin datos de sesgo**: no se documentan sesgos de genero, dialecto o prosodia; las dos voces provienen de un unico dataset (AI4Bharat Rasa), lo que limita la diversidad de estilos.
- **Licencia CC-BY-4.0**: permite uso comercial con atribucion; es necesario citar al autor y la licencia en productos derivados.
- **Sin soporte documentado para pipelines LLM**: no es compatible con vLLM, TGI ni Ollama; el despliegue debe hacerse via PyTorch u ONNX Runtime.
- **Contexto y prosodia**: no se documenta la longitud maxima de texto de entrada ni control de prosodia, emocion o velocidad; el uso en produccion requerira trocear textos largos.
- **Fecha de creacion futura**: el repositorio figura creado en 2026-11-04, lo que puede indicar metadatos inconsistentes; verificar antes de confiar en ellos.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Coleccion INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingue: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Benchmark FLORES-200 (imagen): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese/resolve/main/assets/bench_flores.png
- Benchmark Rasa (imagen): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese/resolve/main/assets/bench_rasa.png
- Benchmark modelos mayores (imagen): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese/resolve/main/assets/bench_big.png
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
