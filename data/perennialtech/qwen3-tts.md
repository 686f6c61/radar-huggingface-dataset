# perennialtech/qwen3-tts

## Resumen

Qwen3-TTS es un modelo de síntesis de voz (text-to-speech) publicado por el usuario perennialtech en Hugging Face, distribuido como checkpoints de un solo hablante para cuatro idiomas: inglés, chino, japonés y coreano. El modelo se basa en Qwen3-TTS-12Hz, una arquitectura de TTS derivada de la familia Qwen3, y se distribuye en formato safetensors con un tamaño de repositorio de 21,0 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve el problema de la generación de voz multilingüe con un único checkpoint por hablante, lo que simplifica el despliegue en comparación con sistemas que requieren un modelo por idioma. Está pensado para integrarse en pipelines de aplicaciones que necesitan convertir texto en audio en entornos multilingües, como asistentes de voz, doblaje automatizado o accesibilidad.

La información pública disponible es escasa: la model card se limita a una descripción de una línea y no se han publicado detalles sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos y la model card, e indica explícitamente "no disponible" en todo aquello que no se ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-TTS-12Hz (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se listan variantes GGUF) |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 21,0 GB |
| Pipeline | text-to-speech |
| Tipo de hablante | un solo hablante por checkpoint |

## Arquitectura y entrenamiento

La model card indica únicamente que los checkpoints están basados en Qwen3-TTS-12Hz, una variante de TTS de la familia Qwen3. El sufijo "12Hz" sugiere una tasa de generación de tokens de audio de 12 Hz, un parámetro típico en codecs neuronales de audio que determina la granularidad temporal de la señal sintetizada, pero no se han publicado detalles sobre la arquitectura interna (tipo de decoder, codec de audio, mecanismo de atención) ni sobre el proceso de entrenamiento.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de RLHF/DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se documenta si el modelo emplea un tokenizador de texto compartido entre idiomas o específico por idioma, ni cómo se gestiona el cambio de idioma en un mismo checkpoint. Toda esta información debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Síntesis de voz (text-to-speech) en cuatro idiomas: inglés, chino, japonés y coreano.
- Generación de audio de un solo hablante por checkpoint, según la descripción de la model card.
- Soporte multilingüe dentro de un mismo modelo, lo que permite alternar idiomas sin cambiar de checkpoint.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking mode), clonación de voz, control de emociones ni generación de audio condicionada por referencia.
- No se documenta soporte de visión ni audio de entrada; la tarea es exclusivamente texto a voz.

## Casos de uso

- Asistentes de voz multilingües: el modelo puede convertir respuestas de texto en audio en inglés, chino, japonés y coreano, lo que permite desplegar un único sistema de TTS para usuarios de distintos idiomas sin mantener cuatro modelos separados.
- Doblaje automatizado de contenido: para vídeos o cursos con audiencias en varios países, el modelo genera pistas de voz en el idioma de destino a partir de los guiones de texto, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Accesibilidad web: integración en lectores de pantalla o aplicaciones de lectura que necesitan sintetizar contenido textual en varios idiomas, aprovechando el soporte multilingüe del checkpoint.
- Sistemas de atención al cliente por voz: generación de respuestas habladas en los cuatro idiomas soportados dentro de un IVR o chatbot telefónico, siempre que la latencia del modelo cumpla los requisitos del canal (no documentada).
- Localización de videojuegos: generación de voces de un solo hablante para personajes o narradores en las cuatro lenguas cubiertas, con la posibilidad de entrenar o seleccionar checkpoints específicos por personaje.
- Generación de audiolibros y pódcast: síntesis de texto largo en un único hablante por idioma, adecuada para narración continua, aunque no se documenta la longitud máxima de texto por inferencia.
- Pruebas de concepto y prototipado: al ser un modelo de 21 GB con licencia permisiva, puede desplegarse en entornos de investigación para evaluar calidad de síntesis multilingüe antes de invertir en soluciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 21,0 GB en safetensors, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos en precisión nativa; la VRAM real dependerá de la precisión de carga y del backend.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que requiera GPUs con al menos 24 GB de VRAM para cargar los pesos completos, aunque este dato no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No confirmado. Una RTX 4090 (24 GB) podría ser el límite inferior si los pesos caben en memoria, pero no hay documentación que lo verifique.
- Opciones de despliegue: no se documentan backends compatibles (vLLM, llama.cpp, Ollama, TGI u otros). El formato safetensors sugiere carga mediante librerías de Python (por ejemplo, transformers o similares), pero no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de TTS ni datos de rendimiento que permitan establecer una comparativa rigurosa con alternativas como XTTS, Bark, VITS o modelos comerciales.

## Limitaciones y advertencias

- Información muy limitada: la model card no documenta arquitectura, parámetros, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Un solo hablante por checkpoint: no se documenta clonación de voz ni selección de hablante dentro de un mismo checkpoint, lo que limita su uso en aplicaciones que requieren múltiples voces.
- Idiomas limitados a cuatro (en, zh, ja, ko): no se documenta soporte de español ni de otras lenguas, por lo que no es adecuado para aplicaciones en castellano sin un modelo adicional.
- Riesgo de alucinación y artefactos de audio: no se documenta ninguna evaluación de fidelidad, naturalidad ni estabilidad en textos largos; en TTS esto puede manifestarse como prosodia incorrecta, omisiones o ruido.
- Sesgos: no se documenta ningún análisis de sesgos de género, acento o dialecto dentro de los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda verificar que los checkpoints derivados de Qwen3-TTS-12Hz respeten las condiciones de la licencia original del modelo base.
- Sin métricas de latencia ni throughput: no es posible garantizar requisitos de tiempo real para aplicaciones interactivas sin una evaluación propia.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/qwen3-tts
- Modelo base referenciado (Qwen3-TTS-12Hz): no se proporciona enlace directo en la información disponible.
