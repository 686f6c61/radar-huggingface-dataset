# Trelis/voice-isolator

## Resumen

Trelis/voice-isolator es un modelo de mejora de voz (speech enhancement) y aislamiento de voz orientado a inferencia en tiempo real, publicado por Trelis sobre el modelo base weya-ai/hush mediante fine-tuning. Su propósito es separar y limpiar la señal de voz humana frente a ruido de fondo, música u otras fuentes de audio, una tarea crítica en pipelines de transcripción, videollamadas, asistentes de voz y preprocesado de datasets de audio.

El modelo se distribuye bajo la licencia Polyform Small Business 1.0.0, una licencia source-available con restricciones para uso comercial de mayor escala, y su acceso está restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargar los pesos. El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere que los pesos no están alojados directamente en el repo o que el dato no está actualizado.

La información pública disponible es escasa: no se especifican parámetros, arquitectura concreta, longitud de contexto ni idiomas soportados. Se trata, por los tags, de un modelo especializado en audio con orientación a tiempo real, no de un LLM de propósito general, por lo que las métricas habituales de benchmarks de texto no aplican directamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio para speech enhancement, base weya-ai/hush) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (procesa señal de voz, independiente del idioma en principio) |
| Licencia | Polyform Small Business 1.0.0 |
| Formato de pesos | no disponible |
| Pipeline declarado | no disponible |
| Acceso | restringido (gated) |
| Modelo base | weya-ai/hush |
| Tamaño del repo | 0.0 GB (dato declarado) |
| Descargas | 95 |
| Likes | 26 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. Por los tags (`audio`, `speech-enhancement`, `voice-isolation`, `real-time`) y por el modelo base weya-ai/hush, cabe inferir que se trata de una red neuronal para procesamiento de audio en el dominio de la forma de onda o del espectrograma, optimizada para baja latencia. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, que por otra parte no son habituales en modelos de mejora de audio.

El modelo es un fine-tune de weya-ai/hush, según los tags `base_model:weya-ai/hush` y `base_model:finetune:weya-ai/hush`. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal, ni detalles sobre la estrategia de entrenamiento (pérdidas, aumentación de datos, tipos de ruido cubiertos).

## Capacidades

- Aislamiento de voz: separación de la señal de voz respecto a ruido de fondo y otras fuentes de audio.
- Mejora de voz (speech enhancement): limpieza y refuerzo de la señal vocal para su uso posterior.
- Orientación a tiempo real: el tag `real-time` indica que el modelo está pensado para procesamiento de baja latencia en streaming.
- Preprocesado para ASR: adecuado como etapa previa a sistemas de reconocimiento automático del habla.
- Procesamiento independiente del idioma: al operar sobre señal acústica, no depende de un vocabulario concreto (no confirmado explícitamente).
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio generativo: no disponible; el modelo es de audio, pero no se documenta generación.

## Casos de uso

- Preprocesado de pipelines ASR: aplicar el modelo antes de un sistema de reconocimiento del habla para reducir la tasa de error en entornos ruidosos (call centers, grabaciones de campo), ya que su objetivo es aislar la voz antes de la transcripción.
- Videollamadas y conferencias: limpiar la señal de micrófono en tiempo real para eliminar ruido ambiental, teclados o ventiladores, aprovechando su orientación a baja latencia.
- Limpieza de datasets de audio: procesar corpus de habla recopilados en condiciones no controladas antes de usarlos para entrenar modelos ASR o TTS.
- Asistentes de voz embebidos: integrar el modelo como etapa de front-end acústico en dispositivos con micrófonos de calidad limitada.
- Producción de podcast y vídeo: aislar la pista de voz del creador para reducir ruido de fondo antes de la mezcla final.
- Atención al cliente grabada: mejorar la inteligibilidad de grabaciones telefónicas para su revisión, análisis de calidad o cumplimiento normativo.
- Investigación en separación de fuentes: servir como baseline de fine-tuning para experimentos de aislamiento de voz sobre weya-ai/hush.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no conocerse el número de parámetros ni el formato de pesos, no es posible estimarla.
- GPU recomendadas: no disponible. Por el tag `real-time`, se espera que el modelo sea ligero, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos de tamaño que permitan determinarlo.
- Opciones de despliegue: no documentadas (no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que además están orientados a LLMs de texto y no a modelos de audio).
- Latencia y throughput: no disponibles, aunque el modelo se comercializa como apto para tiempo real.

## Comparativa con modelos similares

No se dispone de información suficiente sobre parámetros, contexto o rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, otros modelos de speech enhancement o separación de voz). Los datos públicos del modelo se limitan a los tags y a su modelo base weya-ai/hush.

| Modelo | Base | Licencia | Acceso | Datos de rendimiento |
|---|---|---|---|---|
| Trelis/voice-isolator | weya-ai/hush (fine-tune) | Polyform Small Business 1.0.0 | Gated | no disponible |
| weya-ai/hush | modelo base | no disponible | no disponible | no disponible |
| Alternativas de speech enhancement | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la integración en pipelines automatizados.
- Licencia Polyform Small Business 1.0.0: no es una licencia de código abierto; impone restricciones al uso comercial por encima de ciertos umbrales de facturación o tamaño de empresa. Es imprescindible revisar los términos antes de usarlo en producción.
- Falta de documentación técnica: no se publican parámetros, arquitectura, dataset ni evaluación, lo que dificulta estimar calidad y comportamiento en dominios concretos.
- Riesgo de artefactos de audio: los modelos de mejora de voz pueden introducir distorsión, supresión de consonantes o "musical noise" en señales degradadas; no hay datos publicados sobre su robustez.
- Idiomas no documentados: aunque la tarea es acústica, el rendimiento puede variar según el tipo de habla y las condiciones de grabación.
- Sin benchmarks: no es posible comparar su calidad objetiva (PESQ, STOI, SI-SDR) con alternativas.
- Tamaño de repo declarado de 0.0 GB: conviene verificar que los pesos están efectivamente disponibles tras aceptar las condiciones de acceso.
- Alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de que el modelo "invente" contenido de voz al reconstruir señales muy degradadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/voice-isolator
- Modelo base: https://huggingface.co/weya-ai/hush
- Perfil del autor: https://huggingface.co/Trelis
- Licencia Polyform Small Business 1.0.0: https://polyformproject.org/licenses/small-business/1.0.0/
