# sulabhkatiyar/indic-tiny-tts-english

## Resumen

Indic Tiny TTS English es un modelo de sintesis de voz (text-to-speech) de muy reducido tamano desarrollado por sulabhkatiyar, orientado especificamente al ingles indio. Forma parte de la coleccion INDIC TINY TTS MODELS, compuesta por doce modelos ligeros, uno por idioma, que cubren once lenguas indias y el ingles indio. El modelo convierte texto en latin script en audio a 24 kHz con dos voces disponibles, femenina y masculina, y esta disenado para ejecutarse en CPU sin necesidad de GPU.

El modelo destaca por su eficiencia: con aproximadamente 22,5 millones de parametros (aunque el recuento real en safetensors es de 8.932.873 parametros), alcanza una tasa de error de caracteres (CER) del 1,08 % en frases de noticias de FLORES-200, inferior a la de otros cuatro modelos abiertos de ingles indio evaluados. Se distribuye en formatos PyTorch y ONNX, con pesos en safetensors, y su licencia CC-BY-4.0 permite uso comercial con atribucion.

Su relevancia actual reside en la combinacion de calidad competitiva, tamano minimo y velocidad de inferencia muy superior al tiempo real en hardware de consumo, lo que lo hace adecuado para despliegues en dispositivos, aplicaciones embebidas y servicios de sintesis de voz a gran escala donde el coste computacional es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS ligero; probablemente VITS o similar, no confirmado en la informacion) |
| Parametros totales | 8.932.873 (segun safetensors); la model card indica 22,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (ingles indio) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo | 24 kHz |
| Voces | Femenina y masculina |
| Script de entrada | Latin script |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema de sintesis de voz ligero con pesos en safetensors y exportacion a ONNX. No se especifica si emplea un esquema VITS, FastSpeech, o una arquitectura hibrida. El modelo fue entrenado sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina en ingles del corpus LIMMITS / SYSPIN del Indian Institute of Science, muestreado a 24 kHz. Tambien se referencia el dataset iAkashPaul/limmits-2024.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores. La model card menciona que el modelo lee texto en latin script y que fue evaluado con frases de noticias de FLORES-200 y con un conjunto de test reservado de 300 frases, lo que sugiere un enfoque de entrenamiento supervisado sobre pares texto-audio.

## Capacidades

- Sintesis de voz a partir de texto en ingles indio, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Lectura de texto en latin script.
- Ejecucion en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Inferencia en dispositivos (on-device) gracias a su reducido tamano.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.
- No se mencionan capacidades multilingues mas alla del ingles indio.

## Casos de uso

- **Lectura de noticias y articulos en voz alta**: el modelo sintetiza frases de noticias con una CER del 1,08 % en FLORES-200, lo que lo hace adecuado para aplicaciones de lectura automatica de contenido periodistico en ingles indio.
- **Asistentes de voz en dispositivos moviles o embebidos**: al ejecutarse 38 veces mas rapido que el tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo x86, puede integrarse en aplicaciones sin GPU para respuestas habladas.
- **Accesibilidad para personas con discapacidad visual**: sintesis de texto a voz en tiempo real en lectores de pantalla y aplicaciones de accesibilidad que funcionan en hardware de bajo coste.
- **Sistemas de atencion al cliente automatizada**: generacion de respuestas habladas en ingles indio para IVR y chatbots telefonicos, con dos voces para personalizar la interaccion.
- **Generacion de audio para contenido educativo**: conversion de material didactico escrito a audio para plataformas de aprendizaje en linea, con la ventaja de no requerir GPU.
- **Prototipado rapido de interfaces de voz**: gracias a su tamano de 0,2 GB y a la exportacion ONNX, permite iterar rapidamente en el desarrollo de productos de voz sin infraestructura costosa.
- **Sintesis por lotes en servidores CPU**: con un factor de tiempo real de 0,136 en un solo hilo x86, puede procesar grandes volumenes de texto a audio en servidores sin GPU.

## Benchmarks y rendimiento

### FLORES-200 (100 frases de noticias)

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **1,08** | — |
| hexgrad/Kokoro-82M (af_heart, am_fenrir) | 81,8 M | 0,46 | Mejor el suyo |
| ai4bharat/indic-parler-tts | 937,8 M | 1,06 | Igual |
| github.com/AI4Bharat/Indic-TTS (en.zip) | 65,6 M | 2,09 | Mejor el nuestro |
| myshell-ai/MeloTTS-English (EN_INDIA) | 152,4 M | 3,07 | Mejor el nuestro |
| coqui/XTTS-v2 | 466,9 M | 3,60 | Igual |
| facebook/mms-tts-eng | 29 M | 4,22 | Mejor el nuestro |
| SYSPIN/vits_English_Female + Male | 29,1 M | 14,82 | Mejor el nuestro |

### Conjunto de test reservado (300 frases)

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **2,94** | — |
| hexgrad/Kokoro-82M (af_heart, am_fenrir) | 81,8 M | 2,06 | Mejor el suyo |
| github.com/AI4Bharat/Indic-TTS (en.zip) | 65,6 M | 6,10 | Mejor el nuestro |
| myshell-ai/MeloTTS-English (EN_INDIA) | 152,4 M | 7,99 | Mejor el nuestro |
| facebook/mms-tts-eng | 29 M | 9,02 | Mejor el nuestro |
| SYSPIN/vits_English_Female + Male | 29,1 M | 14,01 | Mejor el nuestro |

### Modelos de mayor tamano, mismas frases reservadas

| Modelo | Tamano | Frases | CER, % | Este modelo, mismas frases, % | Resultado |
|---|---:|---:|---:|---:|---|
| coqui/XTTS-v2 | 466,9 M | 40 | 3,79 | 2,80 | Igual |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 3,22 | 2,80 | Igual |

### Velocidad

| Hardware | Configuracion | Mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 GPU | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no requiere GPU; en CPU el modelo ocupa aproximadamente 0,2 GB en disco y una fraccion minima de RAM (los pesos son de ~9 M de parametros en safetensors).
- **GPU recomendadas**: no son necesarias; el modelo esta disenado para CPU. En caso de usar GPU, una NVIDIA T4 ofrece un factor de tiempo real de 0,016 (62x mas rapido que tiempo real).
- **Cabe en GPU de consumo**: si, en cualquier GPU consumer, aunque su uso previsto es CPU.
- **Opciones de despliegue**: PyTorch, ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- **Latencia y throughput**: 7x tiempo real en un hilo de CPU x86 (Intel Xeon @ 2,20 GHz), 38x en un hilo de CPU Apple M1, 62x en GPU T4. El factor de tiempo real es de 0,136 en x86, 0,026 en M1 y 0,016 en T4 (menor es mas rapido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS English** | 8,9 M (real) / 22,5 M (card) | No aplica (TTS) | 1,08 % | CC-BY-4.0 | Hugging Face |
| hexgrad/Kokoro-82M | 81,8 M | No aplica (TTS) | 0,46 % | No disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No aplica (TTS) | 1,06 % | No disponible en la informacion | Hugging Face |
| facebook/mms-tts-eng | 29 M | No aplica (TTS) | 4,22 % | No disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea de sintesis de voz en ingles indio. Indic Tiny TTS English ofrece una calidad cercana a modelos mucho mayores (indic-parler-tts, 937,8 M) con un tamano 42 veces menor y una velocidad aproximadamente 110 veces superior en T4, segun la model card. Kokoro-82M obtiene mejor CER pero es casi cuatro veces mas grande y no esta especializado en ingles indio.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos en la informacion disponible; al estar entrenado con voces del corpus LIMMITS/SYSPIN, puede reflejar las caracteristicas de los hablantes de dicho corpus.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto; sin embargo, la sintesis puede producir errores de pronunciacion en palabras fuera del dominio de entrenamiento (nombres propios, terminos tecnicos, siglas).
- **Limitaciones de contexto o idioma**: el modelo solo soporta ingles indio y lectura en latin script; no se ha evaluado en otros idiomas ni en otros scripts.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- **Caveats para produccion**: el modelo esta marcado con `inference: false` en la model card, lo que puede indicar que la inferencia no esta habilitada en el Hub o que requiere configuracion adicional. No se dispone de informacion sobre el proceso de entrenamiento ni sobre la arquitectura interna, lo que limita la capacidad de modificar o ajustar el modelo. La discrepancia entre los parametros reportados (22,5 M en la card frente a 8,9 M en safetensors) debe tenerse en cuenta al planificar recursos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-english)
- [Coleccion INDIC TINY TTS MODELS](https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d)
- [Dataset sulabhkatiyar/indic-tts-mini-24k](https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k)
- [Dataset iAkashPaul/limmits-2024](https://huggingface.co/datasets/iAkashPaul/limmits-2024)
- [Repositorio AI4Bharat/Indic-TTS](https://github.com/AI4Bharat/Indic-TTS)
- [Modelo hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [Modelo ai4bharat/indic-parler-tts](https://huggingface.co/ai4bharat/indic-parler-tts)
- [Modelo myshell-ai/MeloTTS-English](https://huggingface.co/myshell-ai/MeloTTS-English)
- [Modelo coqui/XTTS-v2](https://huggingface.co/coqui/XTTS-v2)
- [Modelo facebook/mms-tts-eng](https://huggingface.co/facebook/mms-tts-eng)
