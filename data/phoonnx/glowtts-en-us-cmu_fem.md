# Phoonnx/glowtts-en-us-cmu_fem

## Resumen

GlowTTS-en-us-cmu_fem es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, empaquetado en formato ONNX por Phoonnx para su uso con la librería homónima. El modelo original procede del proyecto Larynx de Rhasspy, una iniciativa de código abierto orientada a TTS ligero y ejecutable en local, y esta variante concreta corresponde a una voz femenina en inglés estadounidense entrenada sobre el corpus CMU.

El modelo no es un LLM ni un transformer generativo de texto: es un sistema acústico que transforma fonemas IPA (procesados mediante el fonemizador gruut) en un espectrograma mel, que posteriormente se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small. Su relevancia radica en que permite síntesis de voz offline, de baja latencia y con un peso muy reducido (el repositorio ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para asistentes embebidos, sistemas domésticos y dispositivos con recursos limitados.

El empaquetado en ONNX y su integración con phoonnx y OVOS (Open Voice OS) facilitan el despliegue en entornos Python y en asistentes de voz autoalojados, sin dependencia de servicios en la nube. La licencia no está registrada en el repositorio, por lo que su uso comercial requiere verificar la licencia del release original de Larynx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz no autorregresivo basado en normalizing flows. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS aprende una alineación monotónica entre fonemas y frames de espectrograma mediante programación dinámica (Monotonic Alignment Search), lo que permite generar espectrogramas completos en una sola pasada y con mayor velocidad de inferencia. La arquitectura combina un encoder de texto (transformers) con un decoder de flows invertibles que modela la distribución del espectrograma mel condicionada a los fonemas.

El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx v1.0 sobre el corpus CMU (voz femenina en inglés estadounidense). No se dispone en la información proporcionada de detalles sobre el número exacto de horas de audio, la composición del dataset, ni si se aplicaron técnicas de ajuste fino adicionales. La variante aquí descrita es un reempaquetado en ONNX del release original, sin reentrenamiento declarado. La generación de audio final recae en el vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga automáticamente junto con la voz.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut, con normalización de texto previa a cargo de scriptconv.
- Generación de espectrogramas mel no autorregresiva, lo que permite inferencia rápida y paralela sobre la secuencia de fonemas.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable desde `mycroft.conf`.
- Uso programático en Python a través de `TTSModelManager` y el método `synthesize_wav`.
- Ejecución completamente offline, sin llamadas a servicios externos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés estadounidense; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz autoalojados: integrado en OVOS mediante el plugin de phoonnx, el modelo proporciona respuestas habladas en local sin depender de APIs cloud, adecuado para entornos domésticos con requisitos de privacidad.
- Sistemas embebidos y dispositivos de bajo consumo: al ocupar ~0,1 GB y ejecutarse en ONNX, puede desplegarse en Raspberry Pi u otros SBC para interfaces de voz en kioscos o electrodomésticos.
- Lectura de notificaciones y alertas: generación de avisos hablados en aplicaciones de monitorización, domótica o sistemas de accesibilidad, donde la latencia baja y la ejecución offline son prioritarias.
- Audiolibros y contenido narrado de forma automatizada: síntesis por frases de textos largos en inglés, con la posibilidad de procesar el texto por segmentos y concatenar los WAV resultantes.
- Pruebas y prototipado de pipelines TTS: al ser un modelo ligero y con API Python sencilla, sirve como baseline para comparar con otros sistemas TTS en experimentos de investigación o evaluación de vocoders.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido textual en aplicaciones de escritorio o web autoalojadas, con independencia de servicios externos.
- Generación de locuciones para entornos de prueba (test fixtures): producción de audio sintético determinista para tests de sistemas de reconocimiento de voz o de pipelines de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) y la naturaleza ONNX del modelo, la huella de memoria es muy reducida, del orden de cientos de MB incluyendo el vocoder.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU y en dispositivos SBC.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-en-us-cmu_fem (este) | Glow-TTS + HiFi-GAN | en-US | ~0,1 GB | ONNX | other (sin registrar) | Hugging Face |
| Otras voces Larynx (Rhasspy) | Glow-TTS + HiFi-GAN | varios | ~0,1 GB por voz | tar.gz / ONNX | según release upstream | GitHub Rhasspy |
| Piper (rhasspy/piper) | VITS | varios | variable | ONNX | MIT (mayoritariamente) | GitHub / Hugging Face |
| Coqui TTS (modelos VITS) | VITS / Tacotron2 | varios | variable | PyTorch / ONNX | MPL 2.0 (mayoritariamente) | GitHub / Hugging Face |

La comparación con Piper y Coqui TTS es orientativa: son alternativas de TTS open source de propósito general. No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda verificar el release original de Larynx antes de cualquier uso, especialmente comercial.
- Idioma único: solo inglés estadounidense; no es adecuado para síntesis en castellano ni en otros idiomas.
- Voz única: el modelo corresponde a una voz femenina concreta del corpus CMU; no permite selección de hablante.
- Calidad dependiente del vocoder: la salida final pasa por HiFi-GAN multi-VCTK small, por lo que la calidad percibida está limitada por este componente.
- Sin datos de evaluación: no se han publicado métricas objetivas (MOS, WER, latencia) en la información disponible, lo que dificulta estimar su calidad frente a alternativas.
- Naturaleza del modelo: no es un LLM; no soporta razonamiento, tool calling, agentes ni generación de texto. Cualquier expectativa en ese sentido es incorrecta.
- Dependencia de gruut y scriptconv: la normalización de texto y la fonemización requieren las dependencias `scriptconv[gruut]`, lo que añade complejidad de despliegue frente a modelos con front-end integrado.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio del corpus o en siglas y números, al depender de la fonemización automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_fem
- Release original de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_fem-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
