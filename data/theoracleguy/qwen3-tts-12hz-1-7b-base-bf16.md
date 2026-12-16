# theoracleguy/Qwen3-TTS-12Hz-1.7B-Base-bf16

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-bf16 es una conversión a formato MLX en precisión BFloat16 (sin cuantizar) del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y publicado en este repositorio por el usuario theoracleguy. Se trata de un modelo de text-to-speech (TTS) orientado a la clonación de voz zero-shot a partir de referencias de audio de tan solo unos tres segundos, con soporte para diez idiomas y clonación de voz entre idiomas.

El checkpoint tiene 1.928.677.440 parámetros (aproximadamente 1,7B) y un tamaño de repositorio de 4,5 GB en safetensors. La conversión se realizó con mlx-audio 0.3.0 y está optimizada para Apple Silicon (macOS), lo que permite inferencia local y offline sin depender de servicios en la nube. Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) a plataformas comerciales de generación de voz, con privacidad de los datos y control sobre el flujo de audio.

La nomenclatura "12Hz" hace referencia a la tasa de tokens de audio del modelo (12 tokens por segundo), un detalle técnico relevante para estimar latencia y longitud de secuencia en la generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz basado en tokens de audio a 12 Hz; detalles internos no especificados en la información disponible) |
| Parámetros totales | 1.928.677.440 (aproximadamente 1,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (bfloat16) sin cuantizar; el repositorio solo publica la versión BF16 |
| Idiomas soportados | 10: chino (zh), inglés (en), japonés (ja), coreano (ko), alemán (de), francés (fr), ruso (ru), portugués (pt), español (es), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bf16) |
| Librería | mlx-audio |
| Pipeline | text-to-speech |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Tamaño del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, componentes de códec de audio, etc.). Se sabe que el modelo opera con una tasa de tokens de audio de 12 Hz, lo que implica que cada segundo de audio se representa con 12 tokens, un diseño orientado a reducir la longitud de secuencia y facilitar la generación de audio de forma eficiente.

El checkpoint es la variante "Base" del modelo Qwen3-TTS de 1,7B, especializada en clonación de voz basada en referencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las capacidades funcionales descritas (clonación zero-shot, clonación entre idiomas, generación expresiva y streaming). El repositorio es una conversión de formato (de los pesos originales de Qwen a MLX bf16) realizada con mlx-audio 0.3.0, no un entrenamiento nuevo.

## Capacidades

- Generación de voz (text-to-speech) de alta fidelidad a partir de texto.
- Clonación de voz zero-shot a partir de muestras de referencia de aproximadamente tres segundos.
- Clonación de voz entre idiomas: generar voz en un idioma distinto al de la referencia preservando las características del hablante.
- Soporte multilingüe en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Síntesis expresiva con ritmo, entonación y entrega conversacional naturales.
- Generación de audio en streaming (etiqueta "streaming-tts").
- Capacidad de narración para voz en off, audiolibros y diálogos multihablante.
- Inferencia local y offline (sin envío de datos a la nube en el núcleo de la inferencia).
- Integración con mlx-audio y con la aplicación de escritorio OpenVox AI (Mac y Windows).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración de documentos largos: el modelo convierte libros, documentos y guiones extensos en audio narrado con voz consistente, usando una referencia de voz clonada de pocos segundos para mantener la identidad del narrador a lo largo del texto.
- Doblaje multilingüe: gracias a la clonación de voz entre idiomas, se puede generar una pista de voz en español, francés o alemán preservando las características del hablante original, lo que resulta útil en flujos de localización basados en subtítulos.
- Voz en off para vídeo y presentaciones: generación de narración profesional para vídeos de YouTube, documentales, contenido educativo y presentaciones, con control de la voz mediante referencias autorizadas.
- Producción de pódcasts y diálogos multihablante: creación de conversaciones entre varios personajes o entrevistas sintéticas combinando distintas voces clonadas, con entrega conversacional natural.
- Asistentes de voz locales y privados: integración en aplicaciones de escritorio en Apple Silicon que requieren síntesis de voz sin conexión, manteniendo los guiones y las grabaciones de referencia en el dispositivo.
- Accesibilidad y lectura de contenido: conversión de texto a voz para personas con discapacidad visual o para lectura de artículos y correos, con voces personalizadas y soporte en diez idiomas.
- Generación de voces sintéticas reutilizables: creación de una biblioteca de voces propias a partir de grabaciones cortas autorizadas para reutilizarlas en distintos proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 4,5 GB en bf16 sin cuantizar; se requiere memoria unificada o VRAM suficiente para cargar los pesos en bf16 (del orden de 4-5 GB) más el overhead de inferencia y el códec de audio.
- GPU recomendadas: no se especifican GPU concretas en la información disponible; el modelo está optimizado para Apple Silicon (MLX) en macOS.
- ¿Cabe en GPU de consumo? No se indica explícitamente; por tamaño (1,7B en bf16) es plausible en GPUs de consumo con suficiente memoria, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: mlx-audio (librería principal), aplicación OpenVox AI (Mac y Windows). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de benchmarks ni comparativas directas con otros modelos TTS en la información disponible. Como referencia estructural, el modelo compite en la categoría de TTS open source con clonación de voz zero-shot y soporte multilingüe, pero no se dispone de cifras comparativas verificables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-bf16 (este) | ~1,7B (1.928.677.440) | no disponible | Apache 2.0 | Hugging Face (MLX bf16) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (original) | ~1,7B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis de voz puede producir artefactos, prosodia incorrecta o pronunciación errónea en textos fuera de dominio; no hay datos de evaluación al respecto.
- Limitaciones de contexto e idioma: se soportan 10 idiomas, pero no se especifican límites de longitud de texto de entrada ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la clonación de voz plantea requisitos éticos y legales sobre el consentimiento de la persona cuya voz se clona; la model card insiste en el uso de grabaciones de referencia "autorizadas".
- El repositorio es una conversión de terceros (theoracleguy) del modelo original de Qwen; conviene verificar la fidelidad de la conversión frente al checkpoint oficial.
- La model card incluye contenido promocional de OpenVox AI; parte de las capacidades descritas (interfaz gráfica, biblioteca de voces, diseño de voz) pertenecen a esa aplicación y no al modelo en sí.
- Optimizado para Apple Silicon/MLX; en otras plataformas puede requerir conversión adicional.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theoracleguy/Qwen3-TTS-12Hz-1.7B-Base-bf16
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- OpenVox AI (sitio oficial): https://openvoxai.com/
- OpenVox AI para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox AI para Windows: https://openvoxai.com/offline-tts-for-windows
- Guía de Qwen3-TTS en OpenVox: https://openvoxai.com/models/qwen3-tts
- Modelos locales de voz: https://openvoxai.com/models
- Precios de OpenVox: https://openvoxai.com/pricing
- Documentación de OpenVox: https://openvoxai.com/support
- MLX (repositorio): https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia arXiv citada en los tags: arxiv:2601.15621
