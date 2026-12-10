# sil-ai/wav2vec2-bloom-speech-mam

## Resumen

wav2vec2-bloom-speech-mam es un modelo de reconocimiento automático del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics, organización conocida por sus herramientas lingüísticas como FieldWorks y sus corpus de lenguas minoritarias). Está construido sobre la arquitectura wav2vec2 de Meta y afinado específicamente para el mam, una lengua mayense hablada en Guatemala por unas 500.000 personas. El modelo forma parte del proyecto Bloom Speech, una iniciativa de SIL AI para dotar de tecnología del habla a lenguas con pocos recursos digitales.

El modelo resuelve el problema de la transcripción automática de audio en mam, una lengua para la que prácticamente no existen sistemas ASR comerciales. Se distribuye a través de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones de uso antes de descargarlo. El repositorio ocupa 3,8 GB, coherente con un modelo wav2vec2 de tamaño base o large en precisión completa.

Es relevante porque ejemplifica el esfuerzo por reducir la brecha digital en lenguas minoritarias mediante adaptación de arquitecturas preentrenadas multilingües, y porque su model card publica métricas concretas (WER y CER) sobre un conjunto de test específico, lo que permite evaluar su utilidad real antes de integrarlo en un pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + atención, preentrenado auto-supervisado y afinado para ASR) |
| Parametros totales | no disponible (el tamaño del repo, 3,8 GB, sugiere una variante base o large en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (wav2vec2 procesa ventanas de audio; la longitud efectiva depende del padding y del frame rate, típicamente ~20 ms por frame) |
| Tipos de cuantizacion | no disponible (el repo no documenta variantes cuantizadas; al ser un modelo de audio, la cuantización a 8 bits es posible pero no está publicada) |
| Idiomas soportados | mam (lengua mayense de Guatemala) |
| Licencia | other (licencia personalizada; acceso gated con condiciones que deben aceptarse) |
| Formato de pesos | safetensors / pytorch (repositorio de transformers; el peso principal se distribuye en formato PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: un extractor de características convolucional que convierte la forma de onda de audio en una secuencia de representaciones latentes, seguido de un transformer que modela dependencias temporales y una cabeza de clasificación CTC para producir transcripciones. El preentrenamiento original de wav2vec2 es auto-supervisado (predicción de representaciones enmascaradas sobre audio sin etiquetar), y el afinamiento se realiza con pares audio-transcripción mediante pérdida CTC.

El entrenamiento específico se realizó sobre el dataset bloom_speech, en su subconjunto `mam`, según indica la model card. No se dispone de información sobre el número exacto de horas de audio, la composición del corpus, si hubo aumentación de datos, ni si se aplicaron técnicas de regularización como SpecAugment. Tampoco se documenta si el punto de partida fue un checkpoint multilingüe (por ejemplo, XLS-R) o un wav2vec2 base en inglés. La model card indica que el modelo fue generado con `Trainer` de Hugging Face (tag `generated_from_trainer`), lo que sugiere un flujo de afinamiento estándar sin innovaciones técnicas adicionales documentadas.

## Capacidades

- Reconocimiento automático del habla en lengua mam: transcribe audio a texto en ortografía mam.
- Salida CTC a nivel de carácter o subpalabra, dependiendo del tokenizador configurado en el checkpoint.
- Procesamiento de audio de duración variable, sujeto a la ventana efectiva del modelo y a la memoria disponible.
- Integración con la librería `transformers` mediante la pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al mam; no se declaran otros idiomas.

## Casos de uso

- Transcripción de entrevistas y testimonios en mam: el modelo permite convertir grabaciones de campo en texto digital, lo que facilita su análisis lingüístico y su archivo. Es adecuado porque está afinado específicamente sobre el subconjunto mam del corpus Bloom Speech.
- Documentación y preservación lingüística: investigadores y comunidades pueden transcribir corpus orales para crear materiales didácticos, diccionarios o archivos digitales, reduciendo el trabajo manual de transcripción.
- Subtitulado de vídeos y materiales audiovisuales en mam: integrado en un pipeline de post-procesado, el modelo genera transcripciones que luego se revisan y se sincronizan con el vídeo.
- Atención ciudadana o servicios públicos en comunidades mayenses: permite transcribir consultas orales para su enrutamiento o registro, aunque requiere revisión humana por el WER de partida.
- Investigación en lingüística computacional de lenguas mayenses: sirve como línea base para comparar futuros modelos y para estudiar el rendimiento de wav2vec2 en lenguas de bajos recursos.
- Pre-anotación en proyectos de anotación manual: el modelo genera borradores de transcripción que los anotadores corrigen, acelerando el proceso frente a la transcripción desde cero.
- Evaluación de calidad de audio en entornos con ruido: al conocer su WER de referencia, se puede usar para detectar segmentos problemáticos en grabaciones de campo antes de enviarlas a revisión.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Bloom Speech mam (test) | WER | 30,23 |
| Bloom Speech mam (test) | CER | 7,87 |

No se han publicado en la información disponible resultados comparativos con otros modelos ASR para mam (por ejemplo, Whisper o XLS-R afinados), ni métricas desagregadas por hablante, dominio o condición acústica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; para un wav2vec2 de tamaño base en fp32 se requieren típicamente entre 1 y 2 GB, y para una variante large entre 3 y 6 GB, dependiendo de la longitud del audio y del batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp32; una RTX 3060, RTX 4090, A100 o H100 son suficientes y de sobra para este tipo de modelo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), aunque el dato exacto no está documentado.
- Opciones de despliegue: pipeline de `transformers`, `torchaudio`, y potencialmente `onnxruntime` si se exporta; no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI (estas herramientas están orientadas a modelos de lenguaje, no a ASR wav2vec2).
- Latencia y throughput: no disponibles. El rendimiento dependerá de la GPU, del tamaño del lote y de la duración del audio; wav2vec2 procesa audio en tiempo casi real o más rápido en GPU modernas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sil-ai/wav2vec2-bloom-speech-mam | wav2vec2 | mam | ventana dependiente de memoria | other (gated) | Hugging Face, acceso restringido |
| openai/whisper-small | Transformer encoder-decoder | multilingüe (99 idiomas, incluido mam de forma marginal) | 30 s por ventana | MIT | Hugging Face, abierto |
| facebook/wav2vec2-large-xlsr-53 | wav2vec2 | 53 idiomas (no incluye mam de forma nativa) | ventana dependiente de memoria | Apache 2.0 | Hugging Face, abierto |
| facebook/mms-1b-all | wav2vec2 adaptado | más de 1.100 idiomas (incluye lenguas mayenses según cobertura) | ventana dependiente de memoria | CC-BY-NC 4.0 | Hugging Face, abierto con restricción no comercial |

No se dispone de métricas comparativas directas (WER/CER) entre estos modelos sobre el mismo conjunto de test mam, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El WER de 30,23 % en el conjunto de test indica que aproximadamente una de cada tres palabras se transcribe incorrectamente; no es adecuado para producción sin revisión humana.
- El CER de 7,87 % es más bajo, lo que sugiere que los errores afectan a palabras completas más que a caracteres individuales, pero sigue siendo alto para uso automatizado.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus específico, puede tener peor rendimiento en variedades dialectales del mam, hablantes con acento no representado, audio con ruido o grabaciones telefónicas.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como sustituciones o inserciones de palabras plausibles pero incorrectas, especialmente en segmentos con baja relación señal-ruido.
- Limitaciones de contexto: la ventana efectiva de wav2vec2 es limitada; audios largos deben segmentarse, y la segmentación puede introducir errores en los límites.
- Restricciones de licencia: la licencia es "other" y el acceso es gated; es imprescindible revisar las condiciones de uso antes de emplearlo comercialmente, ya que pueden existir restricciones específicas para uso comercial o para redistribución.
- El modelo solo soporta mam; no debe esperarse transferencia a otras lenguas mayenses sin afinamiento adicional.
- La model card no documenta el proceso de entrenamiento en detalle (horas de audio, composición del corpus, hiperparámetros), lo que dificulta la reproducibilidad.
- El repositorio no incluye variantes cuantizadas ni formatos optimizados para despliegue en CPU, lo que puede limitar su uso en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-mam
- Dataset bloom_speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organización SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Documentación de la pipeline de ASR de transformers: https://huggingface.co/docs/transformers/tasks/asr
