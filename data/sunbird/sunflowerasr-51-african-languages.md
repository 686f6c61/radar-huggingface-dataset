# Sunbird/SunflowerASR-51-african-languages

## Resumen

SunflowerASR-51-african-languages es un modelo de reconocimiento automático del habla (ASR) desarrollado por Sunbird, obtenido mediante ajuste fino de Whisper large-v3 de OpenAI sobre 51 idiomas africanos (más inglés y francés). El modelo resuelve el problema de la cobertura insuficiente de lenguas africanas en los sistemas ASR convencionales, un ámbito históricamente con muy pocos datos y modelos disponibles.

Se trata de un transformer encoder-decoder con aproximadamente 1.543 millones de parámetros, heredado de la arquitectura Whisper large-v3, y está publicado en Hugging Face con licencia Apache 2.0 y acceso restringido (gated). Su relevancia actual radica en que cubre más de 50 lenguas africanas en un único checkpoint, incluyendo idiomas de bajos recursos como bambara, ewe, wolof, yoruba o zulú, lo que lo convierte en una pieza útil para proyectos de transcripción, subtitulado y accesibilidad en el continente africano.

El modelo se ha entrenado con un proceso de ajuste fino que incluye GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo, sobre datasets filtrados por CER, lo que indica un esfuerzo explícito por reducir la tasa de error en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, estándar en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 51 idiomas africanos + inglés + francés (eng, ach, afr, aka, amh, bam, bem, ber, cgg, dag, dga, ewe, fra, ful, hau, ibo, kab, kau, kik, kin, kln, koo, kpo, led, lgg, lin, lth, lug, luo, luy, mlg, myx, nbl, nya, nyn, orm, pcm, ruc, rwm, sna, som, sot, swa, teo, tsn, ttj, wol, xho, xog, yor, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper large-v3: un transformer encoder-decoder con 1.543 millones de parámetros, diseñado para transcripción de audio de hasta 30 segundos por ventana. El modelo base es `openai/whisper-large-v3`, y el checkpoint del que deriva directamente es `huwenjie333/whisper-v3-ft-af51-0903`, lo que sugiere un pipeline de ajuste en dos etapas.

El entrenamiento combina ajuste supervisado sobre datasets filtrados por CER (`huwenjie333/speech-cer-filtered-0.4-full` y `huwenjie333/speech-cer-filtered-0.4-top200-cer-gap`) con una fase de optimización por refuerzo mediante GRPO. Esta combinación apunta a mejorar la precisión en lenguas con pocos datos mediante filtrado de muestras de baja calidad y optimización directa de la métrica de error. No se dispone de información sobre el número exacto de tokens de audio ni sobre la composición detallada del dataset.

## Capacidades

- Transcripción automática de voz (ASR) en 51 idiomas africanos más inglés y francés.
- Reconocimiento de habla multilingüe en un único modelo, sin necesidad de cambiar de checkpoint por idioma.
- Soporte de audio de hasta 30 segundos por ventana (característica de Whisper).
- Compatible con la librería `transformers` y con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Capacidad de identificar el idioma del audio (heredada de Whisper).
- No dispone de capacidades de visión, audio generativo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en lenguas africanas: el modelo permite convertir audio a texto en idiomas como swahili, yoruba o amárico, útil para organizaciones que operan en varios países africanos con un solo modelo.
- Subtitulado y accesibilidad: generación de subtítulos automáticos para contenido audiovisual en lenguas africanas de bajos recursos, donde los servicios comerciales de ASR suelen fallar o no ofrecer soporte.
- Servicios de atención al cliente por voz: transcripción de llamadas en centros de contacto multilingües en África, aprovechando la cobertura de 51 idiomas en un único checkpoint.
- Investigación lingüística y documentación de lenguas: transcripción de grabaciones de campo en lenguas minoritarias como bam, ewe o wolof para corpus lingüísticos.
- Sistemas de salud y educación: transcripción de consultas médicas o clases grabadas en zonas rurales con lenguas locales, facilitando la digitalización de contenido.
- Pipelines de análisis de medios: integración en sistemas de búsqueda y clasificación de contenido de audio en múltiples lenguas africanas, usando la salida de texto para indexación.
- Evaluación comparativa de ASR: uso como baseline para medir el rendimiento de futuros modelos en lenguas africanas, dado que cubre un conjunto amplio de idiomas en un solo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.543 millones de parámetros, en precisión completa (fp32) requiere aproximadamente 6,2 GB de VRAM; en fp16/bf16, unos 3,1 GB; en cuantización de 8 bits, alrededor de 1,6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con alta concurrencia; RTX 4090 o RTX A6000 para inferencia de baja latencia en un solo nodo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 2070) o en cuantización de 8 bits en GPUs con 2-3 GB.
- Opciones de despliegue: `transformers` (pipeline de ASR), vLLM (con soporte de Whisper), TGI, llama.cpp (si se convierte a GGUF), y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SunflowerASR-51-african-languages | 1.543 M | 30 s de audio | 51 africanos + eng + fra | Apache 2.0 | Gated en Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | ~99 idiomas, cobertura africana limitada | MIT | Abierto |
| MMS (Meta) | ~1.000 M | variable | >1.000 idiomas | CC-BY-NC 4.0 | Abierto |
| Whisper large-v3-turbo | 809 M | 30 s de audio | ~99 idiomas | MIT | Abierto |

El modelo de Sunbird se diferencia de Whisper large-v3 por su especialización en lenguas africanas y su proceso de ajuste con GRPO y filtrado por CER, lo que debería traducirse en mejor rendimiento en esos idiomas concretos. Frente a MMS de Meta, SunflowerASR cubre menos idiomas pero con licencia Apache 2.0 (permite uso comercial), mientras que MMS usa CC-BY-NC 4.0 (no comercial). No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Whisper large-v3, hereda los sesgos del modelo base, especialmente en acentos y variedades dialectales poco representadas en los datos de ajuste.
- Riesgo de alucinación: los modelos Whisper pueden generar transcripciones inventadas en segmentos de silencio o ruido, especialmente en lenguas de bajos recursos; se recomienda validación humana en producción.
- Limitaciones de contexto: ventana de audio de 30 segundos por segmento; audios más largos requieren segmentación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de producción: no se han publicado benchmarks ni métricas de WER/CER por idioma, por lo que el rendimiento real en cada lengua debe validarse con datos propios antes de desplegar.
- El modelo no soporta traducción de audio a texto en otros idiomas distintos de los listados, ni tareas de generación de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird/SunflowerASR-51-african-languages
- Paper (arXiv): https://arxiv.org/abs/2610.30663
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Checkpoint previo: https://huggingface.co/huwenjie333/whisper-v3-ft-af51-0903
- Dataset 1: https://huggingface.co/datasets/huwenjie333/speech-cer-filtered-0.4-full
- Dataset 2: https://huggingface.co/datasets/huwenjie333/speech-cer-filtered-0.4-top200-cer-gap
