# shenasa/whisper-small-persian-colloquial

## Resumen

whisper-small-persian-colloquial es un ajuste fino completo (full fine-tuning) de openai/whisper-small, el modelo de reconocimiento automatico del habla de OpenAI de 241,7 millones de parametros. Lo desarrolla el usuario shenasa (Akhavanpour y Mahdi) como modelo complementario de un articulo en preparacion sobre adaptacion de modelos multilingues de voz al persa coloquial. El problema que aborda es la brecha entre el persa formal de los corpus de entrenamiento de Whisper y el registro coloquial que se usa realmente en conversacion, radio y telefonia.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper-small, con 12 capas y ventana de contexto de audio de 30 segundos por segmento. El ajuste se realiza sobre aproximadamente 16 horas de habla radiofonica verificada por consenso mas 130 enunciados leidos coloquiales, un volumen de datos deliberadamente pequeno que el autor presenta como estudio de caso sobre calidad de datos frente a cantidad.

Es relevante ahora porque demuestra que un ajuste fino con datos verificados y decodificacion controlada puede llevar un modelo de 241 M de parametros a un WER del 19,4 % en habla leida coloquial y del 26,2 % en radio, con un coste de inferencia muy bajo (RTF 0,71 en 2 vCPU con CTranslate2 int8). Es un modelo de investigacion, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | int8 via CTranslate2 (usado en la evaluacion del autor); otras cuantizaciones no documentadas |
| Idiomas soportados | Persa (fa), registro coloquial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-small sin modificaciones estructurales: encoder-decoder transformer con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue. El ajuste es completo (todos los pesos), no un adaptador LoRA ni un tuning parcial. La entrada de audio se procesa en ventanas de 30 segundos con log-mel spectrograms, y la decodificacion recomendada es greedy con `no_repeat_ngram_size=6` y `max_new_tokens=440`, tal como se describe en el articulo asociado.

Los datos de entrenamiento combinan 130 enunciados leidos coloquiales (particion de prompts no vistos, repetidos cinco veces) con habla radiofonica verificada por consenso procedente del corpus Hamtech, disponible en el dataset shenasa/persian-radio-verified-asr. La revision `main` incorpora 15,8 horas de radio; la rama `ours-plus-5h` usa solo 5 horas. Las etiquetas de radio estan verificadas por maquina, con un 6,9 % de WER frente a correccion humana en 300 clips, no son transcripciones humanas. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares audio-transcripcion.

## Capacidades

- Transcripcion de voz a texto en persa coloquial, tanto habla leida como radiofonica.
- Reconocimiento de habla espontanea en grabaciones telefonicas, con WER mas alto (38,5 %).
- Manejo de audio de hasta 30 segundos por segmento; audio mas largo requiere chunking manual.
- Decodificacion controlada mediante `no_repeat_ngram_size` para reducir repeticiones en pasajes largos.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- No soporta tool calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento.
- Capacidad multilingue limitada al persa; el modelo base soporta mas idiomas pero este ajuste esta especializado en `fa`.

## Casos de uso

- Transcripcion de archivos de radio en persa: el modelo esta entrenado especificamente sobre habla radiofonica verificada, por lo que es adecuado para digitalizar y buscar en archivos de emisoras con registro coloquial.
- Subtitulado de contenido audiovisual persa informal: podcasts, entrevistas y videos de redes sociales usan un registro coloquial que el Whisper-small original maneja peor; este ajuste reduce el WER en ese dominio.
- Investigacion en ASR de bajo recurso: sirve como linea base reproducible para estudiar el efecto de la calidad y verificacion de datos frente al volumen, con revisiones comparables (`main` frente a `ours-plus-5h`).
- Preprocesamiento de corpus orales para linguistica: transcripcion de grabaciones de habla leida coloquial con normalizacion ortografica basica y estandar documentada en el articulo.
- Prototipado de asistentes de voz en persa: con 241 M de parametros y RTF 0,71 en 2 vCPU, cabe en entornos sin GPU para pruebas de concepto y demos.
- Transcripcion de notas de voz telefonicas en entornos con recursos limitados: aunque el WER espontaneo es del 38,5 %, puede servir para indexacion aproximada o busqueda por palabras clave cuando no hay alternativa mejor en el mismo rango de coste.
- Evaluacion comparativa de tecnicas de normalizacion ortografica: el modelo publica WER con dos normalizaciones (basica y estandar), util para reproducir metodologias de evaluacion en persa.

## Benchmarks y rendimiento

WER en porcentaje (normalizacion basica / estandar), segun la model card:

| Revision | Leido | Radio | Espontaneo | Common Voice | RTF CPU (CTranslate2 int8, 2 vCPU) |
|---|---|---|---|---|---|
| main (ours + 15,8 h) | 19,4 / 19,8 | 26,2 / 25,1 | 38,5 / 36,9 | 47,6 | 0,71 |
| ours-plus-5h | 24,4 / 24,8 | 35,2 / 34,6 | no disponible | 53,1 | no disponible |

El conjunto de test leido son 30 enunciados de hablantes y prompts no vistos; el de radio, 300 clips; el espontaneo, 40 grabaciones telefonicas (46 minutos); Common Voice, 200 enunciados de test. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,5 GB de pesos mas overhead de activaciones y buffers de audio; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para throughput alto, A100 o H100 no son necesarias dado el tamano. Una RTX 4090 o RTX 3060 ya saturan el modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650 en adelante).
- Despliegue: transformers con pipeline de ASR, CTranslate2 (usado por el autor para la medicion de RTF), potencialmente faster-whisper y llama.cpp no aplica (no es un modelo de texto). Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: RTF 0,71 en CPU con 2 vCPU e int8, es decir, aproximadamente 0,71 segundos de computo por segundo de audio. En GPU el RTF sera muy inferior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shenasa/whisper-small-persian-colloquial | 241,7 M | 30 s | fa (coloquial) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s | multilingue | Apache 2.0 | Hugging Face |

Frente a whisper-small original, este ajuste sacrifica cobertura multilingue a cambio de menor WER en persa coloquial, aunque no se dispone de la cifra de whisper-small sin ajustar en los mismos conjuntos de test. Frente a whisper-large-v3, el modelo ajustado es 6,4 veces mas pequeno y mucho mas barato de ejecutar, pero no hay datos publicados que permitan comparar WER directamente en persa coloquial. No se dispone de comparaciones con otros ajustes persas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con unas 16 horas de radio mas 130 enunciados leidos; en conversacion espontanea queda por detras de modelos entrenados con corpus persas mucho mayores (WER 38,5 %).
- El conjunto de test leido es muy pequeno (30 enunciados), por lo que la incertidumbre de las metricas es alta; los intervalos estan en el articulo, no en la model card.
- Las etiquetas de radio estan verificadas por maquina (6,9 % de WER frente a correccion humana), no son transcripciones humanas, lo que introduce ruido en el entrenamiento y en la evaluacion.
- El WER en Common Voice es del 47,6 %, lo que indica poca robustez fuera del dominio de radio y habla leida.
- Es una release de investigacion sin garantias para uso en produccion, segun el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de radio pueden tener condiciones adicionales que conviene revisar.
- No hay informacion sobre sesgos demograficos, de acento o de genero en los datos de entrenamiento.
- Riesgo de alucinacion y repeticiones en audio largo o ruidoso; el autor recomienda `no_repeat_ngram_size=6` y chunking.
- Solo soporta persa; no debe usarse para otros idiomas aunque el modelo base los soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/whisper-small-persian-colloquial
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Modelo base: https://huggingface.co/openai/whisper-small
- Articulo asociado: *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparacion); no se proporciona enlace.
