# veripazari/pocket-tts-turkish

## Resumen

Pocket TTS Turkish es un modelo de síntesis de voz (text-to-speech) especializado en turco, desarrollado originalmente por wite-tech y archivado por VeriPazarı para la comunidad de IA turca. Se construye como un ajuste fino del modelo Pocket TTS de Kyutai, una arquitectura ligera de solo 6 capas y aproximadamente 110 millones de parámetros (codec incluido), diseñada para ejecutarse en tiempo real incluso en una única hebra de CPU. El modelo resuelve el problema de la síntesis de voz turca de alta calidad en entornos con recursos limitados, sin necesidad de GPU ni conexión a internet.

La propuesta de valor principal es su eficiencia: según la model card, es unas 5 veces más rápido que el tiempo real en una hebra de CPU y unas 20 veces en GPU, con una salida mono a 24 kHz. Además, incorpora clonación de voz a partir de unos pocos segundos de audio y control emocional mediante cinco etiquetas en turco (mutlu, üzgün, kızgın, şaşkın, sakin). Incluye seis voces integradas de carácter sintético y está publicado bajo licencia CC-BY-4.0.

El modelo resulta relevante ahora porque demuestra que es posible desplegar TTS neuronal multilingüe de calidad aceptable en hardware de consumo, lo que facilita aplicaciones de accesibilidad, asistentes locales y sistemas de atención al cliente sin dependencia de la nube. Su tamaño de repositorio de 0,4 GB y su compatibilidad con la librería pocket-tts lo hacen especialmente atractivo para integraciones embebidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ligero de 6 capas con codec neural integrado (basado en kyutai/pocket-tts) |
| Parámetros totales | 109.502.146 (codec incluido) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base podría soportar otras, pero no se especifica) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en el modelo Pocket TTS de Kyutai, un transformer compacto de 6 capas que integra un codec neural para la generación de audio a 24 kHz en mono. El modelo ha sido ajustado finamente para el idioma turco, partiendo de los pesos de kyutai/pocket-tts. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el proceso de ajuste.

La innovación técnica destacable es su capacidad de funcionar en tiempo real en una sola hebra de CPU, con una latencia de primera pieza inferior a 0,1 segundos tras una llamada inicial de preparación de voz de aproximadamente 0,4 segundos. El modelo soporta clonación de voz zero-shot a partir de una grabación corta y control emocional mediante etiquetas textuales insertadas en la entrada. La generación se realiza de forma streaming, lo que permite reproducir audio mientras se sintetiza.

## Capacidades

- Generación de voz a partir de texto en turco con salida mono a 24 kHz.
- Clonación de voz a partir de unos pocos segundos de audio de referencia.
- Control emocional mediante cinco etiquetas: mutlu (feliz), üzgün (triste), kızgın (enfadado), şaşkın (sorprendido) y sakin (calmado).
- Seis voces integradas (female_1, female_2, female_3, male_1, male_2, male_3) con distintos caracteres.
- Generación en streaming con baja latencia para reproducción en tiempo real.
- Ejecución en CPU sin necesidad de GPU ni conexión a internet.
- Soporte de números y fechas en el texto de entrada a través del paquete pocket-tts-turkish (el modelo base requiere escribirlos como palabras).
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso, al ser un modelo específico de TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en aplicaciones de escritorio o móviles que necesiten síntesis de voz en turco sin conexión, gracias a su ejecución en CPU y su latencia de primera pieza inferior a 0,1 segundos.
- Sistemas de atención al cliente automatizada: permite generar respuestas habladas en turco con control emocional (por ejemplo, tono sakin para calmar al usuario) y clonación de voz para mantener una identidad de marca consistente.
- Accesibilidad para personas con discapacidad visual: lectura de textos, notificaciones y documentos en turco con voces naturales y la posibilidad de ajustar la emoción según el contexto.
- Audiolibros y narración de contenidos: la voz male_1 (estilo narrador, calmada y profunda) es adecuada para la lectura de textos largos, con generación por frases y streaming para evitar esperas.
- Prótesis vocales personalizadas: la clonación de voz a partir de una grabación corta permite a usuarios que han perdido la voz recuperar una síntesis personalizada en turco.
- Integración en pipelines de CI/CD para pruebas de audio: el modelo puede generar muestras de voz de referencia en tests automatizados de aplicaciones de voz, al ser ligero y determinista en cuanto a voces integradas.
- Educación y aprendizaje de idiomas: generación de frases de ejemplo en turco con distintas emociones y voces para materiales didácticos interactivos.

## Benchmarks y rendimiento

La model card proporciona una evaluación comparativa con ocho sistemas públicos con capacidad en turco: FreyaTTS-small, Piper (tr_TR-dfki-medium), MMS-TTS, VoxCPM2, Trendyol-TTS, Chatterbox Multilingual, Qwen3-TTS 0.6B Turkish y XTTS-v2. Se emplearon dos conjuntos de prueba: Freya-TR-Eval (T1, 495 frases conversacionales cotidianas) y el conjunto de prueba turco de FLEURS (T2, 200 frases largas de lectura). La métrica principal es la tasa de error de palabras (WER) medida con Whisper large-v3 sobre audio limitado a 8 kHz, y la velocidad se midió en una RTX 5090.

No se han publicado los valores numéricos concretos de WER ni de real-time factor en la información disponible; solo se incluye una figura comparativa (fig2_speed_vs_wer.png) sin cifras textuales. Por tanto, no se presentan números inventados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona que en GPU es unas 20 veces más rápido que el tiempo real, y las pruebas de velocidad se realizaron en una RTX 5090.
- Cabe en GPU de consumo: sí, dado su tamaño de aproximadamente 110 millones de parámetros y 440 MB de descarga.
- Opciones de despliegue: paquete pocket-tts-turkish (pip install pocket-tts-turkish), librería pocket-tts de Kyutai, y línea de comandos incluida. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5 veces más rápido que el tiempo real en una hebra de CPU y 20 veces en GPU; primera pieza de audio en menos de 0,1 segundos tras una preparación inicial de voz de unos 0,4 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS Turkish | ~110 M (codec incluido) | No disponible | Turco | CC-BY-4.0 | Hugging Face, GitHub, demo en Spaces |
| FreyaTTS-small | No disponible | No disponible | Turco | No disponible | Público (mencionado en evaluación) |
| Piper (tr_TR-dfki-medium) | No disponible | No disponible | Turco | No disponible | Público (mencionado en evaluación) |
| XTTS-v2 | No disponible | No disponible | Multilingüe | No disponible | Público (mencionado en evaluación) |

No se dispone de datos de rendimiento numérico comparativo en la información proporcionada, solo la figura cualitativa de velocidad frente a WER.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se ha entrenado para otros idiomas.
- Las voces integradas son sintéticas, diseñadas a partir de descripciones textuales, no grabaciones de personas reales; su uso debe ser consciente de ello.
- La clonación de voz puede plantear riesgos éticos y legales (suplantación de identidad); se recomienda obtener consentimiento y cumplir la normativa aplicable.
- Riesgo de alucinación en la síntesis: el modelo puede producir pronunciaciones incorrectas o artefactos en palabras poco frecuentes, siglas o números no normalizados.
- Sin el paquete pocket-tts-turkish, es necesario escribir los números como palabras, generar una frase a la vez, empezar cada frase con minúscula y usar una referencia de voz que termine entre dos palabras; el paquete automatiza estas tareas.
- No se dispone de información sobre sesgos específicos más allá de los derivados de los datos de entrenamiento del modelo base.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre el uso de las voces clonadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que es un artefacto recién archivado sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/pocket-tts-turkish
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Fuente original: https://huggingface.co/wite-tech/pocket-tts-turkish
- Demo en Spaces: https://huggingface.co/spaces/wite-tech/pocket-tts-turkish
- Repositorio GitHub: https://github.com/witetech/pocket-tts-turkish
- Plataforma VeriPazarı: https://veripazari.com.tr
- Paper de referencia (arxiv:2509.06926): no se proporciona enlace directo en la información disponible.
