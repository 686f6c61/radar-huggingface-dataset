# phamhapa101/TinyASR

## Resumen

TinyASR es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario phamhapa101 en Hugging Face bajo el identificador `phamhapa101/TinyASR`. Su propósito es la transcripción de voz multilingüe en entornos de dispositivo (on-device) con soporte declarado para streaming, según las etiquetas del repositorio. La model card no proporciona detalle sobre el desarrollador, el origen de los datos ni resultados de evaluación.

El repositorio declara etiquetas que apuntan a una arquitectura de tipo Zipformer/Zapformer (variantes eficientes de conformer para ASR) y a una cuantización en int4, orientada a reducir el coste de inferencia en hardware limitado. El paquete cubre 85 códigos de idioma, incluyendo español (`es`), inglés (`en`), chino (`zh`), cantonés (`yue`) y una amplia representación de lenguas europeas, asiáticas y de Oriente Medio.

Su relevancia práctica radica en la combinación de licencia Apache 2.0, multilingüismo amplio y cuantización agresiva para despliegue local. No obstante, el repositorio presenta señales de fiabilidad limitadas: 0 descargas, 0 likes, acceso restringido (gated), fecha de creación y actualización idénticas (2026-12-31), un tamaño de 11,4 GB que resulta inconsistente con una cuantización int4 de un modelo "tiny", y ausencia total de documentación técnica en la información disponible. Cualquier evaluación en producción debería verificarse contra el artefacto real antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (según etiquetas del repositorio); detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (declarado en etiquetas); otras no disponibles |
| Idiomas soportados | 85 códigos: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | tinyasr |
| Pipeline | automatic-speech-recognition |
| Tamaño del repositorio | 11,4 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

Las etiquetas del repositorio apuntan a Zipformer y Zapformer, familias de codificadores eficientes derivadas del conformer que combinan atención con convolución y reducen el coste computacional mediante downsampleo por etapas, lo que las hace adecuadas para transcripción en streaming y en dispositivo. Se declara además una cuantización int4, coherente con ese objetivo de eficiencia.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de las etiquetas. Tampoco se documenta el mecanismo de tokenización ni el esquema de decodificación (CTC, attention decoder o híbrido). El tamaño de 11,4 GB del repositorio no permite inferir de forma fiable el número de parámetros, ya que puede incluir múltiples checkpoints o artefactos auxiliares.

## Capacidades

- Reconocimiento automático del habla multilingüe en 85 códigos de idioma, incluido español.
- Transcripción en streaming, según la etiqueta `streaming` del repositorio.
- Inferencia on-device con pesos cuantizados en int4, según las etiquetas.
- Salida en formato safetensors, cargable mediante la biblioteca `tinyasr`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles (el modelo es ASR, no un LLM generativo).
- Capacidades especiales (modo thinking, visión, audio generativo): no disponibles; solo se declara entrada de audio para transcripción.

## Casos de uso

- Subtitulado en tiempo real en aplicaciones de videollamada: el modo streaming declarado permitiría emitir transcripciones parciales con baja latencia, y la cuantización int4 facilitaría ejecutarlo en el propio dispositivo del usuario sin enviar audio a la nube.
- Dictado por voz en escritorio y móvil: el modelo puede transcribir voz a texto localmente para editores y asistentes de notas, evitando costes de API y problemas de privacidad al no salir el audio del equipo.
- Transcripción de reuniones multilingües: al cubrir 85 idiomas, incluidos español, inglés y varias lenguas europeas y asiáticas, permite generar actas en entornos con participantes de distintos países usando un único modelo.
- Indexación de audio y búsqueda por voz en archivos de podcast o grabaciones: la transcripción en lote alimenta un índice de texto que habilita búsqueda semántica o por palabras clave sobre horas de audio.
- Atención al cliente con análisis de llamadas: permite transcribir grabaciones para auditar cumplimiento, detectar palabras clave y generar resúmenes posteriores, siempre que se verifique el rendimiento real del modelo.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en directo de clases, charlas o vídeos en el dispositivo, reduciendo dependencia de servicios externos y cumpliendo requisitos de privacidad.
- Procesamiento en el borde (edge) en dispositivos con poca memoria: la cuantización int4 y una arquitectura Zipformer orientada a eficiencia lo hacen candidato para Raspberry Pi, móviles o DSP con aceleración, aunque la memoria real requerida no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de WER (word error rate) por idioma, ni de latencia, throughput o consumo de memoria.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 11,4 GB, pero se desconoce cuánto de ese tamaño corresponde a pesos activos, checkpoints duplicados u otros artefactos.
- GPU recomendadas: no disponible. Por la etiqueta `on-device` e int4 cabría esperar ejecución en CPU y GPU de gama baja, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no verificable con la información disponible.
- Opciones de despliegue: la biblioteca declarada es `tinyasr`; no se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (phamhapa101) | no disponible | no disponible (streaming declarado) | 85 códigos | Apache 2.0 | Hugging Face, gated |
| Whisper (OpenAI) | 39M–1,55B según variante | ventanas de 30 s | ~99 idiomas | MIT / Apache 2.0 según variante | Hugging Face, abierto |
| Zipformer (k2-fsa / icefall) | múltiples tamaños publicados | streaming y offline | variable según receta | Apache 2.0 | Hugging Face / GitHub, abierto |
| MMS (Meta) | ~300M | audio variable | >1000 idiomas | CC-BY-NC 4.0 (no comercial) | Hugging Face, abierto |

La comparación se ofrece como referencia de categoría; no hay datos de rendimiento de TinyASR que permitan contrastar WER ni latencia frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia de model card técnica: no hay información sobre entrenamiento, datos, evaluación ni uso previsto, lo que impide valorar sesgos y calidad.
- Señales de fiabilidad débiles: 0 descargas, 0 likes, acceso restringido (gated) y fecha de creación igual a la de actualización, lo que sugiere un repositorio no validado por la comunidad.
- Inconsistencia de tamaño: 11,4 GB resulta anómalo para un modelo descrito como "Tiny" y cuantizado en int4; conviene inspeccionar los archivos antes de asumir su huella real.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir texto plausible pero incorrecto en audio con ruido, acentos marcados o vocabulario técnico; no hay tasas de error publicadas.
- Cobertura idiomática declarada pero no verificada: los 85 códigos de idioma provienen de etiquetas, sin métricas por idioma que confirmen calidad homogénea.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated implica aceptar condiciones adicionales del autor que deben revisarse antes de redistribuir o desplegar.
- Dependencia de la biblioteca `tinyasr`: al ser una librería específica y poco extendida, el soporte en ecosistemas estándar (Transformers, ONNX, runtime móvil) no está garantizado.
- Restricciones de producción: sin benchmarks ni documentación de latencia, no se recomienda su uso en sistemas críticos sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/phamhapa101/TinyASR
- Repositorio GitHub de la arquitectura Zipformer (k2-fsa/icefall): https://github.com/k2-fsa/icefall
- Paper de Zipformer (Zhang et al., 2022): https://arxiv.org/abs/2210.13352
- Documentación de Whisper como alternativa de referencia: https://github.com/openai/whisper
