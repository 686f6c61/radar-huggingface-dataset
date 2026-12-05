# sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-raw

## Resumen

mlv-mntnt-audio-aligned-speecht5-ms70-raw es un modelo de sintesis de voz (text-to-speech) obtenido mediante fine-tuning de microsoft/speecht5_tts, desarrollado por el grupo sil-ai. El modelo parte de la arquitectura SpeechT5, un transformer encoder-decoder que combina un encoder de texto con un decoder autoregresivo de espectrogramas y un vocoder HiFi-GAN integrado para generar la forma de onda final. Cuenta con 144.444.642 parametros y se distribuye en formato safetensors con licencia MIT.

El modelo se ha entrenado sobre un corpus no identificado en la model card (el autor indica "None dataset") durante 20.000 pasos con un batch total de 32 y una tasa de aprendizaje de 1e-4 con scheduler coseno. La perdida de validacion final se situa en 0,0686, con un minimo de 0,0579 en el paso 1.000, lo que sugiere un cierto sobreajuste a partir de ese punto. El identificador "mlv-mntnt" y el sufijo "ms70-raw" apuntan a un hablante o conjunto de datos concreto (probablemente una variedad linguistica especifica), aunque la model card no lo documenta.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de TTS afinado para una voz o dominio particular, util para quien necesite generar audio con una identidad vocal especifica sin partir de cero. No obstante, la ausencia de documentacion sobre el dataset, los idiomas y las condiciones de evaluacion limita seriamente su uso en produccion sin una validacion adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer encoder-decoder con vocoder HiFi-GAN) |
| Parametros totales | 144.444.642 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto SpeechT5 trabaja a nivel de caracteres; la longitud practica depende del texto de entrada) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32; no se publican versiones GGUF ni ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Tamano del repo | 2,3 GB |
| Framework | transformers 4.57.1, PyTorch 2.8.0 |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura unificada de encoder-decoder para tareas de habla y texto. En la variante TTS, el encoder procesa la secuencia de caracteres de entrada y el decoder autoregresivo genera un espectrograma mel, que posteriormente se convierte en forma de onda mediante el vocoder HiFi-GAN incluido en el checkpoint. El modelo base microsoft/speecht5_tts fue preentrenado de forma multimodal (texto y habla) y este checkpoint lo afina especificamente para sintesis de voz.

El fine-tuning se realizo con AdamW fused (betas 0,9/0,999, epsilon 1e-8), learning rate 1e-4, scheduler coseno con 2.000 pasos de warmup, batch efectivo de 32 (batch 8 con acumulacion de 4) y precision mixta AMP nativa, durante 20.000 pasos. La evolucion de la perdida muestra un minimo de validacion de 0,0579 en el paso 1.000 y un estancamiento posterior en torno a 0,068, con la perdida de entrenamiento descendiendo hasta 0,0273. No se documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). Tampoco se especifica si se congelaron capas del encoder o del vocoder durante el ajuste.

## Capacidades

- Sintesis de voz a partir de texto (text-to-audio) mediante el pipeline de transformers.
- Generacion de espectrogramas mel y forma de onda en una sola pasada con el vocoder integrado.
- Condicionamiento por speaker embeddings (x-vector), lo que permite, en principio, controlar la identidad vocal si se dispone del embedding adecuado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking ni capacidades de vision o audio de entrada.
- Capacidades multilingues: no documentadas; el modelo base SpeechT5 se entreno principalmente en ingles, pero el autor no confirma el idioma de este checkpoint.

## Casos de uso

- Generacion de audiolibros o narraciones con una voz concreta: el checkpoint permite sintetizar texto largo fragmento a fragmento, manteniendo una identidad vocal consistente si se fija el speaker embedding. Adecuado cuando se necesita una voz propia y no se quiere depender de servicios cloud.
- Prototipado de asistentes de voz en local: al ocupar 2,3 GB en fp32, se puede ejecutar en una GPU de consumo para iterar rapidamente en el diseno de la interaccion voz-texto sin coste por peticion.
- Doblaje o locucion de contenido interno: para videos corporativos, tutoriales o material formativo donde la voz objetivo sea la del checkpoint afinado.
- Accesibilidad: conversion de articulos o documentacion a audio para personas con discapacidad visual, ejecutandose en infraestructura propia.
- Generacion de datasets sinteticos de audio: producir muestras de voz para aumentar corpus de entrenamiento de modelos ASR o de diarizacion, siempre que la licencia MIT y las condiciones del dataset original lo permitan.
- Investigacion en TTS: servir como punto de partida para experimentos de fine-tuning adicional, comparacion de vocoders o evaluacion de metricas MOS en un dominio concreto.

## Benchmarks y rendimiento

El autor no declara resultados en el model-index (la lista de resultados esta vacia). El unico dato cuantitativo publicado es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss final (paso 20.000) | 0,0686 |
| Validation loss minima (paso 1.000) | 0,0579 |
| Training loss final | 0,0273 |

No se han publicado resultados de benchmarks (MOS, WER, MCD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2-3 GB, incluyendo pesos y buffers intermedios del vocoder y del decoder autoregresivo.
- VRAM estimada en fp16: aproximadamente 1,5-2 GB, aunque el checkpoint se distribuye en fp32 y habria que convertirlo manualmente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente; tambien funciona en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas. Tambien es viable en CPU, aunque con latencia mucho mayor.
- Opciones de despliegue: transformers (pipeline text-to-audio), TGI no soporta SpeechT5 de forma nativa; llama.cpp y Ollama no aplican (no es un LLM). Para produccion se recomienda un servicio propio con transformers y batching.
- Latencia y throughput: no disponibles. La generacion es autoregresiva a nivel de frame de espectrograma, por lo que la latencia crece linealmente con la duracion del audio solicitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-raw | 144,4 M | no disponible | MIT | Hugging Face | Fine-tuning de SpeechT5, sin benchmarks publicados |
| microsoft/speecht5_tts | ~144 M | nivel de caracteres | MIT | Hugging Face | Modelo base, ampliamente usado, con demos y documentacion |
| Coqui TTS (XTTS v2) | no disponible | multilingue, clonacion de voz | CPML (no comercial en algunas variantes) | GitHub / Hugging Face | Alternativa popular para clonacion zero-shot |
| VITS / Piper | variable (5-60 M) | por frase | MIT / GPL segun variante | GitHub | Enfoque ligero para TTS en CPU y edge |

La comparacion directa con el modelo base es la mas relevante: este checkpoint solo se justifica si la voz o el dominio del fine-tuning encajan con la necesidad del proyecto. Frente a XTTS v2, carece de clonacion zero-shot documentada y de soporte multilingue confirmado, pero su licencia MIT es mas permisiva para uso comercial.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset de entrenamiento, los idiomas ni el hablante objetivo: no se puede verificar que la voz generada sea la esperada sin probarla.
- El identificador del modelo sugiere un hablante o corpus concreto ("mntnt", "ms70") que no se describe; el uso fuera de ese dominio puede degradar la calidad.
- La perdida de validacion empeora a partir del paso 1.000 (0,0579) y se estabiliza en 0,068, lo que indica posible sobreajuste; el checkpoint final no es necesariamente el mejor.
- Riesgo de alucinacion acustica: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras fuera del vocabulario de entrenamiento.
- No hay evaluacion subjetiva (MOS) ni objetiva (WER, MCD) publicada, por lo que la calidad percibida es desconocida.
- Licencia MIT permite uso comercial, pero el integrador debe verificar que el dataset de fine-tuning no imponga restricciones adicionales (no documentadas).
- No se publican versiones cuantizadas ni ONNX; el despliegue en CPU o edge requiere conversion manual.
- El modelo base SpeechT5 se entreno principalmente en ingles; el soporte de castellano no esta confirmado y podria requerir un fine-tuning adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-raw
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
- Documentacion de SpeechT5 en transformers: https://huggingface.co/docs/transformers/model_doc/speecht5
- Repositorio de transformers: https://github.com/huggingface/transformers
