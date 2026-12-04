# sulabhkatiyar/indic-tiny-tts-gujarati

## Resumen

Indic Tiny TTS: Gujarati es un modelo de sintesis de voz (text-to-speech) para guyaratí desarrollado por sulabhkatiyar dentro de la coleccion Indic Tiny TTS Models, que agrupa doce modelos ligeros para once lenguas de la India y el ingles indio. El modelo convierte texto en escritura guyaratí en audio de 24 kHz con dos voces disponibles, femenina y masculina, y esta disenado para ejecutarse en CPU sin necesidad de GPU.

La propuesta central es la eficiencia: con unos 8,9 millones de parametros en los pesos safetensors (la model card cita 22,5 millones como cifra nominal de diseno), alcanza una tasa de error de caracteres (CER) de 2,03 % en frases de noticias de FLORES-200 y de 3,39 % en un conjunto de prueba reservado de 300 frases. Segun el autor, supera a cinco modelos abiertos de guyaratí de mayor tamano en errores de reconocimiento y empata con modelos mucho mas grandes como IndicF5 o indic-parler-tts.

El interes practico esta en su velocidad y huella: factor de tiempo real de 0,026 en un solo hilo de CPU Apple M1 (38 veces mas rapido que tiempo real), 0,136 en un hilo x86 (7 veces mas rapido) y 0,016 en una T4 (62 veces mas rapido). Esto lo hace apto para sintesis en dispositivos, aplicaciones offline y servicios de bajo coste donde un modelo de cientos de millones de parametros seria inviable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS ligero; no se detalla en la informacion) |
| Parametros totales | 8.933.385 (pesos safetensors); 22,5 M citados en la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | guyaratí (gu) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de decoder, vocoder o esquema de atencion). Se trata de un modelo TTS de muy baja parametrizacion orientado a inferencia en CPU, exportable a ONNX Runtime, con soporte de dos voces (femenina y masculina) y salida a 24 kHz. La model card lo describe como un modelo "tiny" de 22,5 millones de parametros, aunque los pesos safetensors reales suman 8.933.385 parametros.

El entrenamiento se realizo sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de guyaratí de AI4Bharat Rasa a 24 kHz, derivadas del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared. Tambien se referencia el dataset ai4bharat/Rasa. No se especifican en la informacion el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; para un modelo TTS estos terminos no aplican del mismo modo que en LLM.

## Capacidades

- Sintesis de voz a partir de texto en escritura guyaratí, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con soporte de PyTorch y ONNX Runtime.
- Ejecucion en dispositivos (on-device) gracias a su tamano reducido (repo de 0,2 GB).
- Rendimiento en tiempo real muy por encima de 1x en hardware de consumo (hasta 38x en un hilo M1).
- No se documentan capacidades de clonacion de voz, control de emocion, multilingueismo ni tool calling.

## Casos de uso

- Lectura de noticias y articulos en guyaratí: el modelo esta evaluado sobre frases de noticias de FLORES-200 con CER de 2,03 %, por lo que es adecuado para convertir contenido periodistico en audio con calidad inteligible.
- Accesibilidad para personas con discapacidad visual: sintesis en dispositivo de textos largos en guyaratí sin depender de la nube, con latencia baja en CPU.
- Asistentes de voz offline: integracion en aplicaciones moviles o de escritorio que necesiten pronunciar respuestas en guyaratí sin conexion, gracias al formato ONNX y a la huella de 0,2 GB.
- Audiolibros y contenido educativo: generacion por lotes de narraciones con dos voces para alternar narrador masculino y femenino, con throughput alto en T4 (62x tiempo real).
- Sistemas de anuncios y senalizacion: sintesis de avisos en transporte publico o comercios donde se requiere un modelo pequeno que quepa en hardware embebido.
- Prototipado de interfaces conversacionales en guyaratí: uso como capa TTS en pipelines de voz (ASR + LLM + TTS) donde el coste por inferencia debe ser minimo.
- Investigacion en TTS de bajos recursos: linea base reproducible para lenguas indias con licencia CC BY 4.0 y datasets publicos asociados.

## Benchmarks y rendimiento

CER en frases de noticias FLORES-200 (100 frases), menor es mejor:

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 2,03 | - |
| AI4Bharat/Indic-TTS (gu.zip) | 65,6 M | 1,66 | mejor el suyo |
| ai4bharat/IndicF5 | 350,6 M | 1,73 | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,50 | mejor el nuestro |
| Arjun4707/piper-gujarati-male | 15,9 M | 2,92 | mejor el nuestro |
| SYSPIN/vits_Gujarati | 29,1 M | 3,14 | mejor el nuestro |
| facebook/mms-tts-guj | 29,1 M | 4,03 | mejor el nuestro |
| multilingual-tts/VITS-OpenBible-Gujarati | 29,1 M | 6,32 | mejor el nuestro |

CER en conjunto de prueba reservado (300 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,39 | - |
| AI4Bharat/Indic-TTS (gu.zip) | 65,6 M | 4,86 | mejor el nuestro |
| facebook/mms-tts-guj | 29,1 M | 7,38 | mejor el nuestro |
| SYSPIN/vits_Gujarati | 29,1 M | 7,73 | mejor el nuestro |
| multilingual-tts/VITS-OpenBible-Gujarati | 29,1 M | 15,13 | mejor el nuestro |
| Arjun4707/piper-gujarati-male | 15,9 M | 4,61 | mejor el nuestro |

Comparacion con modelos grandes en las mismas frases reservadas:

| Modelo | Tamano | Frases | CER, % | Este modelo, % | Resultado |
|---|---:|---:|---:|---:|---|
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 3,15 | 2,65 | equivalente |
| ai4bharat/IndicF5 | 350,6 M | 40 | 3,23 | 2,65 | equivalente |

Velocidad (factor de tiempo real, menor es mas rapido):

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo cabe holgadamente en cualquier tarjeta moderna dado su tamano (menos de 0,2 GB de repo).
- GPU recomendadas: NVIDIA T4 (62x tiempo real), y por extension cualquier GPU con suficiente memoria para cargar el modelo en PyTorch u ONNX Runtime.
- CPU: funciona en un solo hilo tanto en x86 (7x tiempo real) como en Apple M1 (38x tiempo real); no requiere GPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos por su tamano.
- Opciones de despliegue: PyTorch y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput: factor de tiempo real de 0,016 en T4, 0,026 en M1 y 0,136 en Xeon de 4 vCPU, medido sobre 30 frases reservadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M | guyaratí | 2,03 | CC BY 4.0 | Hugging Face |
| AI4Bharat/Indic-TTS | 65,6 M | guyaratí | 1,66 | no disponible | GitHub (gu.zip) |
| ai4bharat/IndicF5 | 350,6 M | multilingue indio | 1,73 | no disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | multilingue indio | 2,50 | no disponible | Hugging Face |
| facebook/mms-tts-guj | 29,1 M | guyaratí | 4,03 | no disponible | Hugging Face |

El modelo destaca por su relacion tamano/calidad: empata con IndicF5 e indic-parler-tts en CER con una fraccion de sus parametros y es entre 112 y 142 veces mas rapido que estos en T4, segun el autor. Frente a AI4Bharat/Indic-TTS, este ultimo obtiene mejor CER en FLORES-200 (1,66 frente a 2,03) pero con casi el triple de parametros.

## Limitaciones y advertencias

- Solo soporta guyaratí; no es multilingue.
- La model card no detalla sesgos de voz, prosodia ni cobertura de dominio; la evaluacion se limita a frases de noticias y a un conjunto reservado de 300 frases.
- Riesgo de errores de pronunciacion en palabras fuera del dominio de entrenamiento (nombres propios, terminos tecnicos, siglas), reflejado en el CER de 2,03-3,39 %.
- No se documentan mecanismos de control de emocion, velocidad ni estilo; solo hay dos voces fijas.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones de los datasets de origen (AI4Bharat Rasa) antes de desplegar en produccion.
- Las cifras de parametros difieren entre la model card (22,5 M) y los pesos safetensors (8,9 M); conviene validar el conteo real antes de planificar recursos.
- No se especifican limitaciones de longitud de texto de entrada ni de contexto.
- El modelo esta marcado con `inference: false` en la model card, lo que puede afectar a la disponibilidad del endpoint de inferencia de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-gujarati
- Coleccion Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingue preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo facebook/mms-tts-guj: https://huggingface.co/facebook/mms-tts-guj
