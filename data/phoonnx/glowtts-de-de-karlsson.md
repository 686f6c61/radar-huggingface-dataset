# Phoonnx/glowtts-de-de-karlsson

## Resumen

Glow-TTS de-de-karlsson es un modelo de síntesis de voz (text-to-speech) para alemán estándar (de-DE) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado posteriormente por Phoonnx para su uso con la librería ONNX homónima. El modelo convierte fonemas IPA generados por el fonemizador gruut en espectrogramas mel, que después son transformados en audio por el vocoder HiFi-GAN multi-VCTK small. No es un modelo de lenguaje: es un componente acústico dentro de un pipeline TTS completo.

Su relevancia actual reside en que permite ejecutar síntesis de voz en local, sin dependencia de servicios en la nube, sobre CPU o GPU modestas, gracias a su formato ONNX y a un tamaño de repositorio de apenas 0,1 GB. Está pensado para integrarse en asistentes de voz open source como OVOS (Open Voice OS), del que Phoonnx forma parte del ecosistema, y para aplicaciones que requieran privacidad o funcionamiento offline en alemán.

La ficha se basa exclusivamente en la model card pública y en los metadatos de Hugging Face; no se dispone de información sobre el número exacto de parámetros, el dataset de entrenamiento ni métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente FP32/FP16) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (Phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia monotónica entre fonemas y frames de espectrograma mel mediante alineamiento dinámico, sin necesidad de atención autorregresiva. Esto permite una síntesis rápida y paralela, adecuada para inferencia en tiempo real. El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, pero la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino; estos datos no están disponibles.

La innovación práctica de este empaquetado es la conversión a ONNX y la integración con la librería phoonnx, que gestiona la descarga del vocoder y la normalización del texto mediante scriptconv. El front-end usa el fonemizador gruut para transformar el texto alemán en fonemas IPA, que son la entrada real del modelo acústico. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, ya que no aplican a esta familia de modelos.

## Capacidades

- Síntesis de voz en alemán estándar (de-DE) a partir de texto plano.
- Generación de espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN.
- Fonemización automática mediante gruut (normalización de texto y conversión a IPA).
- Ejecución local en CPU o GPU gracias al formato ONNX.
- Integración con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No dispone de modo thinking, visión ni audio de entrada.
- Multilingüismo limitado a un único idioma (alemán).

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` y proporciona respuestas habladas en alemán sin enviar datos a la nube, lo que es adecuado para dispositivos domésticos con requisitos de privacidad.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ONNX de 0,1 GB, puede desplegarse en Raspberry Pi o dispositivos similares para leer mensajes cortos en alemán.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de escritorio que necesiten convertir texto a voz en alemán con latencia baja.
- Generación de audiolibros o contenido narrado por lotes: el pipeline phoonnx permite sintetizar frases de forma secuencial y guardar los WAV resultantes, útil para producir material educativo o informativo.
- Pruebas de integración continua de pipelines TTS: al ser un modelo pequeño y determinista, sirve como referencia para validar el correcto funcionamiento de scriptconv y del vocoder en entornos de CI.
- Prototipado de interfaces conversacionales en alemán: desarrolladores que necesiten un TTS funcional y gratuito para validar un producto antes de invertir en voces comerciales.
- Sistemas de megafonía o anuncios automatizados en entornos controlados (aeropuertos, estaciones) donde se requiera síntesis en alemán sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, inferior a 1 GB en FP32.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100) puede ejecutar el modelo, aunque probablemente no sea necesario.
- Cabe en GPU de consumo: sí, con gran margen; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime a través de la librería phoonnx; integración con OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-de-de-karlsson (este) | Glow-TTS + HiFi-GAN | de-DE | ONNX | other (sin registrar) | 0,1 GB | Hugging Face (Phoonnx) |
| Piper (voces alemanas) | VITS | de-DE | ONNX | MIT (mayoría de voces) | ~20-60 MB por voz | GitHub, Hugging Face |
| Larynx voces originales | Glow-TTS / VITS | varios | TFLite / ONNX | MIT / otras | variable | GitHub Rhasspy |
| Coqui TTS (modelos alemanes) | Tacotron2 / VITS | de-DE | PyTorch | MPL 2.0 / otras | variable | GitHub Coqui |

La comparación se basa en conocimiento general del ecosistema TTS open source; no se dispone de métricas objetivas (MOS, RTF) para este modelo concreto, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica explícitamente que no hay licencia registrada; es imprescindible consultar la release upstream de Rhasspy antes de cualquier uso comercial.
- El modelo solo soporta alemán (de-DE); no es multilingüe.
- Al ser un modelo acústico, la calidad depende del fonemizador gruut y del vocoder; errores en la normalización del texto afectan directamente a la pronunciación.
- No se dispone de información sobre sesgos de voz (género, acento, edad) ni sobre la diversidad del dataset de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí puede producir pronunciaciones incorrectas o artefactos acústicos en palabras fuera del vocabulario o en nombres propios.
- No hay datos publicados de MOS ni de robustez ante ruido o texto complejo.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere adaptar el pipeline ONNX y el vocoder manualmente.
- La fecha de creación indicada en los metadatos (2026) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos de Hugging Face; conviene verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-karlsson
- Repositorio original (Rhasspy Larynx): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_karlsson-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
