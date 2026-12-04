# sulabhkatiyar/indic-tiny-tts-hindi

## Resumen

Indic Tiny TTS: Hindi es un modelo de síntesis de voz (text-to-speech) para hindi, desarrollado por el usuario independiente sulabhkatiyar dentro de una colección de 12 modelos minúsculos orientados a lenguas indias. Su propósito es generar audio en hindi a partir de texto en escritura devanagari con un coste computacional mínimo: el autor declara 22,5 millones de parámetros en la model card, aunque el recuento real de pesos en safetensors asciende a 8.933.641. Está pensado para ejecutarse en CPU, sin GPU, con PyTorch u ONNX Runtime, lo que lo sitúa en la categoría de TTS on-device.

La relevancia del modelo reside en su relación entre calidad y tamaño: según las mediciones del autor, obtiene una tasa de error de caracteres (CER) del 1,64 % en frases de noticias de FLORES-200 y del 3,03 % en un conjunto de test reservado de 300 frases, resultados comparables a modelos entre 4 y 40 veces más grandes como Kokoro-82M, IndicF5 o indic-parler-tts. Además, ofrece dos voces, femenina y masculina, y funciona a 7 veces más rápido que el tiempo real en un hilo de CPU x86 y a 38 veces en un núcleo de Apple M1.

El modelo forma parte de una familia más amplia de TTS minúsculos para 11 lenguas indias y para inglés indio, distribuida bajo licencia CC-BY-4.0. Su diseño lo hace adecuado para entornos con recursos limitados, aplicaciones de accesibilidad y sistemas embebidos donde no hay GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS minúsculo; el autor no detalla la arquitectura en la información proporcionada) |
| Parametros totales | 8.933.641 según safetensors; la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | hindi (hi), en escritura devanagari |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo; el autor solo indica que es un modelo TTS minúsculo con soporte para PyTorch y ONNX Runtime y que lee escritura devanagari. No se especifican el tipo de decoder, el vocoder ni si emplea componentes de difusión, autoregresivos o híbridos.

En cuanto al entrenamiento, el modelo se entrenó con el subconjunto de 8 horas por voz del dataset sulabhkatiyar/indic-tts-mini-24k (fichero index/pilot.parquet), derivado de las voces hindi femenina y masculina de AI4Bharat Rasa a 24 kHz. Este dataset procede a su vez de sulabhkatiyar/indic-tts-multilingual-prepared. No se documentan el número de tokens de texto, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO, algo poco habitual en modelos TTS. Tampoco se describe ninguna innovación técnica específica más allá de la eficiencia computacional.

## Capacidades

- Síntesis de voz en hindi a partir de texto en devanagari, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con PyTorch u ONNX Runtime.
- Ejecución on-device: el autor la etiqueta explícitamente como orientada a dispositivos y CPU.
- Rendimiento en tiempo real o superior: factor de tiempo real de 0,136 en un hilo de CPU x86 y 0,026 en Apple M1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del hindi.

## Casos de uso

- Lectura de textos en hindi para accesibilidad: el modelo convierte artículos, documentos o interfaces en audio inteligible con una CER del 3 % en test reservado, adecuada para usuarios con discapacidad visual en dispositivos sin GPU.
- Asistentes de voz en aplicaciones móviles: al ejecutarse en CPU con un factor de tiempo real de 0,026 en Apple M1, puede integrarse en apps nativas para responder en hindi sin depender de servicios en la nube.
- Sistemas de anuncios y avisos automatizados: con dos voces disponibles, permite generar mensajes pregrabados o dinámicos para transporte público, comercios o administraciones que operan en hindi.
- Audiolibros y contenido educativo de bajo coste: la velocidad de síntesis (7× tiempo real en un hilo x86) permite procesar grandes volúmenes de texto en servidores modestos sin aceleradores.
- Integración en pipelines de CI/CD para pruebas de voz: al ser un modelo de 0,2 GB y ejecutable en CPU, se puede usar en tests automatizados de interfaces de voz sin aprovisionar GPU.
- Sistemas embebidos y de borde: su tamaño reducido y su soporte ONNX lo hacen viable en dispositivos con recursos limitados, como terminales de información o electrodomésticos con interfaz hablada en hindi.
- Generación de doblaje o locución de prototipos: para maquetas y demos de productos dirigidos al mercado hindi, sustituyendo grabaciones humanas en fases tempranas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. CER = tasa de error de caracteres, menor es mejor.

Frases de noticias FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 1,64 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,02 | Mejor el suyo |
| Indic-TTS (hi.zip) | 65,6 M | 1,33 | Mejor el suyo |
| hexgrad/Kokoro-82M | 81,8 M | 1,56 | Equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,23 | Mejor el nuestro |
| coqui/XTTS-v2 | 466,9 M | 2,37 | Mejor el nuestro |
| facebook/mms-tts-hin | 29,1 M | 3,83 | Mejor el nuestro |
| SYSPIN/vits_Hindi | 29,1 M | 5,58 | Mejor el nuestro |

Frases de test reservadas (300 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,03 | — |
| Indic-TTS (hi.zip) | 65,6 M | 3,21 | Equivalente |
| hexgrad/Kokoro-82M | 81,8 M | 3,29 | Equivalente |
| piper-voices (hi_IN-rohan-medium) | 15,8 M | 3,80 | Mejor el nuestro |
| piper-voices (hi_IN-priyamvada-medium) | 15,8 M | 4,53 | Mejor el nuestro |
| facebook/mms-tts-hin | 29,1 M | 9,00 | Mejor el nuestro |
| SYSPIN/vits_Hindi | 29,1 M | 11,82 | Mejor el nuestro |

Comparación con modelos grandes en las mismas frases reservadas:

| Modelo | Tamano | CER, % | Resultado |
|---|---:|---:|---|
| coqui/XTTS-v2 | 466,9 M | 21,33 | Mejor el nuestro (3,03 %) |
| ai4bharat/IndicF5 | 350,6 M | 1,99 | Equivalente (2,15 % en las mismas frases) |
| ai4bharat/indic-parler-tts | 937,8 M | 2,22 | Equivalente (2,15 % en las mismas frases) |

Velocidad declarada por el autor:

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo cabe holgadamente en cualquier tarjeta con unos pocos cientos de MB de memoria, dado su tamaño de pesos (repo de 0,2 GB).
- GPU recomendadas: el autor reporta resultados en NVIDIA T4 (62× tiempo real); no se documentan requisitos para A100 o H100, pero no serían necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, aunque el diseño está orientado a CPU.
- Despliegue: PyTorch y ONNX Runtime son los backends soportados explícitamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo de CPU x86 y de 0,026 en Apple M1; 62× tiempo real en T4. El autor indica que es 37× más rápido que coqui/XTTS-v2 en CPU y unas 110-170× más rápido que indic-parler-tts e IndicF5 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 8,9 M (declara 22,5 M) | no disponible | 1,64 % | CC-BY-4.0 | Hugging Face |
| hexgrad/Kokoro-82M | 81,8 M | no disponible | 1,56 % | no disponible en la información | Hugging Face |
| facebook/mms-tts-hin | 29,1 M | no disponible | 3,83 % | no disponible en la información | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | no disponible | 1,02 % | no disponible en la información | Hugging Face |
| piper-voices (hi_IN-rohan-medium) | 15,8 M | no disponible | no medido en FLORES; 3,80 % en test reservado | no disponible en la información | Hugging Face / rhasspy |

El modelo se posiciona como la opción más pequeña del grupo con calidad competitiva: iguala a Kokoro-82M e Indic-TTS en el test reservado con una fracción de los parámetros, y supera claramente a mms-tts-hin y a las voces VITS de SYSPIN, aunque IndicF5 mantiene ventaja en FLORES-200.

## Limitaciones y advertencias

- Solo soporta hindi en escritura devanagari; no se documenta soporte para otras lenguas ni para transliteración latina.
- El entrenamiento se basa en un subconjunto de 8 horas por voz, lo que limita la variedad de estilos, emociones y condiciones acústicas; puede generalizar peor fuera del dominio de noticias y del corpus Rasa.
- La model card declara 22,5 M de parámetros, mientras que los pesos safetensors suman 8.933.641; esta discrepancia debe tenerse en cuenta al planificar recursos.
- No se documentan sesgos específicos, pero al derivarse de un corpus de voces concretas puede heredar sesgos de pronunciación, registro y género.
- Riesgo de alucinación en TTS: no se documentan métricas de inteligibilidad en dominios ruidosos ni de robustez ante texto con errores, abreviaturas o números.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia en los productos derivados.
- La etiqueta `inference: false` en la model card puede indicar que la inferencia no está habilitada en el Hub; conviene verificar el código de uso antes de integrarlo.
- No se documentan mecanismos de control de prosodia, velocidad ni emoción más allá de la selección de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingüe: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
