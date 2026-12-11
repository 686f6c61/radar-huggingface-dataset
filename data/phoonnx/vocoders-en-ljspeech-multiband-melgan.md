# Phoonnx/vocoders-en-ljspeech-multiband-melgan

## Resumen

Multiband MelGAN es un vocoder neuronal desarrollado originalmente por Coqui para su librería TTS, aquí empaquetado en formato ONNX por el proyecto Phoonnx. Su función es convertir espectrogramas mel (la representación intermedia que producen los modelos acústicos de síntesis de voz) en audio de forma de onda, completando así la segunda etapa de un pipeline TTS de dos fases. No es un modelo de lenguaje ni un generador de texto: es un componente de inferencia especializado.

El modelo se distribuye como artefacto ONNX dentro de la colección de vocoders de Phoonnx, pensada para integrarse con el motor de síntesis de voz de OVOS (Open Voice OS). Concretamente, la model card lo asocia al modelo acústico GlowTTS entrenado sobre el corpus LJSpeech en inglés estadounidense, de modo que ambos forman un par voz-vocoder listo para usar.

Su relevancia es práctica: permite desplegar síntesis de voz en inglés sin depender del stack completo de PyTorch, al ofrecer los pesos en ONNX. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face, lo que sugiere pesos muy ligeros o un empaquetado mínimo; no se publican cifras de parámetros ni de contexto porque no aplican a este tipo de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiband MelGAN (vocoder generativo, familia GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vocoder; no procesa texto) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | en-US (idioma de las voces que lo utilizan) |
| Licencia | other (el upstream declara MPL en la lista de modelos de Coqui TTS) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Multiband MelGAN es una variante de MelGAN en la que el generador opera en múltiples bandas de frecuencia, lo que reduce el coste computacional del upsampling y mejora la calidad perceptual del audio sintetizado frente al MelGAN original. El modelo se entrena de forma adversarial contra discriminadores multiescala, tomando espectrogramas mel como entrada y produciendo la forma de onda final. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento posteriores; únicamente indica que el checkpoint proviene de la release v0.6.1 de Coqui TTS y que está entrenado sobre LJSpeech, un corpus de una única hablante en inglés estadounidense.

El empaquetado para Phoonnx consiste en exportar el modelo a ONNX para su ejecución con ONNX Runtime, lo que elimina la dependencia de PyTorch en tiempo de inferencia. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, ya que no son aplicables a un vocoder de este tipo.

## Capacidades

- Conversión de espectrogramas mel a audio de forma de onda (síntesis de voz).
- Integración directa con el modelo acústico GlowTTS `coqui-en-ljspeech-glow-tts` dentro del índice de voces de Phoonnx.
- Ejecución mediante ONNX Runtime, sin necesidad de PyTorch.
- Descarga automática gestionada por Phoonnx al seleccionar una voz compatible; no requiere un paso de configuración propio.
- Soporte exclusivo para inglés estadounidense (en-US).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: su alcance es estrictamente la síntesis de audio.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales: el vocoder se integra en OVOS para convertir las representaciones mel generadas por GlowTTS en audio reproducible, permitiendo asistentes de voz que funcionan sin conexión y sin GPU dedicada gracias al runtime ONNX.
- Síntesis de voz en pipelines de dos fases: cualquier aplicación que ya genere espectrogramas mel con un modelo acústico compatible puede usar este vocoder como etapa final, sustituyendo al vocoder de referencia de Coqui con una alternativa ONNX.
- Lectura de textos en inglés en aplicaciones de accesibilidad: artículos, notificaciones o documentos pueden sintetizarse con la voz LJSpeech para usuarios con discapacidad visual, con una latencia baja al ejecutarse en CPU.
- Generación de avisos y locuciones pregrabadas dinámicas: sistemas de megafonía, domótica o interfaces de atención telefónica que necesitan locuciones en inglés generadas en tiempo real a partir de plantillas de texto.
- Prototipado de productos TTS: equipos que evalúan la calidad de una voz concreta antes de comprometerse con un proveedor comercial pueden desplegar este par voz-vocoder de forma local y gratuita.
- Investigación en síntesis de voz: sirve como vocoder de referencia para comparar la calidad perceptual de nuevos modelos acústicos manteniendo constante la etapa de generación de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un vocoder ligero y ejecutarse en ONNX Runtime, es probable que quepa en CPU sin GPU, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponibles; cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) sería suficiente en principio.
- GPU de consumo: previsiblemente sí, dado el reducido tamaño del repositorio, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime a través de la librería Phoonnx; también puede ejecutarse en OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multiband MelGAN (este) | Vocoder GAN multibanda | ONNX | en-US | other (upstream MPL) | Hugging Face, vía Phoonnx |
| HiFi-GAN | Vocoder GAN | PyTorch / ONNX (según empaquetado) | Multilingüe según checkpoint | Varía por checkpoint | Coqui TTS, otros repositorios |
| MelGAN original | Vocoder GAN | PyTorch | Multilingüe según checkpoint | Varía por checkpoint | Coqui TTS |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo genera audio en inglés estadounidense y con la voz de LJSpeech; no es multilingüe ni multi-hablante.
- No es un modelo de texto: no puede usarse para generación, razonamiento ni ninguna tarea de lenguaje.
- La licencia figura como "other" en Hugging Face y el upstream declara MPL; conviene verificar los términos exactos antes de un uso comercial, ya que la model card no reproduce el texto completo de la licencia.
- El repositorio muestra 0 descargas y 0 likes, lo que indica que es un artefacto recién empaquetado sin validación comunitaria amplia.
- La calidad del audio depende del modelo acústico que genere los espectrogramas mel; un espectrograma defectuoso producirá artefactos audibles.
- Al ser un vocoder GAN, puede introducir ruido o artefactos en fonemas poco representados en LJSpeech.
- No se documentan sesgos específicos, pero al entrenarse sobre una única hablante, la voz resultante hereda sus características y no representa diversidad de acentos.

## Enlaces

- [Hugging Face: Phoonnx/vocoders-en-ljspeech-multiband-melgan](https://huggingface.co/Phoonnx/vocoders-en-ljspeech-multiband-melgan)
- [Checkpoint upstream de Coqui TTS v0.6.1](https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/vocoder_models--en--ljspeech--multiband-melgan.zip)
- [Repositorio Phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección de vocoders de Phoonnx](https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9)
- [Modelo acústico asociado: glowtts-en_us-ljspeech-coqui-gruut](https://huggingface.co/Phoonnx/glowtts-en_us-ljspeech-coqui-gruut)
