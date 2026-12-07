# shenasa/w2v-bert-2.0-persian-colloquial-ctc

## Resumen

El modelo `shenasa/w2v-bert-2.0-persian-colloquial-ctc` es un sistema de reconocimiento automático del habla (ASR) para persa coloquial, desarrollado por el autor independiente shenasa. Se construye mediante fine-tuning del encoder multilingüe w2v-BERT 2.0 de Facebook (605,7 millones de parámetros) con una cabeza CTC y un vocabulario de caracteres, sobre un corpus reducido de habla leída coloquial (130 enunciados) combinado con 15,8 horas de habla de radio verificada por consenso. El modelo acompaña al artículo *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación).

La relevancia del modelo reside en su enfoque específico sobre el persa coloquial, un registro infrarepresentado en los corpus ASR al uso, que suelen centrarse en habla formal o leída. El autor documenta explícitamente el fenómeno de filtración de prompts (prompt leakage) y el uso de datos de radio verificados mediante consenso como estrategia para mitigarlo. El modelo se publica como release de investigación, sin garantías para producción.

La arquitectura es un transformer basado en w2v-BERT 2.0 con decodificación CTC voraz, sin puntuación ni modelo de lenguaje externo. Está disponible en dos revisiones: `main` (datos propios + 15,8 h de radio, el mejor modelo del artículo) y `ours-plus-5h` (datos propios + 5 h de radio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer w2v-BERT 2.0 (encoder) + cabeza CTC con adaptador y vocabulario de caracteres |
| Parametros totales | 605.752.201 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de audio de hasta ~30 s) |
| Tipos de cuantizacion | Pesos almacenados en fp16; cuantizaciones adicionales no documentadas |
| Idiomas soportados | Persa (fa), con foco en registro coloquial |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe w2v-BERT 2.0 de Facebook (600M parámetros), un transformer preentrenado con objetivos combinados de predicción contrastiva y enmascarada sobre audio multilingüe. Sobre este encoder se añade un adaptador y una cabeza de clasificación CTC con vocabulario de caracteres persas. La decodificación es CTC voraz (greedy), sin modelo de lenguaje ni puntuación, y el modelo escribe los prefijos verbales (mi-, nemi-) unidos al verbo.

El entrenamiento combina 130 enunciados de habla leída coloquial (split de prompts no vistos, repetidos 5 veces) con habla de radio verificada por consenso del corpus Hamtech (dataset `shenasa/persian-radio-verified-asr`). La revisión `main` incorpora 15,8 h de radio; la rama `ours-plus-5h` incorpora 5 h. Las etiquetas de radio están verificadas por máquina (6,9 % de WER frente a corrección humana en 300 clips), no son transcripciones humanas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en persa coloquial, con salida a nivel de carácter.
- Transcripción de habla leída, habla de radio y habla espontánea (con degradación en esta última).
- Manejo de prefijos verbales coloquiales (mi-, nemi-) unidos al verbo.
- Procesamiento de clips de audio de hasta aproximadamente 30 segundos.
- Inferencia en CPU viable (RTF de 1,73 en 2 vCPU con fp32).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio de entrada más allá de ASR, ni modo thinking.
- No genera puntuación ni mayúsculas; salida sin normalización ortotípica automática.

## Casos de uso

- Transcripción de archivos de radio persa: el modelo está entrenado específicamente con 15,8 h de habla de radio verificada, lo que lo hace adecuado para digitalizar emisiones y archivos sonoros en registro coloquial.
- Subtitulado de contenido audiovisual informal: para vídeos, pódcast o entrevistas en persa coloquial donde los modelos entrenados en habla formal fallan, el modelo ofrece un WER de 15,5 % en prueba de radio.
- Investigación en ASR de bajo recurso: sirve como modelo de referencia para estudiar filtración de prompts y adaptación de encoders multilingües a registros coloquiales, con dos revisiones comparables (5 h frente a 15,8 h de radio).
- Preprocesamiento de corpus de habla: para generar transcripciones preliminares de grabaciones de radio que luego se corrigen manualmente, aprovechando su bajo coste de inferencia en CPU.
- Evaluación comparativa de encoders multilingües: al estar construido sobre w2v-BERT 2.0 con licencia MIT, permite reproducir y comparar estrategias de fine-tuning sobre el mismo encoder.
- Prototipado de asistentes de voz en persa: para pruebas de concepto de dictado o búsqueda por voz en registro coloquial, asumiendo las limitaciones de un release de investigación.
- Análisis de llamadas telefónicas espontáneas: aunque con WER más alto (25,0 %), puede emplearse para triaje o indexación aproximada de grabaciones telefónicas de 46 minutos.

## Benchmarks y rendimiento

WER en % (normalización básica / estándar), según la model card. Prueba de lectura: 30 enunciados de hablantes y prompts no vistos; prueba de radio: 300 clips; espontáneo: 40 grabaciones telefónicas, 46 min; Common Voice: 200 enunciados de test (WER básico).

| Revision | Lectura | Radio | Espontaneo | Common Voice | RTF en CPU (2 vCPU, fp32) |
|---|---|---|---|---|---|
| main (propios + 15,8 h) | 7,1 / 7,0 | 15,5 / 14,3 | 25,0 / 20,8 | 34,1 | 1,73 |
| ours-plus-5h | 10,6 / 9,3 | 22,0 / 20,5 | 30,2 / 27,9 | 36,8 | 1,73 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 (605,7 M de parámetros); en fp32, unos 2,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o RTX 3060 es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers (Wav2Vec2BertForCTC), endpoints compatibles; no se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 1,73 en 2 vCPU con fp32, es decir, aproximadamente 1,73 s de cómputo por segundo de audio en CPU; en GPU el RTF sería muy inferior (no cuantificado en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Enfoque |
|---|---|---|---|---|
| shenasa/w2v-bert-2.0-persian-colloquial-ctc | 605,7 M | ~30 s | MIT | ASR persa coloquial |
| facebook/w2v-bert-2.0 (base) | ~600 M | ~30 s | MIT (según model card del base) | Encoder multilingüe, sin cabeza ASR específica |
| Modelos ASR persa de corpus grandes | No disponible | No disponible | No disponible | Habla formal/leída, mayor volumen de datos |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos comparables para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Entrenado con aproximadamente 16 h de radio más 130 enunciados leídos; en conversación espontánea queda por detrás de modelos entrenados con corpus persas mucho mayores (WER de 25,0 % en espontáneo).
- El conjunto de prueba de lectura es pequeño (30 enunciados); los intervalos de confianza están en el artículo.
- Las etiquetas de radio están verificadas por máquina (6,9 % de WER frente a corrección humana en 300 clips), no son transcripciones humanas.
- Release de investigación, sin garantías para uso en producción.
- No genera puntuación ni mayúsculas; requiere normalización ortotípica posterior.
- Sin modelo de lenguaje, la decodificación CTC voraz puede producir errores en palabras homófonas o poco frecuentes.
- Riesgo de sesgo hacia el registro coloquial y los dominios de radio y lectura presentes en el entrenamiento; el rendimiento en otros registros o acentos no está documentado.
- No se documentan sesgos demográficos específicos; el corpus es reducido y no representativo de toda la variación dialectal persa.
- Licencia MIT, que permite uso comercial, pero el autor desaconseja explícitamente su uso en producción sin validación adicional.
- Clips de audio limitados a aproximadamente 30 s; no apto para transcripciones largas sin segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/w2v-bert-2.0-persian-colloquial-ctc
- Dataset de radio verificada: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Artículo de referencia: *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación; sin enlace disponible)
