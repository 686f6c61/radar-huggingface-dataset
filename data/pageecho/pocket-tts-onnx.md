# PageEcho/pocket-tts-onnx

## Resumen

Pocket TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Kyutai, con aproximadamente 100 millones de parámetros y diseñado para ejecutarse en CPU sin necesidad de GPU. Este repositorio concreto, `PageEcho/pocket-tts-onnx`, es un espejo (mirror) de los bundles ONNX cuantizados a int8 del modelo original, junto con los ficheros de voz compatibles, para cuatro idiomas: inglés, alemán, español e italiano. No se trata de un modelo nuevo, sino de una réplica byte a byte de los ficheros upstream en las revisiones indicadas.

La relevancia de este espejo radica en que garantiza la disponibilidad de los ficheros exactos con los que se verificó la aplicación PageEcho, una app de lectura offline para iOS e iPadOS que lee libros en voz alta en el dispositivo. Al combinar en un único repositorio los pesos ONNX exportados por KevinAHM y las voces de Kyutai, se evita la dependencia de múltiples repositorios que podrían cambiar o desaparecer.

El modelo base emplea una arquitectura de dos etapas con un decodificador neuronal de audio Mimi, y está pensado para inferencia en dispositivo (on-device) con requisitos de cómputo muy reducidos gracias a la cuantización int8 de sus grafos principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal con decodificador Mimi; grafos ONNX separados (text conditioner, flow LM main, flow LM flow, Mimi decoder) |
| Parámetros totales | ~100 M (modelo base Pocket TTS) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (grafos principales) y fp32 (text conditioner) |
| Idiomas soportados | inglés (en), alemán (de), español (es), italiano (it) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (grafos) y safetensors (voces/embeddings) |

## Arquitectura y entrenamiento

El modelo base Pocket TTS de Kyutai es un sistema de síntesis de voz de aproximadamente 100 millones de parámetros concebido para ejecutarse en CPU. La exportación ONNX descompone el modelo en varios grafos: un `text_conditioner` en fp32 que procesa el texto de entrada, un `flow_lm_main_int8` y un `flow_lm_flow_int8` que constituyen el núcleo generativo, y un `mimi_decoder_int8` que convierte las representaciones latentes en audio. Cada carpeta de idioma es un bundle autocontenido con `bundle.json`, `tokenizer.model` y los cuatro grafos mencionados.

Las voces no son grabaciones, sino estados de modelo guardados en formato `.safetensors`. Proceden de fuentes como el corpus VCTK (CSTR, Universidad de Edimburgo), el Unmute Voice Donation Project y Mozilla Common Voice, todas con licencias permisivas (CC BY 4.0 o CC0 1.0). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, alemán, español e italiano.
- Ejecución en CPU sin GPU, gracias a los grafos ONNX cuantizados a int8.
- Selección de voz entre un conjunto de embeddings preentrenados (Alba, Anna, Vera, Charles, George, Marius, y voces específicas por idioma como Jürgen, Lola y Giovanni).
- Inferencia en dispositivo (on-device), orientada a aplicaciones móviles como iOS e iPadOS.
- No incluye clonación de voz: el encoder Mimi no está incluido en este espejo.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües limitadas a los cuatro idiomas indicados; no se incluyen francés ni portugués.

## Casos de uso

- Lectura de libros en voz alta en aplicaciones móviles: PageEcho emplea este modelo para narrar texto en el dispositivo, sin conexión y sin enviar datos a servidores, lo que preserva la privacidad del usuario.
- Audiolibros y contenido accesible: generación de narraciones para personas con discapacidad visual o dificultades de lectura, con voces en varios idiomas y sin coste de infraestructura en la nube.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio o móviles que necesiten respuestas habladas con baja latencia y sin dependencia de red.
- Aprendizaje de idiomas: reproducción de frases en inglés, alemán, español o italiano con voces nativas para practicar pronunciación y comprensión auditiva.
- Sistemas de navegación o señalización por voz: anuncios hablados en dispositivos con recursos limitados, donde una GPU no es viable.
- Prototipado rápido de interfaces de voz: los bundles ONNX permiten integrar TTS en pipelines de Python o en apps nativas mediante runtime ONNX, sin necesidad de entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo está diseñado para ejecutarse sin GPU. El tamaño total del repositorio es de 676,2 MB, y cada bundle de idioma ocupa aproximadamente 125 MB (76,3 MB del grafo principal int8, 22,7 MB del decodificador Mimi, 16,4 MB del text conditioner y 10,0 MB del flow).
- GPU recomendadas: no necesarias; el modelo funciona en CPU. No se dispone de datos sobre rendimiento en GPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño, pero el diseño apunta a CPU y dispositivos móviles.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en Python, iOS, Android u otras plataformas; integración nativa en apps móviles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Ejecución en CPU |
|---|---|---|---|---|---|
| Pocket TTS (este espejo ONNX int8) | ~100 M | en, de, es, it | ONNX int8 / safetensors | CC BY 4.0 | Sí |
| Pocket TTS original (kyutai/pocket-tts) | ~100 M | en, de, es, it (y otros en el repo original) | safetensors / fp32 | CC BY 4.0 | Sí |
| Exportación ONNX de KevinAHM | ~100 M | según bundle | ONNX fp32 e int8 | CC BY 4.0 | Sí |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo con alternativas como Piper, Coqui TTS o VITS en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo, no un modelo nuevo; no debe citarse como modelo original.
- No incluye el encoder Mimi, por lo que no es posible clonar voces con estos ficheros.
- No se incluyen los bundles fp32 ni los de 24 capas; solo los int8.
- No se incluyen los idiomas francés ni portugués.
- Solo están disponibles las voces listadas; otras voces del repositorio original no se han replicado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero deben respetarse las licencias de cada voz (CC BY 4.0 o CC0 1.0 según la fuente).
- Al ser un modelo TTS, no genera texto ni razona; no es adecuado para tareas de lenguaje.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí puede producir prosodia o pronunciación imprecisa en textos complejos.
- No se han publicado datos de sesgos ni evaluaciones de calidad subjetiva en la información disponible.

## Enlaces

- Repositorio del espejo: https://huggingface.co/PageEcho/pocket-tts-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Exportación ONNX original: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces originales: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Fuentes de voces: https://huggingface.co/kyutai/tts-voices
- Repositorio GitHub de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Issue sobre la voz Jürgen: https://github.com/kyutai-labs/pocket-tts/issues/439
- App PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Sitio web de PageEcho: https://page-echo.com
