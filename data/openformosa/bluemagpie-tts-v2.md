# OpenFormosa/BlueMagpie-TTS-v2

## Resumen

BlueMagpie-TTS-v2 es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenFormosa, orientado específicamente al mercado lingüístico de Taiwán. Su rasgo diferencial es la capacidad de generar habla con code-switching nativo entre mandarín taiwanés, hokkien taiwanés (min nan) e inglés, un escenario muy frecuente en la conversación real en Taiwán y que la mayoría de los TTS multilingües genéricos resuelven mal. El modelo emplea una arquitectura de flow matching para la generación acústica, según indican las etiquetas del repositorio.

La versión v2 se publica bajo licencia Apache 2.0, lo que facilita su adopción comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. El repositorio ocupa 2,6 GB e incluye pesos en PyTorch y exportaciones a ONNX, lo que permite despliegue tanto en servidores con GPU como en entornos de inferencia optimizados. El modelo soporta control sobre la síntesis (controllable TTS), lo que en la práctica suele traducirse en ajuste de velocidad, estilo o prosodia.

Por su enfoque lingüístico acotado y su licencia permisiva, resulta relevante para productos de voz dirigidos a usuarios taiwaneses: asistentes, doblaje, accesibilidad o atención al cliente. No obstante, la información pública disponible es escasa (2 descargas, 0 likes en el momento de la consulta) y no se han publicado especificaciones detalladas de arquitectura, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | flow matching (detalle de backbone no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch y ONNX; cuantizaciones específicas no documentadas) |
| Idiomas soportados | zh (mandarín taiwanés), en (inglés), nan (hokkien taiwanés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX |
| Acceso | restringido (gated) |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

Según las etiquetas del repositorio, el modelo se basa en flow matching, una familia de modelos generativos que aprenden un campo de velocidad continuo entre una distribución simple (habitualmente ruido gaussiano) y la distribución objetivo de rasgos acústicos. Este enfoque se ha consolidado en TTS modernos por su calidad de muestreo y su estabilidad frente a modelos de difusión clásicos. No se dispone de información sobre el backbone concreto (transformer, U-Net u otro), el vocoder utilizado ni la representación intermedia (mel, códec neural, etc.).

Tampoco se han publicado datos sobre el volumen de entrenamiento, la composición del corpus, la proporción de cada idioma, ni si se aplicaron etapas de ajuste fino supervisado, RLHF o preferencia humana. La etiqueta "controllable-tts" sugiere mecanismos de control condicional sobre la generación, pero los detalles técnicos no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz en mandarín taiwanés con acento local.
- Síntesis en hokkien taiwanés (min nan).
- Síntesis en inglés.
- Code-switching intra-frase entre mandarín, hokkien e inglés, según la etiqueta del modelo.
- Control de la síntesis (controllable TTS): parámetros de estilo o prosodia, aunque los ejes concretos no están documentados.
- Exportación a ONNX para inferencia optimizada.
- Capacidades de tool calling, agentes, razonamiento o visión: no aplica (modelo TTS).
- Modo thinking, audio de entrada o comprensión del habla: no disponible.

## Casos de uso

- Asistentes de voz para el mercado taiwanés: el modelo puede generar respuestas habladas en mandarín taiwanés y cambiar a hokkien o inglés dentro de la misma frase, algo habitual en la conversación real en Taiwán.
- Doblaje y localización de contenido: útil para doblar vídeos o audiolibros donde los hablantes alternan idiomas, evitando tener que encadenar varios TTS monolingües.
- Atención al cliente telefónica: integrable en flujos IVR que requieran respuestas naturales en hokkien o mandarín taiwanés para usuarios mayores, colectivo con alta preferencia por el hokkien.
- Accesibilidad: lectura en voz alta de textos para personas con discapacidad visual, con pronunciación local y soporte de términos en inglés insertados en el texto.
- Contenido educativo de lenguas minorizadas: generación de material audio para aprendizaje de hokkien taiwanés con pronunciación nativa.
- Prototipado rápido de productos de voz: gracias a la exportación ONNX y a la licencia Apache 2.0, puede desplegarse en entornos de desarrollo sin fricción legal y probarse en pipelines ligeros.
- Generación de avisos públicos o institucionales: mensajes de administraciones taiwanesas que deben emitirse en varios idiomas locales de forma simultánea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 2,6 GB sugiere que los pesos en precisión completa o media caben en GPUs de consumo con 8-12 GB, pero es una estimación orientativa y no confirmada.
- GPU recomendadas: no documentadas. Por tamaño de repositorio, cabría esperar funcionamiento en RTX 3060/4060 o superiores, así como en A100/H100 para despliegues de alta concurrencia, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no confirmado.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables habitualmente a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| BlueMagpie-TTS-v2 | zh (Taiwán), en, nan | flow matching | Apache 2.0 | Gated | Code-switching mandarín/hokkien/inglés |
| Modelos TTS multilingües genéricos (p. ej. familia XTTS) | Decenas de idiomas | no disponible en esta ficha | Varía según versión | Abierto o restringido | Cobertura amplia pero hokkien taiwanés habitualmente ausente o débil |
| TTS comerciales en la nube | Amplia, con voces locales | Propietaria | Propietaria | API | Calidad alta pero sin control sobre pesos ni despliegue local |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a cobertura idiomática, licencia y forma de acceso.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade un paso al despliegue automatizado.
- Información técnica muy escasa: no hay model card detallada, benchmarks ni especificaciones de arquitectura publicadas en la información disponible.
- Cobertura idiomática acotada: fuera de mandarín taiwanés, hokkien e inglés, no se garantiza un comportamiento correcto.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos en textos fuera de dominio o con nombres propios poco frecuentes.
- Sesgos de voz: al entrenarse presumiblemente con un corpus limitado, puede reproducir sesgos de género, edad o acento del conjunto de datos; no documentado.
- Adopción muy baja: 2 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria y mayor riesgo de bugs no detectados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y la procedencia de los datos de entrenamiento, no documentada.
- Sin garantías de producción: no hay información sobre latencia, estabilidad en streaming ni calidad en textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2
- Organización OpenFormosa en Hugging Face: https://huggingface.co/OpenFormosa
- Repositorio de código, paper o demo: no disponible en la información proporcionada.
