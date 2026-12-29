# neuphonic/neutts-mini-1

## Resumen

NeuTTS Mini 1 es un modelo de síntesis de voz (text-to-speech) multimodal y multilingüe desarrollado por Neuphonic, orientado a la clonación de voz directamente en dispositivo. El modelo se distribuye con pesos en formato GGUF, ocupa 0,4 GB en el repositorio de Hugging Face y suma 37.043.409 parámetros, lo que lo sitúa en la categoría de TTS compacto ejecutable en hardware de consumo. Ha sido entrenado para ser ligero y local-first, en línea con la orientación "on-device" que aparece en sus etiquetas, y soporta nueve idiomas: inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés.

Su relevancia ahora radica en la combinación de tres factores poco frecuentes en TTS open source de 37 millones de parámetros: clonación de voz multilingüe, formato GGUF listo para inferencia local y una ventana de adopción amplia (14.764 descargas y 686 likes en solo dos semanas desde su publicación el 15 de diciembre de 2026). El modelo se publica bajo la licencia específica neutts-open-license-1.1 y requiere aceptar condiciones en el Hub (acceso restringido, "gated"), un punto que los equipos de producción deben revisar antes de integrarlo.

La ficha que sigue resume las especificaciones, arquitectura, capacidades, casos de uso, requisitos de hardware, comparativa y limitaciones del modelo, indicando explícitamente como "no disponible" cualquier dato no recogido en la información de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech, formato GGUF) |
| Parametros totales | 37.043.409 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; niveles concretos no especificados) |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh, ja (9 idiomas) |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF (repositorio de 0,4 GB) |
| Pipeline | text-to-speech |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada: no se indica si es un modelo basado en transformer autorregresivo, un modelo acústico con vocoder asociado, un diseño híbrido o una arquitectura de codec neuronal. Lo que sí consta es que el modelo está distribuido en formato GGUF, un formato pensado para inferencia eficiente en CPU y GPU con cuantizaciones de bajo número de bits, y que su huella de parámetros (37.043.409) y el tamaño del repositorio (0,4 GB) apuntan a un diseño compacto para ejecución local.

Tampoco se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta "voice-cloning" confirma que el modelo implementa clonación de voz, y la etiqueta "multilingual" confirma soporte para los nueve idiomas listados, pero los mecanismos internos (embedding de hablante, adaptación zero-shot, etc.) no están documentados en el material disponible.

## Capacidades

- Generación de voz a partir de texto en nueve idiomas: inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés.
- Clonación de voz (voice-cloning), según las etiquetas del modelo.
- Ejecución local y on-device, coherente con la etiqueta "on-device" y el formato GGUF.
- Distribución optimizada para inferencia ligera, con un paquete de 0,4 GB.
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de síntesis de voz, no de razonamiento).
- Capacidades multilingües: sí, nueve idiomas.
- Capacidades especiales (modo de razonamiento, visión, audio generativo adicional): no disponible.

## Casos de uso

- Asistentes de voz locales en aplicaciones de escritorio: al estar empaquetado en GGUF con 37 millones de parámetros, el modelo puede ejecutarse en el equipo del usuario sin enviar texto a la nube, lo que reduce latencia y riesgos de privacidad en asistentes personales.
- Lectura en voz alta de documentos y artículos en nueve idiomas: útil para herramientas de accesibilidad que deben narrar contenido en inglés, español, francés, alemán, italiano, portugués, coreano, chino o japonés con una única integración.
- Aplicaciones educativas y de aprendizaje de idiomas: la clonación de voz permite generar pronunciaciones con la voz del propio usuario o de un docente de referencia para ejercicios de práctica.
- Prototipado de interfaces conversacionales: el tamaño reducido (0,4 GB) facilita incluir TTS en demos y entornos de desarrollo sin infraestructura GPU dedicada.
- Generación de narraciones para vídeos cortos y contenidos en redes: la clonación de voz multilingüe permite producir pistas de audio en varios idiomas sin contratar voces adicionales.
- Integración en dispositivos embebidos y aplicaciones móviles: la orientación on-device y el formato GGUF son adecuados para dispositivos con memoria limitada donde un TTS de mayor tamaño no cabría.
- Sistemas de atención telefónica o kioscos interactivos: el modelo puede servir como capa de síntesis de voz en flujos de IVR multilingües, siempre que la licencia y el acceso restringido lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 37.043.409 parámetros y un repositorio GGUF de 0,4 GB, el modelo está diseñado para ocupar muy poca memoria, pero no se especifican cifras por cuantización.
- GPU recomendadas: no disponible. Por tamaño, es esperable que funcione en GPUs de consumo, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la documentación, aunque el formato GGUF y el tamaño del repositorio (0,4 GB) son compatibles con hardware de consumo.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y con entornos que consumen GGUF; no se mencionan vLLM, TGI, Ollama ni otros en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone, en la información proporcionada, de datos de modelos comparables de la misma categoría (TTS con clonación de voz en formato GGUF y tamaño similar) para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuTTS Mini 1 (neuphonic) | 37.043.409 | no disponible | 9 | neutts-open-license-1.1 | Gated en Hugging Face |
| Alternativas de TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el modelo es "gated" en Hugging Face y obliga a aceptar condiciones antes de la descarga, lo que puede bloquear pipelines automatizados de integración continua.
- Licencia específica: se distribuye bajo neutts-open-license-1.1, no bajo una licencia open source estándar (Apache, MIT, etc.); conviene revisar los términos de uso comercial antes de desplegarlo en producción.
- Clonación de voz: la capacidad de clonar voces implica riesgos de suplantación y uso indebido; cualquier despliegue debe incorporar controles de consentimiento y detección de abuso.
- Riesgo de alucinación acústica o artefactos: no se documentan métricas de calidad (MOS, WER) en la información disponible, por lo que no puede garantizarse la fidelidad de la síntesis.
- Cobertura lingüística: los nueve idiomas listados son los declarados, pero no se especifica el nivel de calidad por idioma ni si todos tienen el mismo soporte de clonación.
- Ausencia de benchmarks: no hay datos públicos de evaluación en la información disponible, lo que impide comparar objetivamente su rendimiento con alternativas.
- Capacidades de razonamiento y tool calling no aplicables: es un modelo de síntesis de voz, no un modelo de lenguaje general; no debe usarse para tareas de razonamiento, código o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neuphonic/neutts-mini-1
- Otros enlaces (papers, blogs, repositorios, demos): no disponible en la información proporcionada.
