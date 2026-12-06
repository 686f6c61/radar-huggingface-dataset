# Phoonnx/glowtts-coqui-en-ljspeech-glow-tts

## Resumen

Glow-TTS en inglés estadounidense empaquetado para la librería phoonnx. El modelo original es un sistema de síntesis de voz desarrollado por Coqui, publicado en su release v0.6.1 de TTS y entrenado sobre el corpus LJSpeech. Esta ficha corresponde al artefacto redistribuido por Phoonnx en formato ONNX, listo para su uso mediante la librería phoonnx y el plugin de OVOS.

Glow-TTS es un modelo de síntesis texto-a-espectrograma basado en normalizing flows, acoplado a un vocoder externo (en este caso multiband_melgan) que convierte el espectrograma en audio. No es un modelo de lenguaje: no genera texto ni razona, sino que transforma fonemas IPA en representaciones acústicas. Su relevancia es la de ofrecer una alternativa ligera y desplegable en local para TTS en inglés, con un repo de apenas 0,1 GB.

El modelo está pensado para entornos de asistencia por voz (OVOS/Mycroft) y para pipelines de síntesis que requieran inferencia ONNX sin dependencias pesadas de GPU. La entrada de texto se procesa mediante el fonemizador gruut de la librería scriptconv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows) + vocoder multiband_melgan |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | other (el upstream declara MPL en la lista de modelos de Coqui TTS) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Vocoder | multiband_melgan-en_us-ljspeech |
| Tamano del repo | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una transformación invertible entre fonemas y espectrogramas mel. A diferencia de los modelos autoregresivos tipo Tacotron, permite síntesis paralela, lo que reduce la latencia de inferencia. El modelo se entrena con alineamientos monotónicos implícitos (Monotonic Alignment Search) que descubren la correspondencia entre fonemas y frames de audio sin supervisión explícita de duraciones.

El modelo original fue entrenado por Coqui sobre el dataset LJSpeech (audiolibros en inglés estadounidense de una única hablante). No se dispone de información sobre el número exacto de tokens, composición del dataset ni si hubo etapas de RLHF o DPO (no aplica en TTS). La innovación técnica destacable es la decodificación paralela no autoregresiva y el uso de un vocoder separado (multiband_melgan) para la generación de la forma de onda final.

## Capacidades

- Síntesis de voz texto-a-audio en inglés estadounidense (en-US).
- Conversión de texto a fonemas IPA mediante gruut (scriptconv).
- Generación de espectrogramas mel y conversión a audio mediante vocoder multiband_melgan.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, apto para despliegue en CPU y entornos embebidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Multilingüe: no, únicamente inglés estadounidense.

## Casos de uso

- Asistentes de voz locales (OVOS/Mycroft): el modelo se integra como módulo TTS en `mycroft.conf`, permitiendo respuestas habladas en inglés sin depender de servicios en la nube. Adecuado por su formato ONNX ligero y su integración nativa con el plugin de phoonnx.
- Lectura de notificaciones y alertas en sistemas domóticos: síntesis rápida de frases cortas en inglés para anuncios de estado, con latencia baja gracias a la decodificación paralela de Glow-TTS.
- Generación de audiolibros o locuciones a partir de texto: al estar entrenado sobre LJSpeech (audiolibros), el timbre resultante es adecuado para narración en inglés estadounidense.
- Pruebas de accesibilidad en aplicaciones: conversión de texto en pantalla a voz para usuarios con discapacidad visual, desplegable en local sin coste por petición.
- Pipelines de generación de contenido multimedia: producción de pistas de voz para vídeos o podcasts en inglés, integrando el modelo en scripts Python mediante la API de phoonnx.
- Prototipado de sistemas de voz en investigación: al ser un modelo pequeño (repo de 0,1 GB) y ONNX, sirve como baseline reproducible para comparar con otros TTS en experimentos académicos.
- Sustitución de servicios TTS comerciales en entornos con requisitos de privacidad: la inferencia local evita enviar texto a terceros, adecuado para aplicaciones que manejan datos sensibles en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamaño del repo (0,1 GB) y el formato ONNX, es esperable que quepa en CPU y GPUs de gama baja, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. Al ser ONNX, puede ejecutarse en CPU; no se especifican GPU concretas.
- Compatibilidad con GPU consumer: no confirmada explícitamente, pero el tamaño reducido sugiere que sí en tarjetas con pocos GB de memoria.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS Coqui en-US LJSpeech (este) | Glow-TTS + melgan | en-US | ONNX | other (upstream MPL) | Hugging Face (Phoonnx) |
| Tacotron 2 (Coqui) | Autoregresivo + vocoder | en-US | PyTorch | MPL | Coqui TTS |
| VITS (Coqui) | VAE + flows + GAN | en-US | PyTorch | MPL | Coqui TTS |
| FastSpeech 2 (varios) | No autoregresivo | en-US | PyTorch/ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- Entrenado sobre LJSpeech, una única hablante: el timbre de voz está limitado a esa locutora y no permite selección de voces.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o nombres propios, al depender de fonemización gruut.
- La licencia declarada es "other"; el upstream indica MPL en la lista de modelos de Coqui TTS. Es necesario verificar los términos exactos antes de uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- No se han publicado benchmarks ni métricas de calidad (MOS) en la información disponible, por lo que la calidad subjetiva no está validada documentalmente.
- Dependencia del vocoder externo multiband_melgan, que phoonnx descarga junto con la voz; su disponibilidad debe garantizarse en el despliegue.
- El repo tiene solo 91 descargas y 0 likes, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-en-ljspeech-glow-tts
- Upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--glow-tts.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder multiband_melgan: https://huggingface.co/Phoonnx/multiband_melgan-en_us-ljspeech
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
