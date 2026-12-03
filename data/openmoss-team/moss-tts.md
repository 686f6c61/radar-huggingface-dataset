# OpenMOSS-Team/MOSS-TTS

## Resumen

MOSS-TTS es el modelo insignia de la familia MOSS-TTS, desarrollada por MOSS AI y OpenMOSS para generación de voz de alta fidelidad. Se trata de un modelo de text-to-speech de 8.490 millones de parámetros (8B) construido sobre la arquitectura propietaria `MossTTSDelay`, que combina un transformer autorregresivo con predicción paralela multi-cabeza de tokens RVQ (Residual Vector Quantization) mediante un esquema de planificación por retardos (delay-pattern scheduling). El modelo resuelve el problema de sintetizar voz natural, expresiva y estable en producciones largas, manteniendo coherencia de hablante y precisión fonética en 21 idiomas.

Su relevancia actual radica en tres factores: licencia Apache 2.0 plenamente permisiva para uso comercial, soporte de clonación de voz zero-shot de alta calidad y control granular sobre pinyin, fonemas y duración. Además, forma parte de un ecosistema de cinco modelos especializados (TTS, TTSD para diálogo, VoiceGenerator, TTS-Realtime y SoundEffect) que pueden encadenarse en pipelines de producción completos, desde la generación de voz hasta agentes conversacionales de baja latencia con un TTFB de 180 ms.

El modelo está publicado en Hugging Face con pesos en safetensors (17 GB de repositorio) y código personalizado (`custom_code`), lo que implica que requiere cargar código del repositorio para la inferencia. Con 4.186 descargas y 444 likes en el momento de la consulta, se posiciona como una alternativa open source de referencia frente a soluciones cerradas de síntesis de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `MossTTSDelay`: transformer autorregresivo con predicción paralela multi-cabeza de RVQ y planificación por delay-pattern |
| Parámetros totales | 8.489.841.664 (≈8,49B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | zh, en, de, es, fr, ja, it, he, ko, ru, fa, ar, pl, pt, cs, da, sv, hu, el, tr (21 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 17,0 GB |
| Fecha de creación | 2026-02-06 |
| Última actualización | 2026-11-28 |

## Arquitectura y entrenamiento

MOSS-TTS se basa en `MossTTSDelay`, una arquitectura diseñada para priorizar estabilidad en contextos largos, velocidad de inferencia y madurez para producción. El mecanismo central es la predicción paralela multi-cabeza de tokens RVQ con planificación por retardos: en lugar de predecir secuencialmente cada código del códec de audio, el modelo emite simultáneamente varias cabezas cuyos tokens se desplazan temporalmente según un patrón de delay predefinido. Esto permite generar audio de alta calidad con un número reducido de pasos autorregresivos, mejorando el throughput sin sacrificar fidelidad.

La familia incluye otras dos arquitecturas complementarias bajo el mismo marco de entrenamiento y evaluación: `MossTTSLocal`, que emplea bloques RVQ sincronizados en tiempo con un depth transformer para sistemas orientados a streaming, y `MossTTSRealtime`, que modela contexto multi-turno (texto previo y acústica del usuario) para síntesis incremental en agentes de voz. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz de alta fidelidad con clonación zero-shot a partir de audio de referencia.
- Generación de habla larga y estable (decenas de minutos) manteniendo coherencia de hablante.
- Control fino de pronunciación mediante pinyin, fonemas y duración.
- Síntesis multilingüe y code-switching entre los 21 idiomas soportados.
- Soporte de diálogo multi-hablante y role-play (a través del modelo hermano MOSS-TTSD).
- Diseño de voces y estilos a partir de prompts de texto sin referencia de audio (MOSS-VoiceGenerator).
- Síntesis en tiempo real con contexto multi-turno (MOSS-TTS-Realtime, TTFB de 180 ms).
- Generación de efectos de sonido y ambientes (MOSS-SoundEffect).
- No se documenta soporte de tool calling ni function calling: es un modelo TTS, no un LLM conversacional.

## Casos de uso

- **Audiolibros y narración larga**: el modelo mantiene estabilidad de voz durante decenas de minutos, lo que lo hace adecuado para sintetizar capítulos completos sin deriva de timbre ni artefactos acumulados.
- **Doblaje y localización multilingüe**: con 21 idiomas y code-switching, permite generar una misma locución en varios idiomas conservando el perfil de voz clonado, útil en pipelines de localización de vídeo.
- **Atención al cliente con voz sintética**: integrado con un LLM, puede producir respuestas habladas naturales; para baja latencia conviene combinarlo con MOSS-TTS-Realtime (TTFB de 180 ms).
- **Clonación de voz para accesibilidad**: personas con pérdida de habla pueden preservar su timbre mediante clonación zero-shot a partir de muestras de referencia.
- **Producción de pódcast y contenido editorial**: el control de duración y fonemas permite ajustar la cadencia al guion y garantizar pronunciaciones correctas de nombres propios y términos técnicos.
- **Videojuegos y experiencias interactivas**: combinado con MOSS-SoundEffect y MOSS-VoiceGenerator, permite generar voces de personajes y ambientes sin actores ni grabaciones.
- **Asistentes de voz en tiempo real**: el modelo realtime modela el contexto de turnos anteriores, manteniendo coherencia de voz y respuesta en conversaciones multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona que MOSS-TTSD v1.0 logró "rendimiento líder en métricas objetivas" y superó a modelos cerrados como Doubao y Gemini 2.5-pro en evaluaciones subjetivas, y que MOSS-VoiceGenerator supera a otros modelos de diseño de voz en ratings de arena. Sin embargo, no se proporcionan cifras concretas (MMLU, WER, MOS, etc.) para MOSS-TTS en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 8,49B parámetros en fp16 se requieren aproximadamente 17 GB solo para pesos, más overhead de activaciones y códecs; en cuantización de 8 bits bajaría a ~8,5 GB y en 4 bits a ~4,3 GB (estimación teórica, no confirmada por el autor).
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin compromisos. En consumer, una RTX 4090 (24 GB) puede alojar el modelo en fp16 ajustadamente; RTX 3090/4080 con cuantización.
- **Cabe en consumer GPU**: sí, con cuantización, en GPUs de 16-24 GB.
- **Opciones de despliegue**: el modelo requiere `custom_code` (código propio del repositorio), por lo que no es plug-and-play con vLLM o TGI estándar. El repositorio de GitHub de OpenMOSS/MOSS-TTS documenta el flujo de inferencia; no se confirma soporte de llama.cpp u Ollama en la información disponible.
- **Latencia y throughput**: no disponibles para MOSS-TTS. Para el modelo hermano MOSS-TTS-Realtime se reporta TTFB de 180 ms y 377 ms desde la primera frase del LLM hasta el primer byte de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Clonación zero-shot | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS | 8,49B | 21 | Apache 2.0 | Sí | Hugging Face, ModelScope |
| MOSS-TTSD (hermano) | no disponible | no disponible | no disponible | no disponible | Hugging Face, GitHub |
| MOSS-TTS-Realtime (hermano) | no disponible | no disponible | no disponible | no disponible | Hugging Face, GitHub |
| Alternativas cerradas (Doubao, Gemini 2.5-pro) | no disponible | no disponible | propietaria | no disponible | API |

No se dispone en la información proporcionada de parámetros, contexto ni benchmarks de modelos de terceros comparables (p. ej. otros TTS open source de la misma categoría). La comparación con Doubao y Gemini 2.5-pro solo se menciona de forma cualitativa para el modelo hermano MOSS-TTSD.

## Limitaciones y advertencias

- **Riesgo de uso malicioso de clonación de voz**: la clonación zero-shot facilita suplantación de identidad; es responsabilidad del desplegador implementar consentimiento y detección de deepfakes.
- **Sesgos de datos**: no se documenta la composición del dataset ni la distribución por idioma, género o acento, por lo que pueden existir sesgos de representación no cuantificados.
- **Alucinación acústica**: como todo TTS autorregresivo, puede generar artefactos (ruidos, palabras espurias, prosodia anómala) ante entradas fuera de distribución o textos muy largos.
- **Idiomas de bajos recursos**: aunque se listan 21 idiomas, no se especifica la calidad relativa por idioma; los de menor presencia en el dataset pueden presentar peor pronunciación.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo incluye `custom_code`, cuyo cumplimiento de la licencia debe verificarse en el repositorio.
- **Dependencia de código personalizado**: no es compatible con runtimes estándar sin adaptación, lo que complica el despliegue en infraestructuras existentes.
- **Contexto no especificado**: se desconoce la longitud máxima de texto o audio manejable por llamada, dato crítico para producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-TTS
- ModelScope: https://modelscope.cn/collections/OpenMOSS-Team/MOSS-TTS
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-TTS
- Paper (arXiv): https://arxiv.org/abs/2603.18090
- Web oficial MOSS AI: https://www.moss-ai.com/models/moss-tts
- Documentación API MOSS: https://platform.moss.cn/en/docs/scenarios/single-voice
- Repositorio MOSS-TTSD: https://github.com/OpenMOSS/MOSS-TTSD
- Twitter/X: https://x.com/Open_MOSS
- Discord: https://discord.gg/fvm5TaWjU3
