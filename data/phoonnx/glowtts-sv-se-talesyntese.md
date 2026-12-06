# Phoonnx/glowtts-sv-se-talesyntese

## Resumen

GlowTTS-sv-se-talesyntese es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con su librería de inferencia TTS homónima. El modelo convierte texto en sueco de Suecia (`sv-SE`) en un espectrograma acústico que posteriormente es transformado en audio por el vocoder HiFi-GAN multi-VCTK small, también distribuido por Phoonnx.

El modelo resuelve el problema de la síntesis de voz neuronal en sueco dentro del ecosistema de asistentes de voz open source, especialmente OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Su empaquetado en ONNX permite inferencia sin dependencias de frameworks de deep learning pesados como PyTorch, lo que facilita su despliegue en entornos con recursos limitados, incluidos dispositivos de borde.

Se trata de un modelo compacto (repositorio de 0,1 GB) orientado a la síntesis de voz de un único idioma y una única voz. No dispone de información publicada sobre número de parámetros, longitud de contexto ni composición del dataset de entrenamiento. Su relevancia radica en ser una pieza reutilizable y ligera dentro del ecosistema de TTS open source para sueco, con integración directa en asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | sueco de Suecia (`sv-SE`) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy/Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz de tipo normalizing flow que modela directamente la distribución del espectrograma mel condicionada al texto, sin necesidad de un aligner externo ni de atención autorregresiva. Utiliza un mecanismo de alineamiento monotónico (MAS, Monotonic Alignment Search) durante el entrenamiento para descubrir la correspondencia entre fonemas y frames acústicos. La generación es paralela, lo que permite una síntesis más rápida que los modelos autorregresivos tipo Tacotron.

El modelo fue entrenado originalmente por Rhasspy como parte del proyecto Larynx, sobre el dataset Talesyntese para sueco. No se dispone de información detallada sobre el número de tokens, horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada de texto se procesa mediante el fonemizador gruut de scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de alimentar el modelo. El vocoder HiFi-GAN multi-VCTK small transforma el espectrograma generado en forma de onda de audio.

## Capacidades

- Síntesis de voz a partir de texto en sueco de Suecia (`sv-SE`).
- Generación de espectrogramas mel mediante el modelo acústico Glow-TTS.
- Conversión de espectrograma a audio mediante el vocoder HiFi-GAN integrado.
- Fonemización automática de texto mediante gruut (alfabeto IPA).
- Integración con asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en formato ONNX sin dependencia de PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz para el hogar en OVOS: el modelo se selecciona como motor TTS en `mycroft.conf` y sintetiza las respuestas del asistente en sueco con latencia baja gracias a la generación paralela de Glow-TTS.
- Síntesis de voz en dispositivos de borde: al distribuirse en ONNX y ocupar 0,1 GB, puede ejecutarse en Raspberry Pi u otros dispositivos con recursos limitados sin GPU dedicada.
- Lectura de notificaciones y alertas en sueco: integración en sistemas domóticos que necesiten anunciar eventos en voz alta en sueco de Suecia.
- Generación de audiolibros o contenido hablado en sueco: síntesis por lotes de textos largos divididos en frases, usando la fonemización gruut para una pronunciación consistente.
- Pruebas de accesibilidad: conversión de texto a voz para aplicaciones dirigidas a usuarios con discapacidad visual en el mercado sueco.
- Prototipado de interfaces conversacionales: uso del modelo como motor TTS de referencia en el desarrollo de skills para OVOS antes de invertir en voces comerciales.
- Investigación en TTS: comparación de la calidad de Glow-TTS frente a modelos más recientes en sueco, usando el pipeline phoonnx como base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima un consumo muy bajo, inferior a 1 GB, aunque no se documenta oficialmente.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en iGPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles; Glow-TTS genera de forma paralela, lo que suele producir latencias bajas, pero no hay cifras publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Vocoder | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-sv-se-talesyntese (este) | Glow-TTS | sv-SE | HiFi-GAN multi-VCTK small | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Larynx para sueco | Glow-TTS | sv-SE | HiFi-GAN | ONNX / tarball | según release upstream | Rhasspy/Larynx |
| Modelos TTS multilingües open source (p. ej. Piper) | VITS | varios | integrado | ONNX | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de un solo idioma (`sv-SE`) y una sola voz; no admite cambio de hablante ni otros idiomas.
- No se documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de pronunciación o prosodia.
- Riesgo de pronunciación incorrecta en palabras extranjeras, siglas o nombres propios no cubiertos por el fonemizador gruut.
- La licencia figura como "other" sin registrarse; es imprescindible consultar el release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- La calidad de la síntesis depende del vocoder HiFi-GAN multi-VCTK small, que es una variante compacta y puede ofrecer menor fidelidad que vocoders de mayor tamaño.
- No hay información publicada sobre latencia, throughput ni métricas de calidad (MOS) para este empaquetado concreto.
- El modelo fue creado y actualizado en fechas futuras según los metadatos del repositorio; verificar la vigencia de los enlaces antes de usarlo en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/glowtts-sv-se-talesyntese)
- [Release upstream de Rhasspy/Larynx](https://github.com/rhasspy/larynx/releases/download/v1.0/sv-se_talesyntese-glow_tts.tar.gz)
- [Vocoder HiFi-GAN multi-VCTK small](https://huggingface.co/Phoonnx/hifigan-multi-vctk-small)
- [Colección Glow-TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
