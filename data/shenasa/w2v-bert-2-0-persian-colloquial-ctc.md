# shenasa/w2v-bert-2.0-persian-colloquial-ctc

## Resumen

Shenasa-ASR-v1 es un modelo de reconocimiento automático del habla (ASR) para persa coloquial, desarrollado por el usuario shenasa. Se construye a partir del encoder auto-supervisado multilingüe facebook/w2v-bert-2.0 (unos 605 millones de parámetros) al que se añade una capa CTC sobre caracteres persas y un adaptador, y se afina sobre datos propios de habla leída coloquial y locución de radio persa. Resuelve el problema de transcribir persa conversacional, un registro poco cubierto por los sistemas ASR multilingües genéricos.

El modelo se distribuye con licencia MIT y está pensado como publicación de investigación: los pesos son exactamente los evaluados en el artículo *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación). Alcanza un WER del 7,1 % en su conjunto de prueba de habla leída y del 15,5 % en radio, con un rendimiento más flojo en conversación espontánea (25,0 %).

La relevancia actual radica en su enfoque de bajo coste: se afina un encoder de 600 M con solo unas 16 horas de audio verificado, usando decodificación CTC voraz sin modelo de lenguaje ni puntuación, y se publican comparativas honestas frente a alternativas como Nemotron-Farsi o Shenava-Koochik. Es una pieza útil para quien necesite transcripción de persa coloquial en entornos con recursos limitados, aunque no está pensada para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (encoder auto-supervisado) + capa CTC + adaptador |
| Parametros totales | 605.752.201 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta ~30 s) |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder w2v-BERT 2.0 de Facebook (aproximadamente 600 M de parámetros), un transformer auto-supervisado multilingüe entrenado sobre audio sin etiquetar. Sobre él se añade una capa de clasificación CTC que emite caracteres persas, más un adaptador. La decodificación es CTC voraz, sin modelo de lenguaje externo ni puntuación, y el modelo escribe los prefijos verbales (mi-, nemi-) unidos al verbo.

El ajuste fino se realizó con un learning rate de 5e-5, batch de 8x2, 4 épocas, sin dropout ni masking, semilla 42, sobre una única GPU NVIDIA T4, conservando el checkpoint con menor pérdida de validación. Los datos de entrenamiento combinan un corpus propio de habla leída coloquial (130 enunciados con prompts no vistos, repetidos 5 veces) y 15,8 horas (12.705 clips) de locución de radio persa con etiquetas verificadas por consenso (6,9 % de WER frente a corrección humana en 300 clips). No se menciona RLHF ni DPO; el entrenamiento es supervisado con CTC.

## Capacidades

- Reconocimiento automático del habla en persa coloquial, con salida a nivel de carácter mediante CTC.
- Transcripción de habla leída y de locución de radio con buena precisión (WER del 7,1 % y 15,5 % respectivamente en sus conjuntos de prueba).
- Manejo de audio de hasta aproximadamente 30 segundos por clip.
- Escritura de prefijos verbales (mi-, nemi-) unidos al verbo, según la convención del autor.
- No incluye puntuación ni modelo de lenguaje; la salida es texto plano sin normalizar.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al persa; el encoder base es multilingüe pero el ajuste es monolingüe.

## Casos de uso

- Transcripción de archivos de radio persa: el modelo se entrenó específicamente con 15,8 horas de locución radiofónica verificada, por lo que es adecuado para digitalizar y buscar contenido de emisoras persas con un WER del 15,5 %.
- Subtitulado de contenido leído (podcasts, audiolibros, noticias): su mejor rendimiento (7,1 % de WER) se da en habla leída con prompts no vistos, lo que lo hace útil para generar subtítulos preliminares que luego se revisan.
- Investigación en ASR de bajo recurso: sirve como línea base reproducible para experimentos con persa coloquial, ya que los pesos coinciden con los de un artículo en preparación y el entrenamiento cabe en una T4.
- Preetiquetado de corpus de voz: puede generar transcripciones iniciales de grabaciones persas que después se corrigen manualmente, reduciendo el coste de anotación.
- Análisis de llamadas o conversaciones en centros de atención: aunque su WER en conversación espontánea es del 25,0 %, puede usarse para extracción de palabras clave y búsqueda aproximada previa a revisión humana.
- Despliegue en entornos con hardware modesto: con 605 M de parámetros y pesos en fp16 (repo de 1,2 GB), puede ejecutarse en CPU (RTF 1,73 en 2 vCPU) o en GPU de consumo para transcripción por lotes no crítica en latencia.

## Benchmarks y rendimiento

WER en % (normalización básica / estándar). Conjuntos: lectura (30 enunciados de hablantes y prompts no vistos), radio (300 clips), espontáneo (40 grabaciones telefónicas, 46 min) y Common Voice (200 enunciados, WER básico).

| Modelo | Lectura | Radio | Espontáneo | Common Voice | RTF CPU (2 vCPU, fp32) |
|---|---|---|---|---|---|
| Shenasa-ASR-v1 | 7,1 / 7,0 | 15,5 / 14,3 | 25,0 / 20,8 | 34,1 | 1,73 |

El autor indica que en habla espontánea queda por detrás de Nemotron-Farsi (18,0 / 17,9) y Shenava-Koochik (18,5 / 18,9), y que buena parte de esa diferencia se debe a convenciones de límites de palabra: con un CER sin espacios, la brecha desaparece (6,4 frente a 6,5 y 7,0). En lectura y radio, su ventaja sobre esos dos modelos no es significativa bajo la normalización estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 605 M de parámetros en fp16 el modelo ocupa aproximadamente 1,2 GB de pesos, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA T4; para inferencia basta una GPU de consumo (por ejemplo, RTX 3060 o superior) o incluso CPU.
- Cabe en GPU de consumo: sí, dado el tamaño del repo (1,2 GB) y los 605 M de parámetros.
- Opciones de despliegue: transformers (Wav2Vec2BertForCTC con AutoProcessor), compatible con endpoints; no se mencionan otras integraciones como vLLM, llama.cpp u Ollama (no aplicables a ASR de este tipo).
- Latencia y throughput: RTF de 1,73 en CPU con 2 vCPU y fp32 (más lento que tiempo real en ese entorno); en GPU la latencia sería mucho menor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | WER espontáneo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenasa-ASR-v1 | 605 M | clips ~30 s | 25,0 / 20,8 | MIT | Hugging Face |
| Nemotron-Farsi | no disponible | no disponible | 18,0 / 17,9 | no disponible | no disponible |
| Shenava-Koochik | no disponible | no disponible | 18,5 / 18,9 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo unas 16 horas de radio más 130 enunciados leídos; en conversación espontánea queda por detrás de modelos entrenados con corpus persas mucho mayores.
- El conjunto de prueba de lectura es pequeño (30 enunciados); los intervalos de confianza están en el artículo.
- Las etiquetas de radio están verificadas por máquina (6,9 % de WER frente a corrección humana en 300 clips), no son transcripciones humanas.
- Publicación de investigación: el autor no ofrece garantías para uso en producción.
- Sin puntuación ni modelo de lenguaje; la salida requiere normalización posterior.
- Convención ortográfica particular (prefijos verbales unidos), que puede no coincidir con las referencias y penalizar el WER medido.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o solapamiento de hablantes; no se documentan sesgos específicos más allá de la limitación de dominio.
- Licencia MIT permite uso comercial, pero sin garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/w2v-bert-2.0-persian-colloquial-ctc
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de habla leída coloquial: https://huggingface.co/datasets/shenasa/persian-colloquial-read-speech
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Conjunto de prueba espontáneo: https://huggingface.co/datasets/shenasa/persian-colloquial-spontaneous-test
- Versión experimental de 5 h: https://huggingface.co/shenasa/w2v-bert-2.0-persian-colloquial-ctc-ours-5h
