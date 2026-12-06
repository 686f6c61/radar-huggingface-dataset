# Phoonnx/coqui-vits-it-mai_female-vits

## Resumen

El modelo `Phoonnx/coqui-vits-it-mai_female-vits` es un sistema de síntesis de voz (text-to-speech) en italiano basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir del modelo `tts_models--it--mai_female--vits` de su colección TTS v0.6.1. Phoonnx se encarga únicamente de empaquetarlo en formato ONNX para su ejecución ligera mediante su propia librería de inferencia, por lo que el modelo subyacente es el VITS original de Coqui entrenado sobre el corpus M-AILABS en italiano con una voz femenina.

VITS (Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un prior normalizing flow, un decodificador basado en HiFi-GAN y un discriminador adversarial, lo que permite generar audio de forma directa desde texto sin necesidad de un vocoder separado. El modelo está pensado para síntesis de voz en italiano a partir de caracteres (front-end de grafemas), lo que simplifica su integración en pipelines ligeros.

Su relevancia actual radica en que ofrece una alternativa de despliegue ONNX de bajo coste computacional para TTS en italiano, con licencia Apache-2.0 y un tamaño de repositorio de apenas 0,1 GB, adecuada para asistentes de voz embebidos, sistemas OVOS y aplicaciones donde no se dispone de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS original de Coqui, un sistema end-to-end de síntesis de voz que integra en un único modelo el codificador de texto, el prior normalizing flow, el decodificador generativo y el discriminador adversarial empleado durante el entrenamiento. El decodificador está basado en HiFi-GAN, lo que permite generar formas de onda de audio directamente sin vocoder externo. La entrada de texto se procesa a nivel de grafemas mediante `GraphemePhonemizer` de la librería `scriptconv`, es decir, sin conversión fonética explícita.

El modelo upstream fue entrenado por Coqui sobre el corpus M-AILABS en italiano, con una voz femenina, y publicado dentro de la release v0.6.1 de Coqui TTS. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o fine-tuning adicionales. Phoonnx no reentrena el modelo: solo lo convierte a ONNX y lo empaqueta para su uso con su librería y con el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto plano.
- Generación de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Entrada basada en grafemas (caracteres del texto), sin necesidad de fonemización manual.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, lo que permite inferencia ligera en CPU.
- Voz femenina única (`it-mai_female`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite dotar de voz en italiano a asistentes domésticos sin depender de servicios en la nube, gracias a su reducido tamaño (0,1 GB) y ejecución ONNX.
- Lectura de textos en italiano en aplicaciones de accesibilidad: se puede usar para convertir artículos, notificaciones o mensajes en audio para usuarios con discapacidad visual, con latencia baja en CPU.
- Generación de locuciones para contenidos audiovisuales: útil para producir narraciones en italiano de forma automatizada en pipelines de vídeo o pódcast, con una voz femenina consistente.
- Sistemas de información al viajero o atención al público en italiano: el modelo puede sintetizar anuncios y respuestas pregrabadas dinámicamente en entornos con recursos limitados.
- Prototipado rápido de interfaces conversacionales en italiano: al ser un modelo ONNX ligero, permite iterar en el diseño de flujos de voz sin infraestructura GPU.
- Integración en dispositivos de borde (Raspberry Pi, routers, altavoces inteligentes): su tamaño reducido y su formato ONNX lo hacen apto para hardware con poca memoria y sin aceleración dedicada.
- Pruebas de regresión en pipelines de TTS: sirve como referencia reproducible para comparar calidad de síntesis en italiano frente a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es esperable que funcione en CPU sin GPU, aunque no se especifican cifras oficiales.
- GPU recomendadas: no disponibles; el modelo está pensado para inferencia ligera y no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí (cualquier GPU con soporte ONNX Runtime), si bien no se confirma en la documentación.
- Opciones de despliegue: `phoonnx` (Python) y `ovos-tts-plugin-phoonnx` (OVOS). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-it-mai_female-vits | VITS | Italiano | Apache-2.0 | ONNX | no aplica | Hugging Face (92 descargas) |
| Coqui TTS `tts_models--it--mai_female--vits` (upstream) | VITS | Italiano | Apache-2.0 | PyTorch (checkpoint) | no aplica | GitHub Coqui TTS |
| Otros modelos VITS empaquetados por Phoonnx (colección VITS) | VITS | Varios | Apache-2.0 (según modelo) | ONNX | no aplica | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza italiano; no soporta otros idiomas.
- Voz única femenina (`mai_female`); no hay variedad de hablantes ni control de estilo o emoción.
- Entrada basada en grafemas: la pronunciación depende de la normalización de `scriptconv` y puede fallar en palabras extranjeras, siglas o números complejos.
- Riesgo de artefactos y prosodia limitada en frases largas o con puntuación atípica, propio de los modelos VITS de esta generación.
- No apto para clonación de voz ni para síntesis expresiva.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del corpus M-AILABS para usos comerciales concretos.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus concreto puede reflejar las características de dicho corpus.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido; la responsabilidad del texto de entrada recae en la aplicación.
- La fecha de creación indicada (2026-11-14) es futura respecto a la información habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-it-mai_female-vits
- Modelo upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_female--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
