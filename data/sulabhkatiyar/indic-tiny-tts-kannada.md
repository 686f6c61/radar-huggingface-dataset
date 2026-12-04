# sulabhkatiyar/indic-tiny-tts-kannada

## Resumen

Indic Tiny TTS: Kannada es un modelo de sintesis de voz (text-to-speech) especifico para el idioma kannada, desarrollado por el usuario independiente sulabhkatiyar como parte de la coleccion "Indic Tiny TTS Models", que agrupa doce modelos diminutos, uno por idioma, para once lenguas indias y el ingles indio. El modelo convierte texto en escritura kannada en audio de 24 kHz con dos voces disponibles (femenina y masculina), y su proposito principal es ofrecer sintesis de voz de calidad competitiva en un paquete extremadamente ligero que funcione en CPU sin necesidad de GPU.

La relevancia del modelo radica en su relacion tamano-rendimiento: con tan solo 8,9 millones de parametros segun los pesos safetensors (la model card declara 22,5 millones), logra una tasa de error de caracteres (CER) de 1,05 % en frases periodisticas de FLORES-200, inferior a la de cinco modelos abiertos de kannada de mayor tamano, y equivalente a la de modelos hasta 42 veces mas grandes como ai4bharat/indic-parler-tts o ai4bharat/IndicF5. Ademas, alcanza un factor de tiempo real de 0,026 en un solo hilo de CPU Apple M1 (38 veces mas rapido que tiempo real) y 0,136 en un hilo de CPU x86 (7 veces mas rapido).

El modelo se distribuye en formatos safetensors y ONNX, lo que facilita su despliegue en dispositivos de borde y entornos sin aceleracion por hardware. Esta orientado a aplicaciones de lectura de texto, accesibilidad y asistentes de voz en kannada donde el coste computacional y la latencia sean criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS tipo VITS/end-to-end, no confirmado explicitamente en la informacion) |
| Parametros totales | 8.933.897 (safetensors); la model card declara 22,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors y ONNX |
| Idiomas soportados | Kannada (kn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | Femenina y masculina |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema text-to-speech end-to-end que opera sobre texto en escritura kannada y genera audio a 24 kHz. El modelo se ofrece en dos formatos de pesos (safetensors para PyTorch y ONNX para inferencia en runtime ONNX), lo que sugiere un diseno orientado al despliegue en CPU y dispositivos de borde. No se especifica en la informacion proporcionada si emplea un esquema VITS, FastSpeech u otra arquitectura, ni si incorpora decodificacion especulativa u otras innovaciones de atencion.

En cuanto a los datos de entrenamiento, la model card indica que se utilizo el dataset sulabhkatiyar/indic-tts-mini-24k, que combina la voz masculina de AI4Bharat Rasa (derivada del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared) y la voz femenina del corpus LIMMITS / SYSPIN, todo a 24 kHz. Tambien se mencionan los datasets ai4bharat/Rasa y iAkashPaul/limmits-2024. No se especifica el numero de horas de audio, el numero de tokens de texto ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo TTS, el entrenamiento se basa en pares texto-audio supervisados.

## Capacidades

- Sintesis de voz a partir de texto en escritura kannada, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina (`voice="male"`).
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Alta eficiencia computacional: factor de tiempo real de 0,026 en un hilo de CPU Apple M1 y 0,136 en un hilo de CPU x86.
- Rendimiento en GPU: factor de tiempo real de 0,016 en una NVIDIA T4.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento; es exclusivamente un modelo de sintesis de voz.
- Capacidad multilingue limitada al kannada (kn).

## Casos de uso

- Lectura de noticias y articulos en kannada: el modelo puede convertir texto periodistico en audio con una CER de 1,05 % en frases de FLORES-200, adecuado para servicios de lectura automatizada o podcasts generados.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla y aplicaciones de sintesis de voz en kannada que se ejecuten en dispositivos sin GPU, gracias a su bajo coste computacional y su velocidad en CPU.
- Asistentes de voz en dispositivos de borde: despliegue en telefonos, Raspberry Pi o navegadores mediante ONNX Runtime, donde el modelo puede sintetizar respuestas en tiempo real con un solo hilo de CPU.
- Sistemas de anuncios publicos y transporte: generacion de locuciones en kannada para estaciones, aeropuertos o aplicaciones de movilidad, con dos voces para alternar segun el contexto.
- Audiolibros y contenido educativo: conversion de material didactico o literario en kannada a audio, aprovechando la velocidad de sintesis (38 veces tiempo real en M1) para procesar grandes volumenes de texto.
- Integracion en pipelines de atencion al cliente: sintesis de respuestas en kannada dentro de chatbots o sistemas IVR, donde la baja latencia y la ausencia de GPU reducen costes de infraestructura.
- Pruebas de calidad y evaluacion de TTS: el modelo sirve como referencia ligera para comparar CER y velocidad frente a modelos mayores en experimentos de investigacion sobre sintesis de voz en lenguas indias.

## Benchmarks y rendimiento

La model card presenta resultados de CER (tasa de error de caracteres, menor es mejor) en dos conjuntos de evaluacion.

**Frases periodisticas de FLORES-200 (100 frases):**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **1,05** | — |
| ai4bharat/IndicF5 | 350,6 M | 0,70 | Mejor el suyo |
| Sammy-Mohan/Kokoro-82M-Kannada | 131,4 M | 0,96 | Equivalente |
| AI4Bharat/Indic-TTS (kn.zip) | 65,6 M | 1,23 | Equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 1,78 | Mejor este modelo |
| SYSPIN/vits_Kannada_Female + Male | 29,1 M | 2,13 | Mejor este modelo |
| ai4bharat/indic-parler-tts | 937,8 M | 2,30 | Mejor este modelo |
| facebook/mms-tts-kan | 29,1 M | 3,31 | Mejor este modelo |
| multilingual-tts/VITS-OpenBible-Kannada | 29,1 M | 5,90 | Mejor este modelo |

**Frases de test reservadas (299 frases):**

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **3,66** | — |
| AI4Bharat/Indic-TTS (kn.zip) | 65,6 M | 3,84 | Equivalente |
| facebook/mms-tts-kan | 29,1 M | 9,42 | Mejor este modelo |
| Sammy-Mohan/Kokoro-82M-Kannada | 131,4 M | 3,68 | Equivalente |
| ai4bharat/vits_rasa_13 | 31,3 M | 4,12 | Equivalente |
| SYSPIN/vits_Kannada_Female + Male | 29,1 M | 6,16 | Mejor este modelo |

**Comparacion con modelos mayores en las mismas frases reservadas:**

| Modelo | Tamano | Frases | CER, % | CER de este modelo, % | Resultado |
|---|---:|---:|---:|---:|---|
| ai4bharat/IndicF5 | 350,6 M | 40 | 2,44 | 3,71 | Equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 3,27 | 3,71 | Equivalente |

**Velocidad:**

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 GPU | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en GPU; el modelo pesa aproximadamente 0,2 GB en el repositorio y puede ejecutarse integramente en CPU.
- GPU recomendadas: NVIDIA T4 es suficiente y alcanza un factor de tiempo real de 0,016; no se requiere A100 ni H100. Cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada; el modelo esta disenado para CPU.
- Opciones de despliegue: PyTorch (safetensors) y ONNX Runtime; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: 38 veces mas rapido que tiempo real en un solo hilo de CPU Apple M1, 7 veces en un hilo de CPU x86 Intel Xeon y 62 veces en GPU T4, medido sobre 30 frases reservadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLORES-200, % | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS: Kannada** | 22,5 M (8,9 M en safetensors) | No aplica | 1,05 | CC-BY-4.0 | Hugging Face, safetensors y ONNX |
| ai4bharat/IndicF5 | 350,6 M | No aplica | 0,70 | No disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No aplica | 2,30 | No disponible en la informacion | Hugging Face |
| Sammy-Mohan/Kokoro-82M-Kannada | 131,4 M | No aplica | 0,96 | No disponible en la informacion | Hugging Face |
| facebook/mms-tts-kan | 29,1 M | No aplica | 3,31 | No disponible en la informacion | Hugging Face |

El modelo destaca por ofrecer una CER comparable a modelos entre 6 y 42 veces mas grandes, con un coste computacional muy inferior y soporte explicito para CPU y ONNX.

## Limitaciones y advertencias

- El modelo solo soporta kannada; no es multilingue y no puede sintetizar otros idiomas.
- La model card declara 22,5 millones de parametros, mientras que los pesos safetensors contienen 8.933.897 parametros; esta discrepancia debe tenerse en cuenta al planificar recursos.
- No se detalla la arquitectura interna ni el volumen de datos de entrenamiento, lo que limita la reproducibilidad y la evaluacion independiente.
- Riesgo de errores de pronunciacion en palabras poco frecuentes, nombres propios o terminologia tecnica, reflejado en la CER de 3,66 % en frases reservadas.
- No se han documentado sesgos especificos de genero, dialecto o registro; las dos voces disponibles pueden no representar toda la variacion dialectal del kannada.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se especifican restricciones adicionales sobre el uso de las voces o los datos de entrenamiento subyacentes (Rasa, LIMMITS/SYSPIN), que podrian tener sus propias condiciones.
- Al ser un modelo TTS, no soporta tool calling, agentes ni razonamiento; no debe confundirse con un modelo de lenguaje.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los de CER y velocidad incluidos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada
- Coleccion Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento principal: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingue preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset LIMMITS 2024: https://huggingface.co/datasets/iAkashPaul/limmits-2024
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo Sammy-Mohan/Kokoro-82M-Kannada: https://huggingface.co/Sammy-Mohan/Kokoro-82M-Kannada
- Modelo facebook/mms-tts-kan: https://huggingface.co/facebook/mms-tts-kan
