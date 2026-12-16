# theoracleguy/chatterbox-multilingual-v3

## Resumen

Chatterbox Multilingual V3 es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Resemble AI, distribuido en este repositorio como una conversión a Apple MLX realizada por el usuario theoracleguy para ejecución local en Macs con Apple Silicon. El modelo resuelve la generación de voz expresiva multilingüe con clonación de voz zero-shot y clonación de voz entre idiomas, es decir, sintetizar habla en un idioma distinto al de la grabación de referencia preservando las características del hablante.

La versión V3 mejora la similitud con el hablante, la estabilidad de la síntesis y la naturalidad conversacional respecto a checkpoints multilingües anteriores. Soporta 23 idiomas, incluyendo español, y ofrece control de emoción mediante parámetros de exageración y CFG, además de clonación de voz basada en audio de referencia. Su relevancia actual radica en que permite generar voz de calidad profesional de forma completamente offline y privada, sin depender de servicios en la nube como ElevenLabs.

El modelo cuenta con aproximadamente 677,7 millones de parámetros en pesos safetensors, un tamaño de repositorio de 2,7 GB y licencia MIT, lo que facilita su uso comercial y su integración en aplicaciones de escritorio y pipelines de audio locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de Resemble AI; no se detalla en la información proporcionada) |
| Parámetros totales | 677.696.431 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 2,7 GB) |
| Idiomas soportados | 23: ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (conversión MLX) |
| Librería | mlx-audio |
| Modelo base | ResembleAI/chatterbox |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de backbone, mecanismo de atención, códec de audio ni diseño del encoder de referencia para clonación de voz). Se trata de un modelo de síntesis de voz de Resemble AI convertido a MLX, la librería de cómputo de Apple para Apple Silicon, lo que implica un formato de pesos optimizado para ejecución en GPU integrada de Macs (M1, M2, M3, M4 y variantes Pro/Max/Ultra).

Tampoco se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que la versión V3 incorpora mejoras en similitud de hablante, estabilidad y entrega conversacional respecto a checkpoints multilingües previos, y que el modelo soporta control de emoción mediante parámetros de exageración y CFG, así como clonación de voz zero-shot y clonación entre idiomas.

## Capacidades

- Síntesis de voz (text-to-speech) expresiva en 23 idiomas, incluido español.
- Clonación de voz zero-shot a partir de grabaciones de referencia autorizadas.
- Clonación de voz entre idiomas: generar habla en un idioma distinto al de la referencia preservando las características del hablante.
- Control de emoción mediante parámetros de exageración (emotion exaggeration).
- Control de estilo de entrega mediante parámetros CFG y de exageración.
- Generación de voz offline y local, sin dependencia de servicios en la nube.
- Adecuado para narración, voiceover, audiolibros, pódcasts, diálogos multi-hablante y doblaje basado en subtítulos.
- Optimización para Apple Silicon mediante MLX.
- No se dispone de información sobre soporte de tool calling, agentes o razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración de formato largo: el modelo convierte libros y guiones extensos en audio narrado con voces reutilizables generadas a partir de grabaciones de referencia, manteniendo coherencia de timbre a lo largo de capítulos gracias a la clonación zero-shot.
- Voiceover profesional para vídeo y presentaciones: permite generar locuciones expresivas en 23 idiomas con control de emoción, útil para creadores que necesitan varias versiones idiomáticas de un mismo guion sin regrabar.
- Doblaje multilingüe basado en subtítulos: la clonación entre idiomas permite conservar las características del hablante original al generar la versión doblada en otro idioma, integrándose en flujos de localización de contenido.
- Pódcasts e interviews multi-hablante: combinando varias voces clonadas se pueden generar diálogos y conversaciones con distintos personajes, con control de estilo para diferenciar registros.
- Atención al cliente y avisos automatizados en local: al ejecutarse offline en Apple Silicon, permite generar mensajes de voz personalizados sin enviar textos ni grabaciones a servicios externos, lo que reduce riesgos de privacidad.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o correos en audio para usuarios con discapacidad visual o para consumo en movilidad, con la ventaja de funcionar sin conexión.
- Prototipado de asistentes de voz: los desarrolladores pueden integrar el modelo vía mlx-audio para generar respuestas habladas en aplicaciones de escritorio macOS con latencia local y sin coste por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,7 GB en safetensors, por lo que se requiere memoria unificada suficiente para cargar los pesos (aproximadamente 3 GB o más, más buffers de inferencia).
- GPU recomendadas: optimizado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se indica soporte para GPUs NVIDIA (A100, H100, RTX 4090) en esta conversión concreta.
- Cabe en consumer GPU: sí, en Macs con Apple Silicon; el modelo es lo bastante pequeño (677,7 M de parámetros) para ejecutarse en equipos de consumo con memoria unificada de 8 GB o superior, aunque no se detallan requisitos mínimos exactos.
- Opciones de despliegue: mlx-audio (librería indicada), y la aplicación de escritorio OpenVox AI para Mac y Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la model card menciona que OpenVox ofrece una alternativa local a plataformas en la nube como ElevenLabs, pero no aporta métricas comparativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chatterbox Multilingual V3 (MLX) | 677,7 M | No disponible | MIT | Hugging Face (este repo) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo; al ser un modelo TTS, existe riesgo de que las voces clonadas reproduzcan sesgos de acento, género o estilo presentes en las grabaciones de referencia.
- Riesgo de alucinación en el sentido de artefactos de audio, pronunciación incorrecta o inestabilidad en textos largos; la model card indica mejoras de estabilidad en V3, pero no cuantifica la tasa de error.
- Limitaciones de contexto e idioma: se soportan 23 idiomas, pero no se especifica la calidad relativa por idioma ni la longitud máxima de texto por generación.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero la clonación de voz exige disponer de grabaciones de referencia autorizadas; la model card incide en usar "authorized reference recordings".
- Caveat para producción: esta es una conversión MLX orientada a Apple Silicon; para despliegue en servidores Linux con GPU NVIDIA sería necesario usar el modelo base ResembleAI/chatterbox u otra conversión.
- El repositorio tiene pocas descargas (349) y 0 likes en el momento de la consulta, lo que sugiere una adopción limitada y menor validación comunitaria frente al modelo base.
- No se proporcionan datos de latencia, throughput ni requisitos mínimos exactos de memoria, lo que dificulta dimensionar infraestructura sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/chatterbox-multilingual-v3
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- OpenVox AI (web oficial): https://openvoxai.com/
- OpenVox para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox para Windows: https://openvoxai.com/offline-tts-for-windows
- Guía del modelo Chatterbox: https://openvoxai.com/models/chatterbox-multilingual
- Guía de clonación de voz: https://openvoxai.com/blog/best-voice-cloning-results-open-source-models
- Catálogo de modelos: https://openvoxai.com/models
- Precios de OpenVox: https://openvoxai.com/pricing
- Licencia MIT: https://opensource.org/licenses/MIT
- MLX (Apple): https://github.com/ml-explore/mlx
