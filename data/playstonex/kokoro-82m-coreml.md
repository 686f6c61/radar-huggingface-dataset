# playstonex/Kokoro-82M-CoreML

## Resumen

Kokoro-82M-CoreML es una exportación a CoreML en FP16 del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por el usuario playstonex. El objetivo es ejecutar el pipeline completo de text-to-speech sobre el Apple Neural Engine, de modo que el modelo pueda correr en dispositivos iOS 18+ y macOS 15+ sin depender de backends de inferencia genéricos. El resultado es un único artefacto `kokoro_5s.mlmodelc` de 325 MB que integra en una sola llamada CoreML todas las etapas del pipeline: codificador BERT, predicción de duración, alineamiento de forma fija, módulo de prosodia y decodificador.

El modelo base Kokoro-82M es un TTS compacto de 82 millones de parámetros con una dimensión de estilo de 256 y salida a 24 kHz. Esta conversión mantiene esas características y añade un par de modelos CoreML independientes para la conversión grafema-fonema (G2P), además de 54 embeddings de voz preajustados que cubren diez idiomas. La licencia Apache-2.0 tanto del modelo base como de la conversión facilita su uso comercial.

La relevancia de esta ficha reside en que ofrece una vía concreta para integrar TTS neuronal de calidad en aplicaciones Apple nativas, con un tamaño de repositorio de 0,3 GB y sin necesidad de servidores externos. No obstante, la limitación a 5 segundos de audio por pasada y a 128 fonemas condiciona su uso a fragmentos cortos o a una segmentación previa del texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal exportado a CoreML (BERT, predicción de duración, alineamiento, prosodia y decodificador) |
| Parámetros totales | 82M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; máximo 128 fonemas y 5 s de audio (200 frames a 40 fps) por pasada |
| Tipos de cuantización | FP16 (este repo); existe una variante INT8 k-means palettized en aufklarer/Kokoro-82M-CoreML-INT8 |
| Idiomas soportados | en, zh, es, fr, hi, it, ja, ko, pt (10 voces de idioma, incluyendo inglés US y UK) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`kokoro_5s.mlmodelc` precompilado, `G2PEncoder.mlmodelc`, `G2PDecoder.mlmodelc`) |
| Frecuencia de muestreo | 24 kHz |
| Dimensión de estilo | 256 |
| Voces preajustadas | 54 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La model card no describe el proceso de entrenamiento del modelo base; únicamente documenta la conversión. El pipeline exportado a CoreML encadena cinco componentes en una sola llamada: un codificador basado en BERT, un predictor de duración, un módulo de alineamiento con forma fija, un módulo de prosodia y un decodificador que produce audio a 24 kHz. La forma fija del alineamiento es lo que impone el límite de 200 frames (5 segundos) por pasada. La conversión grafema-fonema se resuelve con dos modelos CoreML separados (`G2PEncoder` y `G2PDecoder`, de 0,7 MB y 0,8 MB respectivamente) y diccionarios de pronunciación para inglés (`us_gold.json`, `us_silver.json`).

La innovación principal de esta exportación es la integración end-to-end en una única llamada CoreML optimizada para el Apple Neural Engine, lo que reduce la sobrecarga de orquestación en dispositivo. El modelo base Kokoro-82M es conocido por su relación calidad-tamaño; sin embargo, no se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO, por lo que estos datos se indican como no disponibles.

## Capacidades

- Síntesis de voz a partir de texto en diez idiomas: inglés (US y UK), español, francés, hindi, italiano, japonés, coreano, portugués y chino.
- Conversión grafema-fonema integrada mediante modelos CoreML dedicados y diccionarios de pronunciación para inglés.
- Control de estilo y timbre mediante 54 embeddings de voz preajustados y una dimensión de estilo de 256.
- Ejecución end-to-end en una sola llamada CoreML, optimizada para el Apple Neural Engine.
- Salida de audio a 24 kHz con una duración máxima de 5 segundos por pasada.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo exclusivamente de text-to-speech.
- No se documentan capacidades de visión ni de audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: el modelo se integra mediante el SDK speech-swift y sintetiza fragmentos de hasta 5 segundos por llamada, adecuado para interfaces de accesibilidad y lectura de notificaciones sin conexión.
- Asistentes de voz offline: al ejecutarse sobre el Neural Engine, permite respuestas habladas en el dispositivo sin enviar texto a servidores externos, lo que reduce la latencia y protege la privacidad.
- Audiolibros y podcasts con segmentación previa: dividiendo el texto en fragmentos de hasta 128 fonemas y concatenando las salidas de 5 segundos se pueden generar narraciones largas con las 54 voces disponibles.
- Aprendizaje de idiomas: las voces en español, francés, italiano, japonés, coreano, portugués, chino e hindi permiten generar pronunciaciones de referencia para aplicaciones educativas.
- Localización de contenido: la generación de audio en diez idiomas facilita doblar textos de producto o tutoriales sin depender de servicios cloud.
- Pruebas de integración en CI de apps Apple: el modelo precompilado se carga directamente en el dispositivo, lo que permite validar pipelines de audio en simuladores y dispositivos reales con iOS 18+ o macOS 15+.
- Prototipado rápido con la CLI: el comando `swift run audio kokoro` permite generar archivos WAV de prueba durante el desarrollo de una app antes de integrar el SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una métrica comparativa entre variantes: la distancia log-spec de la versión INT8 es de 0,42 frente a la referencia FP16 en una utterance de validación. No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- Ejecución sobre Apple Neural Engine; requiere iOS 18+ o macOS 15+.
- Tamaño del modelo FP16: 325 MB para `kokoro_5s.mlmodelc`, más 1,5 MB para los dos modelos G2P y 0,5 MB para las voces.
- Variante INT8 disponible en aufklarer/Kokoro-82M-CoreML-INT8 con 83 MB, pensada para reducir el espacio en disco y el uso de memoria.
- No se especifican GPU concretas (A100, H100, RTX 4090) porque el modelo está orientado a hardware Apple; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante el paquete Swift speech-swift (`https://github.com/soniqo/speech-swift`) o mediante la CLI incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / límite | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-CoreML (este repo) | 82M | 5 s de audio, 128 fonemas | 10 | Apache-2.0 | CoreML, FP16 |
| Kokoro-82M-CoreML-INT8 (aufklarer) | 82M | 5 s de audio | 10 | Apache-2.0 | CoreML, INT8, 83 MB |
| hexgrad/Kokoro-82M (base) | 82M | no disponible en la información | 10 | Apache-2.0 | Pesos originales del modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la distancia log-spec mencionada (0,42 para INT8 frente a FP16).

## Limitaciones y advertencias

- Duración máxima de 5 segundos de audio y 128 fonemas por pasada; los textos largos requieren segmentación y concatenación manual.
- Solo funciona en el ecosistema Apple (iOS 18+, macOS 15+); no es portable a otras plataformas sin reconversión.
- El modelo es una conversión del modelo base; los sesgos y la calidad de pronunciación heredan las limitaciones de hexgrad/Kokoro-82M, que no se detallan en la información disponible.
- Riesgo de alucinación o pronunciación incorrecta en textos con nombres propios, siglas o idiomas distintos de los diez soportados; los diccionarios de pronunciación incluidos son solo para inglés.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los diccionarios G2P incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se documentan métricas de latencia, throughput ni calidad subjetiva (MOS) que permitan estimar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/playstonex/Kokoro-82M-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Variante INT8: https://huggingface.co/aufklarer/Kokoro-82M-CoreML-INT8
- SDK speech-swift: https://github.com/soniqo/speech-swift
- Sitio web: https://soniqo.audio
- Blog: https://soniqo.audio/blog
- Artículo relacionado MLX vs CoreML: https://blog.ivan.digital/mlx-vs-coreml-on-apple-silicon-a-practical-guide-to-picking-the-right-backend-and-why-you-should-f77ddea7b27a
