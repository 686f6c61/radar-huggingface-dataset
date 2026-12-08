# sulabhkatiyar/indic-tiny-tts-gujarati

## Resumen

Indic Tiny TTS: Gujarati es un modelo de síntesis de voz (text-to-speech) para guyaratí desarrollado por sulabhkatiyar, publicado en Hugging Face bajo licencia CC-BY-4.0. Forma parte de la colección INDIC TINY TTS MODELS, compuesta por 12 modelos pequeños, uno por idioma, que cubren 11 lenguas indias y el inglés indio. El objetivo del proyecto es ofrecer síntesis de voz de calidad competitiva en hardware muy modesto, sin necesidad de GPU.

El modelo destaca por su tamaño reducido: según los pesos en safetensors, contiene 8.933.385 parámetros, aunque la model card declara 22,5 millones de parámetros, cifra que probablemente incluye componentes adicionales no almacenados en safetensors (posiblemente el vocoder o cabezas auxiliares). Ofrece dos voces, femenina y masculina, y lee directamente escritura guyaratí. Su relevancia actual radica en que iguala o supera en tasa de error de caracteres (CER) a modelos mucho mayores como IndicF5 o indic-parler-tts, con un coste computacional órdenes de magnitud inferior.

La arquitectura concreta no se detalla en la información disponible; la model card solo indica que se ejecuta con PyTorch o ONNX Runtime y que está pensado para inferencia en CPU (on-device). El repositorio ocupa 0,2 GB e incluye pesos en safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; ejecutable con PyTorch y ONNX Runtime) |
| Parámetros totales | 8.933.385 según safetensors; 22,5 M declarados en la model card |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | guyaratí (gu) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo (tipo de encoder de texto, decoder acústico ni vocoder). La model card únicamente indica que el modelo es ejecutable tanto con PyTorch como con ONNX Runtime, que está orientado a inferencia en CPU y que no requiere GPU. El tamaño declarado de 22,5 M de parámetros contrasta con los 8,93 M almacenados en safetensors, lo que sugiere que parte del sistema (posiblemente el vocoder) no se contabiliza en ese fichero.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de guyaratí de AI4Bharat Rasa a 24 kHz, derivadas a su vez del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia ai4bharat/Rasa como fuente. No se detalla el número de tokens, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO; en TTS estos procedimientos no son habituales, pero no se confirma su ausencia. La innovación principal es la relación calidad/tamaño: la model card afirma que el modelo logra la misma tasa de error que indic-parler-tts con 1/42 del tamaño y unas 112 veces más rápido en una T4, y que IndicF5 con 1/16 del tamaño y unas 142 veces más rápido.

## Capacidades

- Síntesis de voz a partir de texto en escritura guyaratí, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución on-device, adecuada para entornos con recursos limitados.
- Rendimiento en tiempo real muy superior al necesario: factor de tiempo real de 0,026 en un hilo de CPU Apple M1 y 0,136 en un hilo de CPU x86.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de noticias y artículos en guyaratí: el modelo sintetiza frases de estilo periodístico con una CER del 2,03 % en FLORES-200, por lo que es adecuado para convertir titulares y párrafos en audio con calidad inteligible.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU a 38 veces tiempo real en un M1, puede integrarse en lectores de pantalla locales sin depender de la nube.
- Asistentes de voz embebidos: su tamaño (repositorio de 0,2 GB) y su funcionamiento on-device permiten desplegarlo en dispositivos de gama baja o en el navegador mediante ONNX Runtime.
- Audiolibros y contenido educativo en guyaratí: las dos voces permiten alternar narradores en materiales didácticos o narraciones largas.
- Sistemas de anuncios y megafonía: la baja latencia (factor de tiempo real de 0,016 en T4) facilita la generación de avisos pregrabados bajo demanda.
- Pruebas de integración en pipelines de datos: al ser un modelo pequeño, sirve para generar audio sintético de entrenamiento o para validar pipelines de TTS antes de escalar a modelos mayores.
- Aplicaciones de traducción con salida de voz: combinado con un traductor texto-texto, puede leer en guyaratí contenido traducido desde otros idiomas, aunque la calidad fuera del dominio de entrenamiento no está garantizada.

## Benchmarks y rendimiento

Resultados de la model card en tasa de error de caracteres (CER, menor es mejor) sobre 100 frases de noticias de FLORES-200:

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **2,03** | — |
| AI4Bharat/Indic-TTS (gu.zip) | 65,6 M | 1,66 | mejor el suyo |
| ai4bharat/IndicF5 | 350,6 M | 1,73 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,50 | mejor el nuestro |
| Arjun4707/piper-gujarati-male | 15,9 M | 2,92 | mejor el nuestro |
| SYSPIN/vits_Gujarati_Female + Male | 29,1 M | 3,14 | mejor el nuestro |
| facebook/mms-tts-guj | 29,1 M | 4,03 | mejor el nuestro |
| multilingual-tts/VITS-OpenBible-Gujarati | 29,1 M | 6,32 | mejor el nuestro |

Resultados sobre 300 frases de test reservadas (Rasa):

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| **Este modelo** | 22,5 M | **3,39** | — |
| AI4Bharat/Indic-TTS (gu.zip) | 65,6 M | 4,86 | mejor el nuestro |
| facebook/mms-tts-guj | 29,1 M | 7,38 | mejor el nuestro |
| SYSPIN/vits_Gujarati_Female + Male | 29,1 M | 7,73 | mejor el nuestro |
| multilingual-tts/VITS-OpenBible-Gujarati | 29,1 M | 15,13 | mejor el nuestro |
| Arjun4707/piper-gujarati-male | 15,9 M | 4,61 | mejor el nuestro |

Comparación con modelos mayores en las mismas frases reservadas:

| Modelo | Tamaño | CER (%) | CER de este modelo (%) | Resultado |
|---|---:|---:|---:|---|
| ai4bharat/indic-parler-tts | 937,8 M | 3,15 | 2,65 | equivalente |
| ai4bharat/IndicF5 | 350,6 M | 3,23 | 2,65 | equivalente |

Velocidad declarada:

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria, dado su tamaño de 8,93 M de parámetros en safetensors (unos 36 MB en fp32).
- GPU recomendadas: NVIDIA T4 es suficiente (62× tiempo real); cualquier GPU moderna supera ese rendimiento. No se requiere GPU para uso básico.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y CPU de portátil.
- Opciones de despliegue: PyTorch y ONNX Runtime, según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: factor de tiempo real de 0,026 en un hilo de CPU M1, 0,136 en un hilo de CPU x86 y 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | CER FLORES-200 (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Indic Tiny TTS: Gujarati** | 22,5 M (declarados) | guyaratí | 2,03 | CC-BY-4.0 | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | multilingüe (incluye guyaratí) | 2,50 | no disponible en la información | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | multilingüe (incluye guyaratí) | 1,73 | no disponible en la información | Hugging Face |
| facebook/mms-tts-guj | 29,1 M | guyaratí | 4,03 | no disponible en la información | Hugging Face |

El modelo ofrece la mejor relación calidad/tamaño del grupo: iguala a IndicF5 y indic-parler-tts en CER con un tamaño entre 16 y 42 veces menor, y supera claramente a mms-tts-guj y a los modelos VITS y Piper comparados.

## Limitaciones y advertencias

- Solo soporta guyaratí; no es multilingüe y no se ha evaluado en otros idiomas.
- El CER de 3,39 % en frases reservadas indica que aún se producen errores de pronunciación o reconocimiento en dominios distintos al de entrenamiento.
- El entrenamiento se basa en las voces de AI4Bharat Rasa, por lo que la diversidad de hablantes, acentos y estilos es limitada (dos voces).
- No se documentan sesgos específicos, pero al derivar de un corpus concreto puede reflejar las características demográficas y de estilo de ese corpus.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del vocabulario, nombres propios o texto no guyaratí.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones de los datasets de origen (Rasa y los datasets derivados) antes de un despliegue en producción.
- No se especifican la arquitectura ni los detalles de entrenamiento, lo que dificulta evaluar su robustez y reproducibilidad.
- El campo `inference: false` en la model card indica que la inferencia no está habilitada en el Hub; es necesario descargar los pesos y ejecutarlos localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-gujarati
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingüe preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-guj: https://huggingface.co/facebook/mms-tts-guj
