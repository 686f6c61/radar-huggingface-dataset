# zenlm/zen3-tts

## Resumen
Zen3 TTS (identificador de repositorio `zenlm/zen3-tts`, con el slug histórico `zenlm/zen-tts-1.7b` mantenido por compatibilidad) es un modelo de síntesis de voz (text-to-speech) multilingüe de código abierto con 1.928.677.440 parámetros, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y la Zoo Labs Foundation (`501(c)(3)`) dentro de la suite de especialistas de Zen LM. Resuelve la generación de audio hablado a partir de texto en inglés y chino, incluyendo clonación de voz y diseño de voz como líneas de producto asociadas de la colección Zen TTS.

El modelo se distribuye en formato `safetensors` con biblioteca `transformers` y pipeline `text-to-speech`, bajo licencia Apache-2.0. Su relevancia actual residía en ofrecer una alternativa abierta y de peso contenido (repo de 4,5 GB) para pipelines de narración, doblaje y agentes conversacionales con requisitos de despliegue autoalojado, sin depender de APIs propietarias de TTS.

El README apenas documenta la arquitectura interna ni datos de entrenamiento, por lo que la mayoría de especificaciones técnicas se declaran como "no disponible" a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_tts` en metadatos; pipeline `text-to-speech`) |
| Parametros totales | 1.928.677.440 (~1,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `en` (inglés), `zh` (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna. Los metadatos del Hub incluyen la etiqueta `qwen3_tts` y el tag `12hz`, lo que sugiere una base derivada de la familia Qwen3 TTS con representación de audio a 12 Hz, pero no se publica descripción del codificador de texto, del decoder de audio ni del mecanismo de voz. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

El README menciona únicamente la existencia de modelos relacionados dentro de la misma colección (Zen TTS 0.6B, Zen Custom Voice y Zen Voice Design), así como la capacidad de clonación de voz (`voice-cloning`) como tag, sin detallar el método empleado. Cualquier afirmación sobre innovaciones técnicas concretas quedaría fuera de lo respaldado por la documentación disponible.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de texto plano.
- Clonación de voz, según la etiqueta `voice-cloning` del repositorio (sin documentación sobre el formato de las muestras de referencia).
- Soporte multilingüe limitado a inglés y chino.
- Integración con el ecosistema `transformers` mediante pipeline `text-to-speech`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni visión.
- No se documenta un modo de "thinking" ni etiquetas think.

## Casos de uso
- Narración de artículos y boletines: el modelo puede sintetizar texto en inglés o chino para generar audios de contenido editorial, integrándose en un pipeline con `transformers` y los pesos en `safetensors`.
- Atención al cliente con voces personalizadas: la capacidad de clonación de voz permite generar respuestas habladas con una identidad vocal consistente para agentes conversacionales, aunque no hay especificaciones de latencia.
- Doblaje de vídeo en inglés y chino: dado el soporte de ambos idiomas, puede emplearse para generar pistas de voz dobladas a partir de guiones traducidos.
- Asistentes de voz autoalojados: al distribuirse con licencia Apache-2.0 y pesos en formato abierto, encaja en despliegues on-premise donde no se puede depender de APIs externas de TTS.
- Generación de audiolibros: el tamaño de ~1,9B de parámetros permite procesar capítulos completos con un único modelo, si bien no se documenta la ventana de contexto ni la longitud máxima de audio por llamada.
- Prototipado de interfaces accesibles: desarrolladores que necesitan lectura de pantalla o avisos hablados pueden desplegar el modelo con el pipeline estándar de `transformers` sin coste de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con ~1,93B de parámetros, en precisión completa (fp32) se requerirían del orden de 7,7 GB solo de pesos; en fp16/bf16 en torno a 3,9 GB; en cuantizaciones de 8 bits ~2 GB y de 4 bits ~1 GB. Estos cálculos son estimaciones basadas en el tamaño de parámetros, no en datos publicados por el autor.
- GPU recomendadas: no disponible en la documentación oficial. Por tamaño de parámetro cabe razonablemente en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) en fp16 o cuantizado.
- Compatibilidad con consumer GPU: probable en la mayoría de GPUs modernas con al menos 6-8 GB de VRAM si se usa fp16 o cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: la model card únicamente indica `transformers` como librería y descarga con `hf download`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (este último no es aplicable típicamente a modelos TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zen3 TTS (zenlm/zen3-tts) | 1,93B | no disponible | en, zh | Apache-2.0 | Pipeline audio/TTS, pesos safetensors |
| Zen TTS 0.6B (zenlm/zen-tts-0.6b) | ~0,6B (según nombre) | no disponible | no disponible | Apache-2.0 (según colección) | Variante más ligera de la misma familia |
| Zen Custom Voice | no disponible | no disponible | no disponible | Apache-2.0 (según colección) | Producto de la misma colección |
| Zen Voice Design | no disponible | no disponible | no disponible | Apache-2.0 (según colección) | Producto de la misma colección |

No se dispone de datos públicos en la información proporcionada sobre alternativas de otras familias (XTTS, F5-TTS, CosyVoice u otras) que permitan una comparación numérica fiable.

## Limitaciones y advertencias
- Solo se declara soporte para inglés y chino; otros idiomas no están cubiertos según la documentación.
- La model card no publica información sobre sesgos, calidad en voces concretas, manejo de emociones ni robustez ante entradas anómalas.
- Riesgo de alucinación en la síntesis: no hay métricas públicas sobre inteligibilidad, naturalidad o tasa de errores.
- La clonación de voz requiere consideraciones éticas y legales: el usuario debe obtener consentimiento del hablante referenciado; el README no incluye cláusulas específicas sobre uso responsable.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` por si hay notificaciones adicionales.
- No se documentan requisitos mínimos de audio de referencia para clonación ni límites de longitud de texto por inferencia.
- El identificador del repositorio aparece como `zenlm/zen3-tts` en el Hub pero el slug original era `zenlm/zen-tts-1.7b`; pueden aparecer inconsistencias en scripts de descarga heredados.
- Popularidad muy baja (74 descargas, 0 likes en el momento de la consulta) y ausencia de benchmarks publicados, lo que reduce la confianza para despliegues en producción sin evaluación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-tts
- Slug histórico: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen 3 TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Custom Voice: https://huggingface.co/zenlm/zen-custom-voice
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
