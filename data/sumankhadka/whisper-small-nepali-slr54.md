# sumankhadka/whisper-small-nepali-slr54

## Resumen

Whisper Small Nepali SLR54 es un ajuste fino del modelo `openai/whisper-small` de OpenAI, especializado en reconocimiento automático del habla (ASR) en nepalí con salida en escritura devanagari. Lo desarrolla sumankhadka en el marco del proyecto Nepali Voice Lab, una iniciativa de investigación abierta centrada en tecnologías del habla para nepalí. El modelo parte de la arquitectura transformer encoder-decoder de Whisper, con 241,7 millones de parámetros totales, y se ha entrenado sobre aproximadamente 8 horas de habla leída del corpus OpenSLR SLR54 (shard 0).

El problema que resuelve es concreto: Whisper en modo zero-shot falla estrepitosamente en nepalí, con tasas de error por palabra superiores al 200 % y salidas en bucle o en escritura latina. Este ajuste fino reduce el WER al 36,8 % y el CER al 10,3 % sobre un conjunto de test con hablantes no vistos, eliminando por completo los bucles de decodificación. Es relevante como línea base reproducible y abierta para ASR en nepalí, un idioma con recursos limitados, y como punto de partida para quien quiera ampliar el entrenamiento con más shards del corpus.

Se trata de un modelo pequeño y ligero, entrenado en una única GPU T4 en 77 minutos, lo que lo hace accesible para experimentación. No obstante, el propio autor lo presenta explícitamente como una línea base de investigación, no como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (límite nativo de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-small`, un transformer encoder-decoder con 244 M de parámetros diseñado originalmente por OpenAI para ASR multilingüe y traducción de voz. Se mantiene la tokenización y el vocabulario originales de Whisper, con el token de idioma `ne` y la tarea `transcribe` fijados durante la inferencia. La entrada de audio se procesa en ventanas de 30 segundos a 16 kHz mono.

El entrenamiento se realizó sobre el shard 0 del corpus OpenSLR SLR54 (habla leída, aproximadamente 8,1 horas de entrenamiento con 8.270 enunciados de 435 hablantes). Los splits se asignaron por hablante mediante hash estable (80/10/10), garantizando que ningún hablante de test aparezca en entrenamiento. Se ejecutaron 2.000 pasos (unas 3,9 épocas) con batch de 16, AdamW, learning rate 1e-5, schedule lineal, 200 pasos de warmup, precisión mixta fp16 y gradient checkpointing, todo en una NVIDIA T4 durante 77 minutos. La selección del checkpoint se hizo por menor CER de validación (evaluado cada 500 pasos sobre 300 enunciados). No se menciona RLHF ni DPO; es un ajuste supervisado estándar con cross-entropy sobre transcripciones. El CER de validación seguía mejorando en el último checkpoint, lo que sugiere que ampliar los datos sería la vía más prometedora.

## Capacidades

- Transcripción de voz a texto en nepalí con salida en devanagari.
- Reconocimiento de habla leída y claramente articulada de un solo hablante.
- Procesamiento de audio en ventanas de 30 segundos; para grabaciones más largas se usa `chunk_length_s=30` en el pipeline.
- Manejo de audio remuestreado automáticamente a 16 kHz mono por el pipeline de transformers.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingüe limitada al nepalí (el modelo base es multilingüe, pero el ajuste fino está orientado a `ne`).
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz cortas en nepalí: el modelo está entrenado con enunciados de unos 3,5 segundos, por lo que es adecuado para mensajes breves y claros grabados por un único hablante.
- Prototipado de asistentes de voz para nepalí: sirve como componente ASR en una primera versión de un asistente, con la advertencia de que requiere revisión humana en entornos reales.
- Investigación en ASR de bajos recursos: línea base reproducible para comparar técnicas de aumento de datos, ajuste fino o modelos posteriores en nepalí.
- Generación de transcripciones preliminares para subtitulado: útil para obtener un borrador rápido que después se corrige manualmente, dado el CER del 10,3 % en condiciones controladas.
- Evaluación comparativa de modelos ASR en nepalí: permite medir la mejora frente a Whisper zero-shot, que falla con WER superiores al 200 %.
- Docencia y experimentación: al entrenarse en una sola T4 en 77 minutos, es un ejemplo práctico y asequible de ajuste fino de Whisper para un idioma específico.
- Indexación y búsqueda de audio: transcripción de archivos de voz cortos para hacerlos buscables por texto, asumiendo revisión posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de OpenSLR SLR54 (shard 0, split por hablante, 703 enunciados de 39 hablantes no vistos). Métricas normalizadas.

| Modelo | WER test | CER test | Salidas en bucle | Enunciados con coincidencia exacta |
|---|---|---|---|---|
| `openai/whisper-tiny` (zero-shot) | 213,1 % | 152,1 % | 2,7 % | 0 % |
| `openai/whisper-small` (zero-shot) | 243,5 % | 134,1 % | 9,5 % | 0,6 % |
| **este modelo** | **36,8 %** | **10,3 %** | **0 %** | **34,3 %** |

Desglose de métricas del modelo (estricto frente a normalizado):

| Normalización | WER | CER |
|---|---|---|
| Estricta | 36,93 % | 10,29 % |
| Normalizada | 36,79 % | 10,26 % |

Evolución durante el entrenamiento (validación):

| Paso | Train loss | Val loss | Val WER | Val CER |
|---|---|---|---|---|
| 500 | 0,273 | 0,247 | 47,2 % | 13,3 % |
| 1000 | 0,142 | 0,205 | 40,3 % | 11,2 % |
| 1500 | 0,066 | 0,198 | 35,2 % | 9,7 % |
| 2000 | 0,028 | 0,203 | 34,1 % | 9,5 % |

Velocidad de inferencia: 43 minutos de audio de test transcritos en 3,4 minutos en una T4 (factor de tiempo real 0,08).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 241,7 M de parámetros; en fp16 ocupa aproximadamente 0,5 GB de pesos, y con overhead de activaciones y decodificación se puede ejecutar cómodamente en GPUs con 4 GB o más.
- GPU recomendadas: NVIDIA T4 (usada por el autor), RTX 3060, RTX 4090, A100, H100; cualquier GPU con soporte fp16 es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: pipeline de `transformers`, vLLM, TGI, llama.cpp (si se convierte a GGUF, aunque no se proporciona ese formato), Ollama mediante conversión.
- Latencia y throughput: factor de tiempo real de 0,08 en T4, es decir, unas 12,6 veces más rápido que el tiempo real con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (SLR54 shard 0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 241,7 M | 30 s de audio | 36,8 % | CC BY-SA 4.0 | Hugging Face |
| `openai/whisper-small` (zero-shot) | 241,7 M | 30 s de audio | 243,5 % | Apache-2.0 | Hugging Face |
| `openai/whisper-tiny` (zero-shot) | 39 M | 30 s de audio | 213,1 % | Apache-2.0 | Hugging Face |
| `openai/whisper-small` ajustado a otros idiomas | 241,7 M | 30 s de audio | no disponible | Apache-2.0 | Hugging Face |

La comparación directa con otros ajustes finos de Whisper para nepalí no está disponible en la información proporcionada. Los datos de Whisper zero-shot proceden de la propia model card y se evaluaron sobre el mismo conjunto de test.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con frases leídas cortas (unos 3,5 s) grabadas mediante crowdsourcing; se esperan tasas de error mayores en habla conversacional, audio largo, grabaciones ruidosas, cambio de código con inglés y dialectos poco representados en SLR54.
- Números hablados: a veces se escriben como dígitos (por ejemplo, «चार» → «४») o se transcriben mal, porque las transcripciones de SLR54 son inconsistentes entre dígitos y palabras.
- Errores residuales típicos: consonantes confundibles y longitud vocálica (ख/क, थ/त, ई/इ), por ejemplo «महानिरीक्षक» → «महानिरिक्षक», y divisiones o fusiones en límites de palabra.
- Variación entre hablantes: el CER de test por hablante oscila entre el 3,1 % y el 24,6 % (mediana 10,3 %).
- Escala limitada: solo se usó 1 de los 16 shards de SLR54 (unas 8 h); es una línea base, no un sistema de producción.
- No apto para transcripción de alto riesgo (médica, legal, emergencias) sin revisión humana.
- Las puntuaciones proceden de un split por hablante propio del proyecto y no son directamente comparables con cifras publicadas sobre otros conjuntos de test en nepalí.
- Licencia CC BY-SA 4.0: exige atribución y compartir las adaptaciones bajo la misma licencia; conviene revisar las obligaciones antes de un uso comercial.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente en silencios o ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumankhadka/whisper-small-nepali-slr54
- Modelo base: https://huggingface.co/openai/whisper-small
- Corpus OpenSLR SLR54: https://www.openslr.org/54/
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Referencia del corpus (Kjartansson et al., SLTU 2018): incluida en la model card
- Repositorio de transformers: https://github.com/huggingface/transformers
