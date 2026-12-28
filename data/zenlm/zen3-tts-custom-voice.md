# zenlm/zen3-tts-custom-voice

## Resumen

Zen Custom Voice (repositorio `zenlm/zen3-tts-custom-voice`) es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot, desarrollado por Hanzo AI y Zoo Labs Foundation dentro de la suite Zen LM. Resuelve la generación de voz personalizada a partir de una referencia de audio sin reentrenamiento, un problema recurrente en producción para doblaje, avatares y asistentes conversacionales.

El modelo se distribuye en formato transformers con pesos safetensors (4,5 GB), 1.916.676.352 parámetros totales y una tasa de muestreo de token de audio de 12 Hz, según las etiquetas del repositorio. Soporta inglés y chino, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución adicionales más allá de las del propio licenciamiento.

Es relevante por su carácter abierto y su integración con el ecosistema transformers, lo que facilita desplegarlo con las herramientas estándar. El repositorio se actualizó por última vez el 27 de diciembre de 2026, con un historial que se remonta al 30 de mayo de 2026.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_tts` en el repositorio) |
| Parámetros totales | 1.916.676.352 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. El repositorio incluye la etiqueta `qwen3_tts`, lo que sugiere una base derivada de Qwen3 adaptada a síntesis de voz, pero el autor no publica la arquitectura exacta, el número de capas, la dimensión de los estados ocultos ni la naturaleza del códec de audio. La única referencia técnica concreta es la tasa de 12 Hz, que corresponde a la frecuencia de generación de tokens de audio (codec de baja trama).

Tampoco se han publicado datos de entrenamiento: no consta el número de horas de audio, la composición del dataset, si hubo ajuste por refuerzo (RLHF/DPO) ni los detalles del procedimiento de clonación zero-shot. La model card se limita a describir el producto, el pipeline y los enlaces a la documentación y a los modelos hermanos de la colección Zen TTS (Zen TTS 1.7B, 0.6B y Zen Voice Design).

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en inglés y chino.
- Clonación de voz zero-shot: adaptación a una voz de referencia sin reentrenamiento adicional.
- Generación a 12 Hz de tasa de trama de audio, lo que reduce el coste computacional del decodificador.
- Integración con la librería `transformers` (pipeline `text-to-speech`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del repo).
- Soporte de tool calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible (no aplica a un modelo TTS).
- Visión o audio como entrada además de texto y referencia de voz: no disponible.

## Casos de uso

- Doblaje y locución automatizada en inglés y chino: el modelo puede generar pistas de voz para vídeos con la voz de un hablante de referencia, reduciendo el coste de contratación de actores por idioma.
- Asistentes de voz personalizados: permite clonar la voz del usuario o de una marca concreta para respuestas de un asistente conversacional, sin necesidad de entrenar un modelo nuevo.
- Audiolibros y narración sintética: la clonación zero-shot permite mantener la voz de un narrador a lo largo de un libro completo, con un único audio de referencia.
- Atención al cliente automatizada: la integración con `transformers` y endpoints permite desplegar una voz corporativa coherente en flujos IVR, con bajo coste de mantenimiento.
- Generación de audio para videojuegos y animación: creación rápida de voces de personajes sin grabaciones adicionales, útil en prototipado y localización.
- Accesibilidad y lectura de contenidos: convertir texto en voz para personas con discapacidad visual o para consumo en entornos sin pantalla, en inglés y chino.
- Localización de contenidos: una misma voz clonada puede generar versiones en en y zh de un material, manteniendo consistencia de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, CER, similitud de hablante) ni comparativas cuantitativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los 1.916.676.352 parámetros (aproximadamente 1,9 B) implican, en precisión FP16, unos 3,8 GB solo de pesos; en FP32 serían unos 7,7 GB. El tamaño del repositorio es de 4,5 GB. No se han publicado requisitos oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabe en GPU consumer (RTX 4090, 3090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con 12 GB o más en FP16; no confirmado por el autor.
- Opciones de despliegue: la única vía documentada es `transformers` (pipeline `text-to-speech`) y la compatibilidad con endpoints. No se menciona vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para construir una comparativa rigurosa. Los modelos hermanos de la misma colección son:

| Modelo | Parámetros | Idiomas | Licencia | Enlace |
|---|---|---|---|---|
| Zen Custom Voice (este) | 1.916.676.352 | en, zh | Apache-2.0 | hugface: zenlm/zen3-tts-custom-voice |
| Zen TTS 1.7B | no disponible | no disponible | no disponible | hugface: zenlm/zen-tts-1.7b |
| Zen TTS 0.6B | no disponible | no disponible | no disponible | hugface: zenlm/zen-tts-0.6b |
| Zen Voice Design | no disponible | no disponible | no disponible | hugface: zenlm/zen-voice-design |

Las filas de los modelos hermanos se han completado solo con lo que figura en los enlaces de la model card; el resto de datos no consta en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta sesgos de género, etnia, edad ni de acento.
- Riesgo de alucinación y artefactos acústicos: no disponible; no se publican tasas de error ni evaluaciones de robustez en textos largos o con caracteres especiales.
- Limitaciones de contexto o idioma: solo se soportan inglés y chino; cualquier otro idioma, incluido el castellano, queda fuera de lo declarado por el autor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si hay atribuciones adicionales de terceros.
- Riesgos de clonación de voz: el modelo permite clonar voces a partir de audio de referencia; su uso debe cumplir las normativas de consentimiento y de protección de datos aplicables, y evitar la suplantación de identidad. No se documentan salvaguardas técnicas en la información disponible.
- Caveat de nombre: el slug del repositorio en la model card (`zenlm/zen-custom-voice`) no coincide con el ID del Hub (`zenlm/zen3-tts-custom-voice`); hay que verificar cuál es el identificador vigente antes de integrarlo en pipelines.
- Despliegue: no hay documentación de cuantizaciones ni de motores de inferencia optimizados publicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-tts-custom-voice
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
