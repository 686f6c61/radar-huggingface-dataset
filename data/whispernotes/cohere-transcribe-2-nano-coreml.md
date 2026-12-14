# whispernotes/cohere-transcribe-2-nano-coreml

## Resumen

Cohere Transcribe 2 Nano (Core ML) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano a formato Core ML, publicada por Whisper Notes. El objetivo es ejecutar transcripción de voz con marcas de tiempo a nivel de palabra directamente en dispositivos Apple (iPhone y Mac), aprovechando la Neural Engine y la GPU integrada, sin depender de servicios en la nube ni de frameworks de inferencia genéricos como PyTorch o llama.cpp.

La conversión no reentrena los pesos originales: parte del checkpoint publicado por Cohere Labs y lo empaqueta en 17 archivos Core ML (519 MB en total) bajo licencia Apache 2.0. Según la model card, en un MacBook Air con chip M5 el modelo es 6,3 veces más rápido que el checkpoint oficial de PyTorch ejecutándose en la GPU de Apple, y consume entre 66 y 100 MiB de memoria en pico con las marcas de tiempo activadas, frente a más de 2,6 GiB del modelo original en CPU.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y está pensado para aplicaciones de dictado, notas de voz y transcripción local en el ecosistema Apple, donde la privacidad y la latencia baja son requisitos habituales. Su relevancia actual radica en que demuestra que un modelo ASR de tamaño "nano" puede ejecutarse íntegramente en dispositivo con un rendimiento competitivo frente a alternativas como el SDK FluidAudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en transformer (arquitectura original de Cohere Transcribe 2 Nano); la conversión Core ML separa encoder, decoder por pasos, cross-KV y detector de fronteras en cuatro paquetes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventanas de audio pre-cortadas; en la prueba de 15 minutos se usaron 33 ventanas) |
| Tipos de cuantizacion | Conversión Core ML con pesos cuantizados (el modelo base está marcado como `quantized`); no se detalla el esquema exacto de bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 (tanto el código de conversión como los pesos convertidos y el modelo original de Cohere) |
| Formato de pesos | Core ML (.mlpackage compilados con `coremlcompiler`); paquete de 17 archivos, 519 MB, distribuido como ZIP con verificación SHA-256 |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo original de Cohere Labs, más allá de indicar que se trata de un modelo de transcripción con soporte de marcas de tiempo a nivel de palabra. La conversión a Core ML descompone el modelo en cuatro paquetes: `CohereEncoder`, `NanoBoundary`, `NanoCrossKV` y `NanoDecoderStep`, lo que sugiere una arquitectura encoder-decoder con decodificación por pasos y un componente específico para detectar fronteras de palabras o segmentos.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La conversión en sí no implica reentrenamiento: se limita a transformar los pesos publicados. La innovación técnica destacable es el empaquetado para ejecución en dispositivo con memoria muy contenida (66-100 MiB en pico) y la inclusión de marcas de tiempo sin coste adicional apreciable, además de un host de referencia en Swift para Mac disponible en el repositorio de GitHub.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas, con salida de texto transcrito.
- Generación de marcas de tiempo a nivel de palabra, útiles para subtitulado, búsqueda y alineación.
- Ejecución totalmente en dispositivo en iOS 18 o macOS 15 y posteriores, sin conexión a red.
- Aprovechamiento de la Neural Engine y la GPU de Apple para inferencia acelerada.
- Procesamiento por ventanas de audio, con agregación de resultados en grabaciones largas (probado con una grabación de 15 minutos dividida en 33 ventanas).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado y notas de voz en iPhone: la aplicación puede transcribir en tiempo real o en diferido sin enviar audio a servidores, gracias al bajo consumo de memoria (66 MiB en un iPhone 12 mini) y a la latencia de 1,49 s para 80 s de habla.
- Subtitulado automático de vídeos y pódcast: las marcas de tiempo a nivel de palabra permiten generar subtítulos sincronizados sin post-procesado adicional.
- Transcripción de reuniones largas en Mac: con 11,2 s para una grabación de 15 minutos en un M5 MacBook Air, es viable procesar actas completas localmente.
- Aplicaciones de accesibilidad: conversión de voz a texto en dispositivos Apple para personas con dificultades auditivas o motoras, sin depender de la nube.
- Búsqueda y indexación de archivos de audio: la transcripción con timestamps facilita indexar grabaciones y localizar fragmentos concretos por palabra clave.
- Asistentes de voz multilingües: el soporte de 14 idiomas permite construir interfaces de voz que cambian de idioma sin cambiar de modelo.
- Herramientas de análisis de llamadas o atención al cliente: transcripción local de conversaciones para extraer métricas y resúmenes sin exponer datos sensibles.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan tiempos y memoria en dispositivos Apple, no métricas de calidad ASR estándar (WER, MMLU, etc.). Se presentan a continuación los resultados de rendimiento disponibles:

| Prueba | Este modelo | Alternativa | Mejora |
|---|---:|---:|---:|
| M5 MacBook Air, 8 clips (80 s), tiempo | 0,860 s | PyTorch GPU BF16: 5,393 s | 6,3x más rápido |
| M5 MacBook Air, 8 clips, memoria pico | 100,87 MiB | FluidAudio SDK: 533,49 MiB | 81% menos |
| iPhone 12 mini, 8 clips, tiempo | 1,4582 s | FluidAudio SDK: 6,5209 s | 77,65% menos tiempo |
| iPhone 15, 8 clips, tiempo | 1,2722 s | FluidAudio SDK: 3,0699 s | 59,11% menos tiempo |
| M5 MacBook Air, grabación 15 min, tiempo | 11,2171 s | FluidAudio SDK: 19,8501 s | 43,42% menos tiempo |
| M5 MacBook Air, grabación 15 min, memoria pico | 125,77 MiB | FluidAudio SDK: 653,22 MiB | 81% menos |

En precisión, la model card indica "ediciones iguales al SDK FluidAudio (decoder v4) en 535 de 544 clips de regresión, menos en 6 y más en 3". No se han publicado resultados de benchmarks estándar de ASR (como WER por idioma) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 66-100 MiB en pico en iPhone 12 mini, iPhone 15 y M5 MacBook Air con marcas de tiempo activadas; 125,77 MiB en una grabación de 15 minutos en M5 MacBook Air.
- Dispositivos recomendados: iPhone 12 mini o superior, iPhone 15, Mac con chip M5 (probado); requiere iOS 18 o macOS 15 y posteriores.
- Cabe en hardware de consumo: sí, está diseñado específicamente para iPhone y Mac con Neural Engine.
- Opciones de despliegue: Core ML con `coremlcompiler` de Xcode; se necesita un host propio que implemente preprocesado de audio, ventaneo, decodificación y alineación de palabras. Hay un host de referencia en Swift para Mac en el repositorio de GitHub.
- Latencia y throughput: 0,86 s para 80 s de habla en M5 MacBook Air; 1,27 s en iPhone 15; 1,49 s en iPhone 12 mini; 11,2 s para 15 minutos de audio en M5 MacBook Air.
- No se soportan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML y el pipeline es específico de Apple.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Memoria pico (iPhone 12 mini) | Tiempo 8 clips (iPhone 12 mini) |
|---|---|---|---:|---:|---:|
| whispernotes/cohere-transcribe-2-nano-coreml (este) | Core ML | 14 | Apache 2.0 | 66,2 MiB | 1,494 s |
| FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit | Core ML 8-bit | 14 | Apache 2.0 | 86,9 MiB | 2,043 s |
| SYMPHONICS (conversión Core ML) | Core ML | no disponible | no disponible | 143,6 MiB | 2,672 s |
| FluidInference/cohere-transcribe-2.0-nano-coreml (q8) | Core ML q8 | 14 | Apache 2.0 | 260,6 MiB | 3,545 s |
| CohereLabs/cohere-transcribe-2.0-nano (original) | PyTorch | 14 | Apache 2.0 | 2.637,1 MiB (CPU) / 3.106,8 MiB (GPU) | 8,608 s (CPU) / 5,393 s (GPU) en M5 |

Todas las alternativas comparadas son conversiones del mismo modelo base, por lo que la calidad de transcripción es equivalente; las diferencias están en eficiencia de ejecución y empaquetado.

## Limitaciones y advertencias

- La model card no documenta sesgos específicos del modelo; al ser una conversión del modelo de Cohere Labs, hereda los sesgos del entrenamiento original, no detallados aquí.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada; no se aportan métricas de WER por idioma para cuantificarlo.
- El paquete Core ML no incluye runtime: el integrador debe implementar el preprocesado de audio, el ventaneo, la decodificación y la alineación de palabras, lo que aumenta la complejidad de integración.
- Requiere iOS 18 o macOS 15 y posteriores; no es portable a Android, Linux ni Windows.
- El verificador rechaza archivos extra junto al modelo, lo que exige un flujo de compilación cuidadoso con `coremlcompiler`.
- La comparación con FluidAudio en iPhone 12 mini incluye un cambio de decoder (v4 a v5) que afecta al resultado; la propia model card advierte que parte de la mejora del 77,65% se debe a ese cambio.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de prueba (CC BY 4.0) no se incluyen en el paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whispernotes/cohere-transcribe-2-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Write-up con método y gráficas: https://whispernotes.app/research/cohere-transcribe-2-nano-core-ml
- Código de conversión y ejemplo para Mac: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml
- Conversión de FluidVoice-Labs (8-bit): https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit
- Conversión de FluidInference (q8): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- SDK FluidAudio: https://github.com/FluidInference/FluidAudio
- Issue de FluidAudio sobre el decoder v5: https://github.com/FluidInference/FluidAudio/issues/1265
