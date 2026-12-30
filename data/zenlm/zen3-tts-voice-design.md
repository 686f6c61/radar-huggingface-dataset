# zenlm/zen3-tts-voice-design

## Resumen

Zen Voice Design (nombre de producto) es un modelo de síntesis de voz (text-to-speech) de pesos abiertos con control por lenguaje natural, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite técnica Zen LM. Su singularidad reside en la "diseño de voz": el usuario puede describir con texto el timbre, estilo o carácter de la voz que desea sintetizar, sin necesitar muestras de referencia ni entrenamiento específico. Está orientado a pipelines que requieren voces personalizadas de forma programática.

El modelo se distribuye en formato safetensors compatible con la librería `transformers` y bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de copyleft. Tiene aproximadamente 1.916 millones de parámetros (peso completo según los metadatos del Hub) y un tamaño de repositorio de 4,5 GB, lo que implica pesos en precisión alta (probablemente fp32 o bf16). Su pipeline declarado es `text-to-speech` y soporta los idiomas inglés y chino.

La relevancia actual de este modelo radica en la combinación de licencia permisiva, disponibilidad abierta de pesos, y una capacidad de control creativo de la voz vía prompts descriptivos, una técnica emergente en la síntesis de habla que reduce la dependencia de datasets propietarios de voces para aplicaciones de personalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No detallada en la documentación; el repositorio indica `qwen3_tts` como arquitectura de transformador asociada, con cadencia de muestreo mencionada como "12hz" en metadatos |
| Parámetros totales | 1.916.676.352 (~1.92B) según metadatos del Hub |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible explícitamente; los pesos se distribuyen en safetensors (fp32/bf16 probable según tamaño) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura completa ni el proceso de entrenamiento. Por los metadatos del repositorio, se asocia a la familia de arquitecturas `qwen3_tts`, lo que sugiere un transformer dedicado a generación de audio o tokens de audio, posiblemente con codec discreto a 12 Hz (la etiqueta `12hz` aparece en los tags). El modelo se presenta como parte de una colección de modelos TTS de Zen LM (Zen TTS 1.7B, Zen TTS 0.6B, Zen Custom Voice), lo que sugiere una línea de desarrollo con arquitecturas similares y variantes de tamaño y especialización.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se utilizó RLHF, DPO o técnicas de alineamiento por preferencias. Tampoco menciona innovaciones técnicas concretas como decodificación especulativa o atención lineal. La única innovación declarada es la capacidad de "voice design" mediante descripción en lenguaje natural.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y chino.
- Diseño de voz controlable mediante descripción en lenguaje natural (por ejemplo, describir timbre, edad aparente, estilo o emoción).
- No requiere muestras de referencia para generar una voz nueva.
- Compatible con el ecosistema `transformers`, lo que permite integrarlo con frameworks estándar de inferencia.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso (no es un LLM general, es un modelo de audio).
- No se documentancapacidades de visión, audio de entrada ni transcripción (es un modelo text-to-speech, no speech-to-text).
- Tamaño de contexto no especificado, por lo que no se puede garantizar la gestión de textos largos sin fragmentación.
- Pipeline declarado: `text-to-speech`.

## Casos de uso

- Generación de audiolibros y narraciones: el modelo puede sintetizar voz a partir de texto con una descripción de estilo (por ejemplo, "voz masculina grave, ritmo pausado"), útil para producción de contenido sin grabar locutores.
- Personalización de asistentes de voz: integrar en sistemas de atención al cliente donde se requiera una voz de marca específica descrita en texto, sin necesidad de contratar muestras de locutores.
- Publicidad y contenido audiovisual: generación de locuciones en inglés o chino con diferentes personajes descritos mediante prompts, agilizando la iteración creativa.
- Videojuegos y doblaje: creación rápida de voces para personajes secundarios o prototipado de diálogos antes de contratar actores.
- Accesibilidad: generación de voces personalizadas para lectores de pantalla o sistemas de comunicación aumentativa, donde el usuario puede describir la voz que le resulte más cómoda.
- E-learning y formación: locuciones de cursos en inglés o chino con voces consistentes descritas una sola vez y reutilizables.
- Prototipado de interfaces conversacionales: evaluar experiencias de voz en producto antes de invertir en grabaciones profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB en safetensors (pesos probablemente bf16/fp32). En bf16 o fp16 se estima una huella de pesos cercana a 3,8-4 GB, más overhead de activaciones y codec de audio. Para fp32 completo serían ~7,7 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cabría en GPU de 8-12 GB (RTX 3070/4070, RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) si se requiere paralelizar.
- Caben en consumer GPU: sí, previsiblemente en RTX 3060 12 GB o superiores; en GPUs con menos de 8 GB podría requerir cuantización o carga en CPU parcial.
- Opciones de despliegue: la documentación oficial indica `transformers`. No se menciona soporte explícito para vLLM, llama.cpp, Ollama ni TGI. Dado que es un modelo TTS con codec de audio, los runners estándar de LLM no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Zen Voice Design | ~1.92B | No disponible | Apache 2.0 | Hugging Face (zenlm) | TTS con diseño de voz por lenguaje natural |
| Zen TTS 1.7B | ~1.7B | No disponible | Apache 2.0 (según suite) | Hugging Face (zenlm) | Variante TTS estándar de la misma suite |
| Zen TTS 0.6B | ~0.6B | No disponible | Apache 2.0 (según suite) | Hugging Face (zenlm) | Variante ligera de la misma suite |
| Zen Custom Voice | No disponible | No disponible | Apache 2.0 (según suite) | Hugging Face (zenlm) | Variante con voz personalizable, presumiblemente con muestras de referencia |

No se dispone de información sobre otros modelos TTS comparables de características equivalentes (diseño de voz por prompt abierto) con datos verificables en la búsqueda realizada.

## Limitaciones y advertencias

- Idioma limitado: solo inglés y chino; no se declara soporte de español ni de otros idiomas, por lo que el uso en producción en español requeriría verificación empírica.
- Longitud de contexto no documentada: no se garantiza la síntesis fiable de textos largos sin segmentación.
- Riesgo de clonación indebida: aunque el modelo es de diseño de voz, una capacidad de este tipo puede usarse para imitar voces reales si no se aplican controles; conviene añadir mitigaciones (marcas de agua, consentimiento, políticas de uso).
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento probablemente se ha realizado con datos en inglés y chino, lo que puede introducir sesgos lingüísticos y culturales.
- Calidad de síntesis no verificada con benchmarks públicos: no hay datos de MOS (Mean Opinion Score) ni de inteligibilidad publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; no obstante, el usuario debe cumplir las condiciones de la licencia y la legislación aplicable sobre deepfakes y uso de voz sintética.
- Producción: falta documentación sobre latencia, throughput y requisitos de inferencia; se recomienda validar antes de integrar en sistemas críticos.
- No soporta tool calling ni capacidades de agente, por lo que no debe confundirse con un LLM integrado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen3-tts-voice-design
- Sitio web del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Colección TTS en Hugging Face: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Custom Voice: https://huggingface.co/zenlm/zen-custom-voice
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
