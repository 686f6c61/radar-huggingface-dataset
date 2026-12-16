# Wolf3119/VibeVoice-7B-New

## Resumen

VibeVoice-7B-New es un modelo de síntesis de voz (text-to-speech) de código abierto diseñado para generar audio conversacional expresivo y de larga duración, como podcasts, a partir de texto. Desarrollado originalmente por Microsoft (el repositorio de esta ficha es un reupload de la comunidad bajo el identificador Wolf3119/VibeVoice-7B-New), el modelo aborda problemas clásicos de los sistemas TTS tradicionales: escalabilidad en secuencias largas, consistencia de hablante y turnos de conversación naturales.

La arquitectura combina un LLM base (Qwen2.5 en esta versión) con tokenizadores de voz continuos (acústico y semántico) que operan a una tasa de frames ultra baja de 7,5 Hz, y una cabeza de difusión que genera los detalles acústicos de alta fidelidad. El modelo puede sintetizar hasta 90 minutos de audio con hasta 4 hablantes distintos, superando el límite típico de 1-2 hablantes de modelos anteriores.

Con 9.343.355.361 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 18,7 GB, se posiciona como un modelo grande orientado a investigación en generación de diálogo de audio realista. Su relevancia actual radica en que ofrece una alternativa abierta (licencia MIT) a sistemas propietarios de TTS conversacional multi-hablante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (LLM Qwen2.5) + tokenizadores acústico y semántico + cabeza de difusión |
| Parámetros totales | 9.343.355.361 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado con currículum hasta 32K) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

VibeVoice es un framework híbrido que integra un LLM Transformer (Qwen2.5 en esta release) con dos tokenizadores de voz continuos y una cabeza de difusión. El tokenizador acústico se basa en una variante de σ-VAE (propuesta en LatentLM), con estructura encoder-decoder simétrica en espejo de 7 etapas de bloques Transformer modificados, logrando un downsampling de 3200x desde audio de 24 kHz; sus componentes encoder y decoder tienen ~340M parámetros cada uno. El tokenizador semántico replica la arquitectura del acústico (sin componentes VAE) y se entrenó con una tarea proxy de ASR.

La cabeza de difusión es un módulo ligero (4 capas, ~600M parámetros) condicionado por los estados ocultos del LLM, que predice las características acústicas del VAE mediante un proceso DDPM (Denoising Diffusion Probabilistic Models). En inferencia utiliza Classifier-Free Guidance (CFG) y DPM-Solver (y variantes). El entrenamiento se realizó en dos fases: primero se preentrenaron por separado los tokenizadores acústico y semántico; después, con los tokenizadores congelados, se entrenaron únicamente el LLM y la cabeza de difusión usando una estrategia de currículum de longitud de secuencia (4K → 16K → 32K). El modelo sintetiza hasta 90 minutos de audio con hasta 4 hablantes distintos.

## Capacidades

- Generación de voz expresiva a partir de texto (text-to-speech) con fidelidad acústica alta.
- Síntesis de audio conversacional multi-hablante (hasta 4 hablantes distintos).
- Generación de audio de larga duración: hasta 90 minutos en el modelo VibeVoice-1.5B según la tabla del autor (el modelo Large indica ~45 minutos).
- Soporte de diálogo con turnos de conversación naturales (turn-taking).
- Idiomas: inglés y chino únicamente.
- Enfoque específico en podcasts y contenido conversacional.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un asistente general).
- No genera audio no verbal: sin música, sin efectos de sonido, sin ambiente de fondo.
- No modela explícitamente habla solapada (overlapping speech).

## Casos de uso

- Producción de podcasts automatizados: el modelo puede generar episodios completos de hasta 90 minutos con hasta 4 voces distintas a partir de un guion, manteniendo consistencia de hablante a lo largo de toda la pieza gracias a su contexto de 32K tokens.
- Audiolibros y narración larga: síntesis de capítulos extensos con una o varias voces, aprovechando la ventana de contexto para mantener coherencia prosódica y de identidad vocal.
- Prototipado de contenido educativo en audio: generación de lecciones o cursos en formato conversacional entre dos o más "instructores" sintéticos para plataformas de e-learning.
- Investigación en síntesis de voz: base para experimentos académicos sobre TTS multi-hablante, tokenización de audio a baja tasa de frames y decodificación por difusión.
- Generación de diálogos para videojuegos o animación (fase de preproducción): creación rápida de borradores de voz para personajes antes de la grabación con actores reales.
- Accesibilidad y lectura de documentos: conversión de textos largos en inglés o chino a audio inteligible para usuarios con discapacidad visual, siempre que el contenido no requiera síntesis en otros idiomas.
- Doblaje exploratorio de contenido en inglés/chino: generación de pistas de voz para vídeos o presentaciones en esos dos idiomas, con la advertencia de que no está licenciado para usos de impersonación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~9,3B parámetros en precisión completa (fp16/bf16) requiere del orden de 18-20 GB de VRAM solo para pesos, más el overhead de la cabeza de difusión y los tokenizadores.
- GPU recomendadas: no disponibles explícitamente. Por tamaño, serían necesarias GPU de gama alta (A100, H100, o RTX 4090/5090 en cuantización).
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles en la información. El repositorio apunta al README de GitHub de microsoft/VibeVoice para instrucciones de instalación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Duración máx. audio | Hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VibeVoice-7B-New (esta ficha) | ~9,34B | 32K | ~45 min (Large) | Hasta 4 | MIT | Hugging Face (reupload comunidad) |
| VibeVoice-1.5B | No disponible | 64K | ~90 min | Hasta 4 | MIT | Hugging Face (microsoft/VibeVoice-1.5B) |
| VibeVoice-0.5B-Streaming | No disponible | No disponible | No disponible | No disponible | MIT | "On the way" (no publicado) |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo hereda los sesgos, errores u omisiones de su modelo base (Qwen2.5).
- Riesgo de alucinación y deepfakes: la voz sintética de alta calidad puede emplearse para impersonación, fraude o desinformación. El autor recomienda verificar la fiabilidad de las transcripciones y divulgar el uso de IA al compartir contenido generado.
- Limitaciones de idioma: entrenado solo en inglés y chino; las salidas en otros idiomas no están soportadas y pueden resultar ininteligibles u ofensivas.
- Limitaciones de audio: solo genera voz; no produce música, efectos de sonido ni ambiente de fondo. No modela habla solapada.
- Restricciones de licencia: licencia MIT, pero el autor indica explícitamente que el release está limitado a uso de investigación y no está destinado ni licenciado para impersonación de voz sin consentimiento grabado, desinformación, conversión de voz en tiempo real, idiomas no soportados ni generación de audio no verbal. El texto de recomendaciones del autor se corta en "We do not recommend using VibeVoice in commercia..." (incompleto en la model card), por lo que la postura sobre uso comercial no queda cerrada en el texto disponible.
- Caveat de producción: el modelo está orientado a investigación; no se recomienda su uso en producción comercial según la sección de recomendaciones (texto truncado en la fuente).
- Este repositorio concreto (Wolf3119/VibeVoice-7B-New) es un reupload de la comunidad con 0 descargas y 0 likes; para uso serio conviene acudir a los repositorios oficiales de microsoft/VibeVoice.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Wolf3119/VibeVoice-7B-New
- Hugging Face (reupload original citado): https://huggingface.co/aoi-ot
- Repositorio comunidad: https://github.com/vibevoice-community/VibeVoice
- Informe técnico: https://arxiv.org/abs/2508.19205
- Paper LatentLM (tokenizador acústico): https://arxiv.org/pdf/2412.08635
- Página del proyecto: https://microsoft.github.io/VibeVoice
- Código oficial: https://github.com/microsoft/VibeVoice
- Modelo VibeVoice-1.5B: https://huggingface.co/microsoft/VibeVoice-1.5B
