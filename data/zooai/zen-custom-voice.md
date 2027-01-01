# zooai/zen-custom-voice

## Resumen

Zen Custom Voice (repositorio `zenlm/zen-custom-voice`) es un modelo de síntesis de voz (text-to-speech) con adaptación de voz personalizada zero-shot, integrado en la suite de audio de Zen LM. Lo desarrollan conjuntamente Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad 501(c)(3), y la distribución publicada bajo `zooai/zen-custom-voice` corresponde a la edición Zoo Labs Foundation, derivada por ajuste fino del maestro canónico `zenlm/zen-custom-voice`.

El modelo resuelve un problema concreto de producción: clonar o adaptar una voz a partir de una referencia sin reentrenamiento, en inglés y chino, con una ventana de contexto de audio de 12 Hz. Su tamaño es contenido: los metadatos del Hub reflejan 1.916.676.352 parámetros (aproximadamente 1,9 mil millones) y un repositorio de 4,5 GB en formato safetensors, lo que sitúa la inferencia en el rango de una GPU de consumo con cuantización.

Es relevante ahora porque se publica bajo licencia Apache-2.0, con integración directa en `transformers` y compatibilidad con endpoints, lo que permite desplegarlo en infraestructura propia sin restricciones comerciales de peso. Aun así, la ficha debe leerse con cautela: la model card es principalmente organizativa y no aporta detalles de arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura `qwen3_tts` en el Hub; sin descripción técnica en la model card) |
| Parametros totales | 1.916.676.352 (según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "12hz" como etiqueta, sin definir el contexto máximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingl\u00e9s (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna. Las etiquetas del Hub y de la model card apuntan a una arquitectura de la familia `qwen3_tts` y a un módulo de códec o representación de audio a 12 Hz, pero no se detalla el número de capas, el tipo de atención, la estrategia de decodificación de audio ni si se emplea un códec discreto con cuantización vectorial. El pipeline declarado es `text-to-speech` y la librería de inferencia es `transformers`.

Respecto al entrenamiento, la model card únicamente indica que `zooai/zen-custom-voice` es un ajuste fino (`base_model_relation: finetune`) de `zenlm/zen-custom-voice`. No se especifica el volumen de datos, la composición del corpus, el uso de RLHF/DPO ni técnicas de alineación. Tampoco hay innovaciones técnicas documentadas aparte del propio ajuste personalizado zero-shot. Cualquier afirmación sobre datos o método de entrenamiento sería inventada, por lo que se marca como no disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con pipeline declarado `text-to-speech`.
- Clonación y adaptación de voz zero-shot: la model card menciona explícitamente la adaptación de voz personalizada sin reentrenamiento.
- Capacidad de diseño de voz asociada a la suite Zen LM, que incluye el modelo hermano Zen Voice Design.
- Soporte multilingüe limitado a inglés y chino.
- Representación de audio a 12 Hz (etiqueta de la model card), que sugiere un códec de baja tasa para generación eficiente.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada, transcripción ni modo de razonamiento.

## Casos de uso

- Audiolibros y narración long-form: el modelo sintetiza texto en inglés y chino con una voz clonada a partir de una muestra de referencia, lo que permite mantener consistencia de timbre a lo largo de un capítulo sin reentrenar por sección.
- Atención al cliente con voz de marca: se adapta la voz corporativa una sola vez y se reutiliza en respuestas generadas por un LLM, integrándose en pipelines de TTS en servidor mediante `transformers`.
- Generación de voz para doblaje y localización de producto: al soportar inglés y chino y clonación zero-shot, permite producir pistas de voz en ambos idiomas a partir de referencias de hablantes distintos.
- Prototipado de asistentes de voz en investigación: con 1,9 mil millones de parámetros y pesos safetensors, cabe en una GPU de consumo cuantizado, lo que facilita experimentos de diálogo hablado sin infraestructura de centros de datos.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o mensajes a audio con una voz personalizada elegida por el usuario, útil en aplicaciones de lectura asistida.
- Investigación federada y DeSci: la edición Zoo Labs publica el modelo para evolución federada sobre `zoo.network`, lo que encaja en experimentos de ajuste fino colectivo (Linux Foundation-style) con licencia Apache-2.0.
- Generación de voces para contenido sintético y videojuegos: clonación rápida de voces de personajes sin pipeline de entrenamiento dedicado, siempre que se cumplan las obligaciones de consentimiento y etiquetado de contenido sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: alrededor de 4 GB solo para pesos (1,9 mil millones de parámetros a 2 bytes), más overhead de activaciones y del códec de audio; estimación orientativa de 6-8 GB en precisión completa.
- Con cuantización de 8 bits, los pesos bajarían a unos 2 GB y la inferencia podría entrar en GPU de 8 GB; en 4 bits, alrededor de 1 GB de pesos, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16, como RTX 3070/4060 Ti; A100, H100 o L40S para despliegue en servidor con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8-12 GB en precisión reducida, aunque la model card no ofrece medidas verificadas.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles del Hub; soporte de vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponible; no se publican mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Custom Voice (zooai/zen-custom-voice) | ~1,92 B | no disponible | en, zh | Apache-2.0 | Hugging Face, transformers |
| Zen TTS 1.7B (zenlm) | 1,7 B (según nombre, no verificado en esta búsqueda) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Zen TTS 0.6B (zenlm) | 0,6 B (según nombre, no verificado) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Zen Voice Design (zenlm) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos de la misma suite citados en la model card; no se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos hermanos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero un modelo de clonación de voz entrenado en inglés y chino hereda los sesgos de acento, género y registro de su corpus, que aquí no se describe.
- Riesgo de alucinación y artefactos de audio: no se publican evaluaciones de inteligibilidad, naturalidad (MOS) ni tasa de errores de pronunciación, por lo que la calidad en producción debe medirse por el usuario.
- Idiomas limitados a inglés y chino: no hay soporte declarado de castellano ni de otras lenguas.
- La clonación de voz plantea riesgos de suplantación y de uso no consentido; aunque la licencia Apache-2.0 permite uso comercial, el despliegue debe incorporar consentimiento explícito de la voz de referencia y mecanismos de marcado de audio sintético.
- El repositorio `zooai/zen-custom-voice` es una edición derivada por ajuste fino del maestro `zenlm/zen-custom-voice`; conviene verificar que los pesos de la edición Zoo mantienen el comportamiento del modelo canónico.
- Los metadatos del Hub indican 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó y actualizó el 2027-01-01, por lo que no existe evidencia pública de uso en producción.
- No se documentan requisitos de versión de `transformers`, dependencias del códec de audio ni compatibilidad con cuantizaciones; la integración puede requerir trabajo adicional.
- Los campos de arquitectura, contexto y cuantización están sin documentar, lo que dificulta estimar costes de servicio y latencia antes de desplegar.

## Enlaces

- Hugging Face (edición Zoo): https://huggingface.co/zooai/zen-custom-voice
- Modelo base canónico: https://huggingface.co/zenlm/zen-custom-voice
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada: https://zoo.network
