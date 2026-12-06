# Phoonnx/glowtts-it-it-lisa

## Resumen

GlowTTS-it-IT-Lisa es un modelo de sintesis de voz (text-to-speech) en italiano empaquetado en formato ONNX por Phoonnx a partir del modelo original de Rhasspy, publicado dentro del proyecto Larynx. No se trata de un modelo de lenguaje generativo, sino de un sistema acustico Glow-TTS que convierte fonemas IPA en espectrogramas, que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small. El paquete esta pensado para su uso con la libreria phoonnx, que gestiona la descarga del modelo y del vocoder de forma conjunta.

El modelo esta orientado a la sintesis de voz en italiano (it-IT) con una unica voz identificada como "lisa". Su relevancia practica reside en que permite integrar TTS local en asistentes de voz y sistemas de domotica basados en OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx, sin dependencia de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero para despliegue en dispositivos de recursos limitados.

La informacion disponible es escasa: no se publican parametros, contexto (no aplica en TTS), resultados de benchmarks ni detalles del dataset de entrenamiento mas alla de la procedencia upstream. La licencia figura como "other" sin texto asociado, por lo que la reutilizacion comercial requiere verificar la licencia del release original de Larynx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | other (sin texto de licencia registrado; verificar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que aprende una correspondencia monotona entre fonemas y frames de espectrograma mediante alineamiento dinamico, sin necesidad de un alineador externo ni de atencion autoregresiva. La entrada son fonemas en alfabeto IPA generados por el fonemizador gruut a traves de la libreria scriptconv; la salida es un espectrograma mel que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda.

El modelo procede del release v1.0 de Larynx de Rhasspy (it-it_lisa-glow_tts.tar.gz) y Phoonnx lo ha reempaquetado en ONNX para su consumo con phoonnx. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si hubo ajuste fino con RLHF/DPO (no aplicable en este tipo de modelo). Tampoco se documentan innovaciones tecnicas adicionales en la model card.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto plano.
- Conversion texto a fonemas IPA mediante el fonemizador gruut de scriptconv.
- Generacion de espectrogramas mel con Glow-TTS y sintesis de audio con HiFi-GAN.
- Integracion como plugin TTS en OVOS/Mycroft (ovos-tts-plugin-phoonnx).
- Ejecucion local en formato ONNX, sin llamadas a servicios externos.
- Uso programatico desde Python mediante TTSModelManager y synthesize_wav.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- Una unica voz ("lisa"); no se documentan capacidades de clonacion ni control de estilo.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y sintetiza las respuestas del asistente en italiano sin conexion a internet.
- Lectura de notificaciones y alertas en domotica: integrado en un sistema de hogar conectado, convierte mensajes textuales en audio para anuncios por altavoz en italiano.
- Accesibilidad para personas con discapacidad visual: sintesis de documentos y contenido web en italiano en aplicaciones de escritorio o moviles que ejecuten phoonnx localmente.
- Sistemas de informacion publica en kioscos o terminales: generacion de avisos hablados en italiano en entornos con recursos limitados gracias al tamano reducido del paquete (0,1 GB).
- Prototipado de interfaces conversacionales en italiano: permite validar flujos de voz en fases tempranas de desarrollo sin coste de API, usando el pipeline de Python de phoonnx.
- Generacion de audio para pruebas automatizadas de sistemas de reconocimiento de voz: produce muestras controladas en italiano para evaluar pipelines ASR.
- Educacion y aprendizaje de idiomas: reproduccion de frases en italiano con una voz consistente para ejercicios de pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) el modelo y el vocoder caben holgadamente en GPUs de gama baja e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en muchos dispositivos embebidos.
- Opciones de despliegue: phoonnx (Python y plugin OVOS), runtime ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS-it-IT-Lisa (este) | Glow-TTS + HiFi-GAN | it-IT | ONNX | other | Hugging Face / phoonnx |
| Piper (Rhasspy) | VITS | Multiples | ONNX | MIT (segun proyecto) | GitHub / Hugging Face |
| Coqui TTS (XTTS) | Transformer + VAE | Multiples | PyTorch | MPL 2.0 / Coqui | GitHub |
| Larynx (upstream) | Glow-TTS / VITS | Multiples | TensorFlow / tflite | Ver repositorio | GitHub releases |

Nota: los datos de los modelos comparables se indican de forma general; no se dispone de comparaciones de rendimiento medidas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin texto registrado: es imprescindible verificar la licencia del release original de Larynx antes de cualquier uso comercial.
- Unica voz y unico idioma (italiano it-IT); no soporta otros idiomas ni cambio de hablante.
- Dependencia del fonemizador gruut: textos con numeros, siglas o simbolos requieren la normalizacion previa de scriptconv, y una normalizacion deficiente degrada la pronunciacion.
- Calidad de sintesis no documentada mediante benchmarks; no hay metricas MOS ni comparativas objetivas publicadas.
- Posibles artefactos en frases largas o con puntuacion atipica, habituales en modelos Glow-TTS entrenados con datasets limitados.
- Riesgo de pronunciacion incorrecta en palabras extranjeras o neologismos no cubiertos por el lexico de gruut.
- Modelo de 2021 (release v1.0 de Larynx) reempaquetado en 2026; puede estar por detras de sistemas TTS neuronales mas recientes en naturalidad.
- No apto para tareas de generacion de texto, razonamiento ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-it-it-lisa
- Repositorio upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/it-it_lisa-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
