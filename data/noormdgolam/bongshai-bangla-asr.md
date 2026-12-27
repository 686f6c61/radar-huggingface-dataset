# noormdgolam/bongshai-bangla-asr

## Resumen

Bongshai Bangla ASR es un modelo de reconocimiento automático del habla (ASR) especializado en bengalí, desarrollado por el usuario noormdgolam a partir del modelo base bengaliAI/tugstugi_bengaliai-asr_whisper-medium. Su particularidad es que ha sido ajustado específicamente para reconocer audio telefónico, simulando condiciones de banda estrecha (8 kHz, mu-law, ruido y cortes) mediante aumentación de datos sobre el corpus SUBAK.KO de Bangladesh. El objetivo es ofrecer transcripción gratuita y utilizable comercialmente (licencia Apache-2.0) para bengalí en entornos de telefonía.

El modelo parte de la arquitectura Whisper medium (transformer encoder-decoder de OpenAI) con 763.857.920 parámetros totales y se ajusta mediante LoRA de rango 32 aplicado a los pesos con una fuerza de 0.5. El entrenamiento se realizó sobre 46 horas de habla procesadas en 120 minutos en una GPU Tesla T4. La ventana de contexto no aparece especificada en la información disponible, aunque el autor recomienda usar chunk_length_s=30 en el pipeline de transformers.

Es relevante ahora porque cubre un hueco poco atendido: ASR bengalí de calidad aceptable en condiciones telefónicas, con licencia permisiva y con mejoras medibles frente al modelo base en todos los conjuntos de prueba evaluados, incluyendo audio de Bangladesh e India y condiciones simuladas de teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (transformer encoder-decoder) con ajuste LoRA rango 32 |
| Parametros totales | 763.857.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio procesada en fragmentos de 30 s segun el ejemplo de uso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (vía transformers) |

## Arquitectura y entrenamiento

El modelo se basa en bengaliAI/tugstugi_bengaliai-asr_whisper-medium, un Whisper medium adaptado al bengalí por la comunidad bengaliAI (tugstugi), a su vez derivado de OpenAI Whisper. Sobre esa base se aplica un ajuste LoRA de rango 32, que se integra en los pesos con una fuerza de 0.5, seleccionada por ser la mejor que no degrada el habla fuera de dominio. La arquitectura subyacente es un transformer encoder-decoder de 763.857.920 parámetros, con el pipeline estándar de Whisper para transcripción.

El entrenamiento usó únicamente habla nativa de estudio de SUBAK.KO (SUST, Bangladesh, CC BY 4.0). Se excluyeron frases con nombres, números o direcciones. La mitad de los clips se transformaron en audio telefónico y una quinta parte recibió ruido. El total de habla procesada fue de 46 horas en 120 minutos sobre una Tesla T4. No se han documentado técnicas adicionales como RLHF, DPO o decodificación especulativa en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en bengalí (alfabeto bengalí sin puntuación).
- Reconocimiento optimizado para audio telefónico simulado (banda estrecha, 8 kHz, mu-law, ruido, cortes).
- Manejo de números escritos como palabras en la transcripción.
- Integración con el pipeline automatic-speech-recognition de transformers (chunk_length_s=30 soportado).
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Capacidades de tool calling, agentes, visión, audio más allá de ASR o modos de pensamiento: no disponibles.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está ajustado para audio telefónico y puede procesar conversaciones transcritas en bengalí, aunque debería validarse con llamadas reales antes de producción.
- Sistemas de telefonía IVR en Bangladesh: permite convertir voz de usuario en texto para enrutamiento automático en centros de contacto, aprovechando la licencia Apache-2.0 para uso comercial.
- Generación de subtítulos para contenido de voz bengalí grabado en condiciones de estudio (SUBAK.KO), con WER de 12.8 en el conjunto de prueba.
- Investigación en ASR bengalí: sirve como punto de partida reproducible (código y tests públicos en GitHub) para comparar mejoras en condiciones telefónicas.
- Anonimización y análisis de audio: al excluir del entrenamiento frases con datos personales, reduce el riesgo de filtrar información sensible en transcripciones, aunque no lo garantiza.
- Aplicaciones de accesibilidad para hablantes de bengalí: conversión de notas de voz en texto en dispositivos con GPU modesta, aprovechando el tamaño medium.
- Herramientas internas de transcripción de reuniones o entrevistas en bengalí, procesando audios fragmentados en ventanas de 30 segundos.

## Benchmarks y rendimiento

| Habla de prueba | Sonido | Clips | WER antes | WER despues | CER antes | CER despues | Resultado |
|---|---|---|---|---|---|---|---|
| Lectura de estudio, Bangladesh (SUBAK.KO test) | original | 400 | 16.4 | 12.8 | 4.2 | 2.8 | mejor |
| Lectura de estudio, Bangladesh (SUBAK.KO test) | telefono | 400 | 18.6 | 14.6 | 5.3 | 3.6 | mejor |
| Frases de noticias leidas, India (FLEURS) | original | 400 | 13.3 | 12.2 | 2.8 | 2.6 | mejor |
| Frases de noticias leidas, India (FLEURS) | telefono | 400 | 16.2 | 14.8 | 4.3 | 3.9 | mejor |
| Preguntas habladas, Bangladesh (Simple Voice Questions) | original | 400 | 16.7 | 15.4 | 3.7 | 3.3 | mejor |
| Preguntas habladas, Bangladesh (Simple Voice Questions) | telefono | 400 | 24.5 | 23.7 | 8.2 | 7.7 | sin diferencia segura |

"Mejor" indica que el intervalo del 95 % de la diferencia queda a un lado de cero. Los clips de prueba no se usaron para entrenar. La fila de SUBAK.KO comparte proyecto con los datos de entrenamiento y debe leerse como mejor caso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es 1.5 GB, lo que orienta sobre el espacio en disco pero no sobre VRAM exacta.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4, por lo que una GPU con al menos ese perfil es razonable; no se especifican más.
- ¿Cabe en GPU de consumo?: no disponible; con 763M parámetros es plausible en GPU consumer de gama media-alta, pero no hay dato confirmado.
- Opciones de despliegue: transformers (vía pipeline automatic-speech-recognition), endpoints del Hub; vLLM, llama.cpp, Ollama o TGI no están mencionados.
- Latencia y throughput: 46 horas de habla procesadas en 120 minutos de entrenamiento en T4; no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bongshai Bangla ASR | 763.857.920 | no disponible | WER 12.8–23.7 según conjunto | Apache-2.0 | Hugging Face |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | no disponible en la info | no disponible | referencia "antes" en los mismos tests (WER 13.3–24.5) | Apache-2.0 | Hugging Face |
| Otros modelos ASR bengalí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las filas telefónicas se midieron sobre audio telefónico generado por programa, no sobre llamadas reales.
- Dialectos, código mezclado bengalí-inglés, varias personas hablando a la vez y silencios largos no se han medido.
- Los modelos Whisper pueden alucinar palabras no dichas, especialmente en silencios.
- El método de enseñanza del modelo base no se puede verificar por completo; depende de la descripción de sus creadores.
- Riesgo de sesgo derivado del corpus de entrenamiento (SUBAK.KO, habla de estudio de Bangladesh) y de los datos del modelo base.
- Para decisiones sobre dinero, salud o derecho, debe revisar una persona la transcripción.
- Es necesario informar a las personas cuando se graba o transcribe su voz.
- La fila de SUBAK.KO en benchmarks corresponde al mejor caso por compartir proyecto con el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noormdgolam/bongshai-bangla-asr
- Modelo base: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Dataset de evaluación: https://huggingface.co/datasets/meetkai/bengali-asr-eval
- Dataset de voces (retroalimentación): https://huggingface.co/datasets/noormdgolam/bongshai-bangla-voices
- Repositorio GitHub: https://github.com/noormdgolam/bongshai-bangla-asr
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- ffmpeg: https://ffmpeg.org
- Paper SUBAK.KO: Speech Communication 136 (2022), doi:10.1016/j.specom.2021.12.004
