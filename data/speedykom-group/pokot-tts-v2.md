# speedykom-group/pokot-tts-v2

## Resumen

Pokot tts v2 es un modelo de sintesis de voz (text-to-speech) para el idioma pokot (tambien conocido como kupsapiiny, codigo ISO 639-3 `kpz`), hablado en Kenia y Uganda. Lo desarrolla Speedykom GmbH en el contexto de la plataforma Husika Early Warning Platform, dedicada a la emision de alertas meteorologicas y de emergencia. El modelo es un fine-tuning de `speedykom-group/mms-tts-pko-west`, que a su vez deriva de `facebook/mms-tts-kpz` de Meta.

Tecnicamente se trata de una arquitectura VITS (Variational Inference with adversarial learning for end-to-end TTS), con 36.282.288 parametros totales (aproximadamente 36,3 millones), almacenados en formato safetensors y con un tamano de repositorio de 1,5 GB. El fine-tuning se realizo sobre 592 grabaciones de campo recogidas con KoboToolbox, con el vocoder HiFi-GAN congelado y solo el text encoder entrenable.

Su relevancia es doble: por un lado, aborda un idioma de bajos recursos con muy poca cobertura en TTS comercial; por otro, lo hace en un caso de uso humanitario concreto (alertas tempranas). No obstante, el propio autor lo califica como experimental y no listo para produccion. La licencia CC-BY-NC-4.0 impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end TTS) |
| Parametros totales | 36.282.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Pokot / kupsapiiny (ISO 639-3: kpz) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un predictor de duracion, un flujo normalizador y un decoder generativo basado en HiFi-GAN, entrenados con aprendizaje adversarial y estimacion variacional. En este fine-tuning concreto, solo se entreno la capa `text_encoder`, manteniendo el vocoder HiFi-GAN congelado, lo que reduce coste computacional y riesgo de sobreajuste sobre un corpus pequeno.

El entrenamiento se realizo sobre el dataset `speedykom-group/pokot-speech-dataset-20261103`, compuesto por 592 clips de grabaciones de campo con particion 80/10/10 (train/val/test). Se aplicaron filtros de calidad: exclusion de clips fuera del rango 2-15 segundos, exclusion de la frase 603, exclusion de las frases 1301-1400 por cortes de microfono confirmados y normalizacion de barras en las transcripciones. Se uso el optimizador AdamW con learning rate 5e-06, betas (0.8, 0.99) y weight decay 0.01, junto con un scheduler CosineAnnealingLR. El tamano de batch efectivo fue de 16 (2 muestras x 8 pasos de acumulacion), con un maximo de 50 epocas y early stopping con paciencia 5 sobre la perdida mel de validacion. La mejor epoca fue la 10. Se descartaron 44 batches con perdida inf/nan. El entrenamiento se ejecuto en una GPU Kaggle T4.

## Capacidades

- Sintesis de voz a partir de texto en pokot (kupsapiiny), orientada a mensajes meteorologicos y de emergencia.
- Generacion de audio end-to-end con waveform directamente descargable y guardable en WAV mediante la API de transformers (`VitsModel` + `AutoTokenizer`).
- Inferencia ligera: con 36,3 millones de parametros, el modelo cabe holgadamente en GPU de consumo e incluso en CPU para lotes pequenos.
- Integracion con el ecosistema transformers, lo que facilita su uso en pipelines Python existentes.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; solo se documenta el pokot.

## Casos de uso

- Alertas meteorologicas en pokot: el modelo se diseno especificamente para generar mensajes de voz de avisos meteorologicos en la plataforma Husika, de modo que comunidades hablantes de pokot reciban informacion en su lengua.
- Avisos de emergencia y evacuacion: sintesis de mensajes cortos y repetibles para difusion por radio comunitaria o altavoces, donde el texto cambia poco y el coste de un error es contenido.
- Accesibilidad para poblaciones con baja alfabetizacion: conversion de comunicados escritos en pokot a audio comprensible, reduciendo la dependencia de lectura.
- Prototipado de interfaces de voz en lenguas de bajos recursos: util para investigadores que quieran evaluar VITS en un idioma africano con datos limitados.
- Investigacion en TTS de bajos recursos: el modelo sirve como punto de partida y referencia para fine-tunings sobre corpus pequenos (592 clips), con una receta de entrenamiento documentada.
- Generacion de material educativo o divulgativo en pokot: narracion de contenidos breves, siempre con revision por hablantes nativos dada la calidad experimental.

## Benchmarks y rendimiento

Resultados de evaluacion sobre el conjunto de test reservado, segun la model card:

| Metrica | Pokoot West (punto de partida) | v2 (este modelo) | Delta |
|---|---|---|---|
| Perdida de mel-espectrograma (L1) | 4,6233 | 3,7807 | -0,8426 |
| MCD (dB, menor es mejor) | 20,11 | 18,03 | -2,08 |

No se han publicado resultados de benchmarks estandar (MOS, WER, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 36,3 millones de parametros, el modelo en fp32 ocupa del orden de 150 MB de pesos, por lo que cabe en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una T4, RTX 3060 o superior es mas que suficiente. El propio autor entreno en una Kaggle T4.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales (GTX 1650 en adelante) y en CPU para inferencia puntual.
- Opciones de despliegue: transformers (VitsModel + AutoTokenizer) es la via documentada; el formato safetensors permite su carga directa. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speedykom-group/pokot-tts-v2 | 36,3 M | no aplica | pokot (kpz) | CC-BY-NC-4.0 | Hugging Face |
| facebook/mms-tts-kpz | no disponible | no aplica | pokot (kpz) | CC-BY-NC-4.0 (heredada) | Hugging Face |
| speedykom-group/mms-tts-pko-west | no disponible | no aplica | pokot (kpz) | no disponible | Hugging Face |

La comparativa se limita a la propia linea de descendencia del modelo, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. Frente a `mms-tts-pko-west`, este v2 mejora MCD de 20,11 a 18,03 dB y reduce la perdida mel de 4,6233 a 3,7807.

## Limitaciones y advertencias

- Calidad experimental: fine-tuned sobre solo 592 grabaciones de campo; el autor lo declara no listo para produccion.
- Sesgo de voz: al partir de un modelo entrenado con grabaciones de la Biblia, las caracteristicas de voz reflejan a ese hablante y no a los hablantes de KoboToolbox.
- Texto fuera de vocabulario o con cambio de codigo (code-switching) puede producir audio degradado.
- Requiere evaluacion por hablantes nativos para una valoracion final de calidad.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial. Cualquier despliegue en producto o servicio de pago queda fuera de los terminos.
- Uso previsto restringido a sintesis de voz para alertas; no debe emplearse para identificacion de hablantes ni para procesar datos personales.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o inteligible de palabras no vistas; no aplica el concepto de alucinacion textual de los LLM.
- Cobertura limitada a un unico idioma; no hay soporte multilingue documentado.
- No se documentan cuantizaciones ni formatos alternativos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speedykom-group/pokot-tts-v2
- Modelo base: https://huggingface.co/speedykom-group/mms-tts-pko-west
- Modelo original de Meta: https://huggingface.co/facebook/mms-tts-kpz
- Dataset de entrenamiento: https://huggingface.co/datasets/speedykom-group/pokot-speech-dataset-20261103
- Web de Speedykom GmbH: https://speedykom.de
