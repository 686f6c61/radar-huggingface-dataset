# Richopera/Shimeng-gpt-sovits-v2proplus

## Resumen

Shimeng-gpt-sovits-v2proplus es un modelo de síntesis de voz (text-to-speech) en chino que reproduce la voz del personaje Shimeng (诗萌), interpretado por la actriz de doblaje 可可味 kokomi en los videojuegos *Transparent Her* y *妹控计划*. Lo desarrolla Richopera como un fine-tuning del paquete GPT-SoVITS en su variante v2ProPlus, partiendo del modelo base lj1995/GPT-SoVITS-windows-package.

El modelo resuelve un problema muy concreto: la clonación de voz few-shot de un timbre específico con calidad de producción para doblaje, contenido derivado y proyectos creativos no comerciales. No es un modelo de propósito general, sino un par de checkpoints (GPT y SoVITS) que deben cargarse conjuntamente en un entorno GPT-SoVITS compatible con v2ProPlus, aportando un clip de referencia y su transcripción exacta en tiempo de inferencia.

Es relevante por su enfoque en la calidad del dataset: 5.334 clips (6 horas, 5 minutos y 20 segundos) con transcripciones verificadas de forma cruzada contra texto oficial y ASR, con revisión manual de las discrepancias. El repo ocupa 1,5 GB y la licencia es propia (Richopera Voice Model License v2.0), restringida a uso personal y no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (componente GPT + componente SoVITS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la referencia de audio se limita a 3-10 segundos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh); hereda la capacidad de síntesis cruzada nativa de GPT-SoVITS |
| Licencia | Richopera Voice Model License v2.0 (uso personal y no comercial) |
| Formato de pesos | checkpoints .ckpt (GPT) y .pth (SoVITS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS, un sistema TTS de dos etapas que combina un componente autorregresivo tipo GPT para la modelización de tokens semánticos y un componente SoVITS (basado en VITS) para la generación de waveform condicionada por el timbre de referencia. La variante v2ProPlus es la versión del proyecto que admite estos checkpoints; no deben mezclarse con checkpoints de otras versiones.

El entrenamiento usó la configuración por defecto de GPT-SoVITS v2ProPlus sobre el dataset Richopera/Shimeng-voice: 5.334 clips, 6 h 5 min 20 s, con transcripciones contrastadas contra texto oficial y salida ASR, y revisión manual de las discrepancias. El componente GPT se entrenó 10 épocas; el SoVITS, 8 épocas hasta el paso 3.568. El hardware de entrenamiento fue una NVIDIA RTX 3090 (24 GB), CPU Intel Xeon E5-2699 v4 y 43 GB de RAM. No se documenta el uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá de las propias de GPT-SoVITS.

## Capacidades

- Síntesis de voz (TTS) en chino a partir de texto, condicionada por un clip de referencia de 3-10 segundos y su transcripción exacta.
- Clonación de timbre y estilo de dicción mediante el clip de referencia (zero-shot/few-shot dentro del flujo GPT-SoVITS).
- Síntesis cruzada de idiomas heredada de GPT-SoVITS (la referencia y el texto objetivo pueden declararse en idiomas distintos).
- Control de prosodia y entrega mediante clips auxiliares de referencia; las frases completas producen resultados más estables que las frases cortas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de voz.
- No dispone de modo thinking, visión ni audio de entrada más allá del clip de referencia.

## Casos de uso

- Doblaje de contenido derivado de los videojuegos de origen: generar líneas de voz del personaje para vídeos, mods o fan films no comerciales, usando un clip limpio de referencia y su transcripción.
- Producción de audiolibros y narración con voz consistente: el modelo mantiene el timbre a lo largo de pasajes largos si se le proporcionan frases completas como unidad de generación.
- Creación de contenido para redes y plataformas de vídeo: locuciones para vídeos cortos con atribución obligatoria a la actriz de voz y al entrenador del modelo.
- Prototipado de personajes en proyectos de ficción interactiva: generación rápida de líneas de voz para maquetas de novela visual o juego narrativo antes de contratar doblaje profesional.
- Investigación en clonación de voz few-shot: banco de pruebas para evaluar la estabilidad de GPT-SoVITS v2ProPlus con un dataset pequeño pero verificado.
- Accesibilidad y lectura en voz alta en chino: conversión de texto a audio con un timbre concreto para aplicaciones personales no comerciales.
- Doblaje cruzado de idiomas en experimentos: usar la referencia en chino y generar texto en otro idioma soportado por GPT-SoVITS para estudiar la transferencia de timbre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento se realizó con una RTX 3090 de 24 GB, y la inferencia de GPT-SoVITS suele caber en GPUs consumer con 8-12 GB, aunque este dato no está confirmado para estos checkpoints.
- GPU recomendadas: NVIDIA RTX 3090 (configuración usada en entrenamiento); GPUs consumer de gama media-alta para inferencia.
- ¿Cabe en GPU consumer? No confirmado en la documentación; por el tamaño de los checkpoints (148 MiB GPT + 165 MiB SoVITS) es plausible, pero no hay cifra oficial.
- Opciones de despliegue: WebUI de GPT-SoVITS que soporte checkpoints v2ProPlus; el proyecto GPT-SoVITS es el entorno de referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| Shimeng-gpt-sovits-v2proplus | Fine-tuning TTS GPT-SoVITS v2ProPlus | zh | Richopera Voice Model License v2.0 | No permitido sin permiso | Hugging Face (20 descargas) |
| GPT-SoVITS (base, lj1995) | TTS zero-shot/few-shot | Multiidioma | Según proyecto GPT-SoVITS | Según licencia del proyecto | GitHub / Hugging Face |
| Modelos TTS comerciales (p. ej. ElevenLabs) | TTS cloud | Multiidioma | Propietaria | Sujeto a suscripción | API/SaaS |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: solo permite uso personal y no comercial, y la publicación no comercial de audio generado con atribución. La redistribución de pesos originales o derivados requiere permiso escrito previo de Richopera.
- No concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal; es un modelo no oficial sin afiliación con los desarrolladores del juego ni con la actriz de voz.
- Obligación de atribución al publicar: debe mostrarse de forma destacada "Character voice actor: 可可味 kokomi" y "Voice model trained by: Richopera".
- Riesgo de alucinación acústica: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciación errónea, especialmente con frases cortas o texto fuera de dominio.
- Dependencia de la referencia: la calidad depende de un clip limpio, seco, de un solo hablante y de 3-10 segundos; música de fondo, reverberación o múltiples hablantes degradan el resultado.
- Solo chino documentado; la síntesis cruzada de idiomas es una capacidad heredada no validada específicamente para estos checkpoints.
- Compatibilidad estricta: requiere un entorno GPT-SoVITS que soporte v2ProPlus y cargar ambos checkpoints juntos; mezclarlos con otras versiones provoca fallos de carga.
- Sesgos: no documentados; al ser un modelo de voz de un personaje concreto, no se han evaluado sesgos demográficos ni de género.
- Repositorio con muy poca adopción (20 descargas, 0 likes) y sin ejemplos de audio publicados aún; la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Richopera/Shimeng-gpt-sovits-v2proplus
- Dataset: https://huggingface.co/datasets/Richopera/Shimeng-voice
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Juego *Transparent Her*: https://store.steampowered.com/app/3021350
- Juego *妹控计划*: https://store.steampowered.com/app/4169160/
- Actriz de voz 可可味 kokomi (Bilibili): https://space.bilibili.com/198439
- 花儿不哭 (Bilibili): https://space.bilibili.com/5760446
- Licencia (inglés): LICENSE_en.md en el repositorio
- Licencia (chino): LICENSE.md en el repositorio
- Contacto: richopera@outlook.com
