# Trelis/speaker-separation-1

## Resumen

Trelis Speaker Separation 1 es un modelo de separación de hablantes (speaker separation) desarrollado por Trelis, publicado bajo licencia Apache 2.0. Resuelve el problema de aislar las voces individuales de una mezcla de audio mono con múltiples hablantes, sin necesidad de pistas de referencia externas ni marcas temporales manuales. Es relevante ahora porque ofrece separación nativa a 48 kHz (frente a los 24 kHz habituales en la categoría) y funciona con un número variable de hablantes (de 1 a N) en 9 idiomas.

Arquitectura híbrida: un encoder dividido basado en `facebook/w2v-bert-2.0` de 24 capas, un puente de flow matching (RoPE-Conformer + DiT) destilado a 4 pasos sin CFG, y un decodificador `AudioVAE V2` congelado que genera audio a 48 kHz. El modelo tiene aproximadamente 638,8 millones de parámetros (pesos completos según metadatos del Hub) y un repositorio de 8,4 GB que incluye los pesos del encoder, el puente y el decodificador en formato safetensors.

Su interés práctico está en el pipeline de diarización automática integrado: en tiempo de inferencia detecta los hablantes presentes en la propia mezcla, extrae hasta 3 segundos de voz en solitario de cada uno como referencia de timbre y condiciona las ramas de separación con esa referencia. Esto elimina la necesidad de clips de enrolamiento, algo que sí requieren muchos sistemas de extracción de hablante objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder split w2v-bert-2.0 (24 capas) + puente flow matching RoPE-Conformer/DiT + decodificador AudioVAE V2 |
| Parametros totales | 638.772.865 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa grabaciones completas para diarización; no se especifica ventana máxima) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en, es, pt, fr, de, zh, ja, ar, hi (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `audiovae.safetensors`) |

## Arquitectura y entrenamiento

El encoder es una versión dividida de `facebook/w2v-bert-2.0`: las capas 0 a 11 codifican la mezcla mono una sola vez y las capas 12 a 23 se ramifican por hablante, condicionadas por probabilidades suaves de actividad de hablante a 12,5 Hz (Silence, Target, Non-target, Overlap) y por una referencia de voz autoextraída. En la capa 18 se introduce una atención cruzada entre hablantes (CS-MHA) que coordina conjuntamente los tramas solapadas de todos los hablantes.

La referencia de voz se obtiene en inferencia mediante diarización de la grabación completa con `nvidia/Nemotron-3-Diarization`, que identifica tramas limpias en solitario (`p_target > 0.55`, `max_other < 0.15`) y extrae hasta 3 segundos de habla por hablante en un latente de timbre; si un hablante tiene menos de 0,96 s de habla en solitario, el sistema recurre a condicionamiento puramente soft-STNO. El puente generativo es un flow matching de transporte óptimo (RoPE-Conformer de 48,8 M + AdaLN DiT) destilado de un profesor de 8 pasos a 4 pasos sin CFG (`cfg_scale=1.0`), con pérdida perceptual log-STFT multirresolución y regularización explícita de energía de silencio. Decodifica latentes de 25 Hz × 64 dimensiones directamente a 48 kHz mediante el `AudioVAE V2` congelado de `openbmb/VoxCPM2`, sin post-gate heurístico de supresión de inactividad. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Separación de hablantes de 1 a N en una mezcla mono, con salida de pistas por hablante a 48 kHz nativo sin pérdida.
- Funcionamiento sin pistas del llamador: no requiere clips de enrolamiento ni marcas temporales manuales.
- Diarización automática integrada para identificar y extraer referencias de timbre de cada hablante.
- Extracción de hablante objetivo (target-speaker extraction), con la posibilidad opcional de suministrar turnos de hablante o prompts de voz personalizados.
- Soporte multilingüe en 9 idiomas: inglés, español, portugués, francés, alemán, chino mandarín, japonés, árabe e hindi.
- Supresión de hablantes solapados (overlap partner suppression) y control de fugas fantasma en escenarios de un solo hablante.
- Salida de audio a audio (pipeline `audio-to-audio`), con decodificación a 48 kHz.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distinto de la separación.

## Casos de uso

- Transcripción de reuniones multipartícipe: separar cada voz antes de pasarla a un sistema ASR permite obtener transcripciones etiquetadas por hablante con menor WER en escenarios de solapamiento; el modelo reporta un 10,4 % de wrong-track rate en reuniones lejanas difíciles.
- Atención al cliente y análisis de llamadas: en llamadas dúplex reales en 9 idiomas el modelo logra un macro WER del 9,8 %, lo que lo hace adecuado para separar agente y cliente antes de analítica de calidad o cumplimiento.
- Producción de audio y podcasting: aislar voces de una grabación mono con ruido de fondo o conversaciones cruzadas para remezclar pistas limpias a 48 kHz sin pérdida.
- Investigación en diarización y ASR: generar pistas de referencia por hablante en corpus como AMI/ICSI (cpWER del 9,61 % y residuo en solitario de -47,1 dB) para evaluar sistemas posteriores.
- Accesibilidad y subtitulado: separar hablantes en contenido audiovisual multilingüe para subtitulado con atribución de voz.
- Forense y análisis de grabaciones: extraer la voz de un hablante concreto de una mezcla lejana con alta supresión del interlocutor (-21,6 dB en estudios no vistos).
- Preprocesado para modelos de voz: limpiar mezclas antes de clonación de voz, TTS o reconocimiento biométrico, aprovechando la referencia de timbre autoextraída.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin pistas del llamador; menor es mejor):

| Benchmark | Metrica | Trelis (Apache-2.0, 48 kHz) | MT-Sidon (CC-BY-NC-4.0, 24 kHz) | FastDialogueSidon-v2 (Apache-2.0, 24 kHz) |
|---|---|---:|---:|---:|
| Llamadas dúplex reales, 9 idiomas | Macro WER | 9,8 % | 22,3 % | 26,8 % |
| Estudio no visto, 9 idiomas | Macro WER | 6,4 % | 8,7 % | 13,8 % |
| Estudio no visto, 9 idiomas | Supresión de interlocutor solapado | -21,6 dB | -20,2 dB | -13,1 dB |
| Reuniones lejanas difíciles | Wrong-track rate | 10,4 % | 17,4 % | 15,1 % |
| Reuniones lejanas difíciles | Noise blast rate | 0,26 % | 4,73 % | 10,33 % |
| Llamadas limpias de 2 hablantes | Wrong-track rate (baseline) | 0,27 % | 0,27 % | 0,44 % |
| AMI/ICSI reuniones lejanas (CC-BY-4.0) | cpWER humano / residuo en solitario | 9,61 % / -47,1 dB | N/A | 10,02 % / -24,4 dB |
| Controles negativos de 1 hablante | Fuga fantasma en pista vacía | 0,20 % | 0,05 % | 2,69 % |

Ganancias por idioma frente a MT-Sidon en estudio no visto: mandarín 7,3 % vs 31,9 %, hindi 6,9 % vs 13,2 %, portugués en dúplex real 5,3 % vs 15,3 %, alemán en dúplex real 4,1 % vs 6,8 % y árabe en dúplex real 30,9 % vs 130,9 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 638,8 M de parámetros en safetensors FP32/FP16 el peso del encoder y el puente ronda los 1,3-2,6 GB, más el decodificador AudioVAE V2 incluido en el repositorio de 8,4 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 8-16 GB de VRAM (RTX 4090, RTX 3090, A10) debería ser suficiente, aunque no hay cifras oficiales de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: pesos safetensors para servir offline; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este pipeline de audio). El autor ofrece una API alojada en trelis.com.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frecuencia | Licencia | Disponibilidad | Rendimiento (macro WER 9 idiomas, llamadas reales) |
|---|---|---|---|---|---|
| Trelis Speaker Separation 1 | 638,8 M | 48 kHz nativo; sin ventana documentada | Apache 2.0 | Pesos en HF + API alojada | 9,8 % |
| MT-Sidon | no disponible | 24 kHz | CC-BY-NC-4.0 | Referencia de investigación | 22,3 % |
| FastDialogueSidon-v2 | no disponible | 24 kHz | Apache 2.0 | Pesos abiertos | 26,8 % |

Trelis destaca por su licencia Apache 2.0, su frecuencia nativa de 48 kHz y su funcionamiento sin pistas del llamador; MT-Sidon obtiene mejores cifras de fuga fantasma en controles de un solo hablante (0,05 % vs 0,20 %) pero su licencia no comercial limita el uso en producción.

## Limitaciones y advertencias

- El árabe en llamadas dúplex reales sigue mostrando un WER elevado (30,9 %), aunque muy inferior al de la referencia (130,9 %).
- En controles negativos de un solo hablante, la fuga fantasma (0,20 %) es superior a la de MT-Sidon (0,05 %); conviene validar este escenario antes de desplegar en producción.
- La diarización automática depende de `nvidia/Nemotron-3-Diarization`, cuya licencia (NVIDIA Open Model License) es distinta de la Apache 2.0 del modelo principal; hay que revisar sus términos para uso comercial.
- Si un hablante tiene menos de 0,96 s de habla en solitario, el sistema pierde la referencia de timbre y recurre a condicionamiento soft-STNO, lo que puede degradar la separación.
- Riesgo de alucinación de voz en pistas vacías o de confundir hablantes en solapamientos severos; el wrong-track rate del 10,4 % en reuniones lejanas difíciles lo refleja.
- No se documentan sesgos demográficos, de acento o de género; conviene evaluar con datos propios.
- No hay datos publicados sobre cuantización, latencia, consumo de VRAM ni longitud máxima de audio procesable.
- El modelo es específico de separación de hablantes; no realiza ASR, traducción ni otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/speaker-separation-1
- API alojada y demo: https://trelis.com/api/speaker-separation/
- Encoder base `facebook/w2v-bert-2.0`: https://huggingface.co/facebook/w2v-bert-2.0
- Decodificador `openbmb/VoxCPM2` (AudioVAE V2): https://huggingface.co/openbmb/VoxCPM2
- Diarizador `nvidia/Nemotron-3-Diarization`: https://huggingface.co/nvidia/Nemotron-3-Diarization
