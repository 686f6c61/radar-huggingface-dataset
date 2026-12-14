# noideas960/whisper-large-v3-yogacara

## Resumen

whisper-large-v3-yogacara es un modelo de reconocimiento automático del habla (ASR) en chino, obtenido mediante ajuste fino completo (full fine-tuning) de openai/whisper-large-v3. Lo desarrolla el usuario noideas960 y esta especializado en transcripcion de conferencias de budismo Yogacara, concretamente las impartidas por el maestro Miao Jing (玅境長老) sobre el Yogacarabhumi y el Mahayanasamgraha. El objetivo es reconocer con precision terminologia tecnica budista (阿賴耶識, 奢摩他, 毘缽舍那, etc.) y generar texto escrito con puntuacion.

La version actual (ft-v4, de diciembre de 2026) amplia el entrenamiento respecto a la version anterior ft-v3, pasando de 239,1 horas a 286,1 horas de audio, al incorporar 104 conferencias del Mahayanasamgraha (92,3 horas) ademas de los 50 fasciculos del Yogacarabhumi. Una diferencia clave frente a su predecesor LoRA es que las etiquetas de entrenamiento utilizan transcripciones corregidas cercanas al lenguaje oral real del maestro, en lugar de las notas editadas originales.

El modelo tiene 1.543.490.560 parametros (aproximadamente 1,55B), una ventana de contexto de audio de 30 segundos por ventana (caracteristica estandar de Whisper) y se distribuye con pesos completos en formato safetensors (6,17 GB). Su relevancia radica en que demuestra que un ajuste fino de dominio sobre Whisper puede reducir el error de reconocimiento en vocabulario especializado muy poco frecuente, donde los modelos generalistas fallan sistematicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 (aprox. 1,55B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estandar de Whisper); sin contexto de texto multi-turno |
| Tipos de cuantizacion | fp32 (recomendado por el autor), fp16/int8 (mencionados en requisitos de hardware) |
| Idiomas soportados | Chino (zh), chino tradicional |
| Licencia | yogacara-asr-model-license-1.2 (licencia personalizada, categoria "other") |
| Formato de pesos | safetensors (model.safetensors, 6,17 GB) |
| Modelo base | openai/whisper-large-v3 |
| Libreria | transformers |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3, con un encoder que procesa espectrogramas mel de audio en ventanas de 30 segundos y un decoder autoregresivo que genera tokens de texto. No se trata de un modelo MoE ni de una arquitectura hibrida: es un transformer denso estandar.

El entrenamiento consistio en un ajuste fino completo (100% de los parametros, 1,55B) sobre 286,1 horas de audio transcrito: 239,1 horas de los 50 fasciculos del Yogacarabhumi mas 92,3 horas de 104 conferencias del Mahayanasamgraha. Las etiquetas de entrenamiento son transcripciones corregidas que reflejan el lenguaje oral real, no las notas editadas. El dataset asociado es noideas960/yogacara-asr-gold. Segun la model card, el entrenamiento y la inferencia se realizaron en un Apple M5 Ultra. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en chino (incluido chino tradicional) para audio de conferencias y charlas.
- Transcripcion con puntuacion y estilo de lenguaje escrito.
- Reconocimiento preciso de terminologia budista tecnica en sanscrito transliterado al chino (阿賴耶識, 奢摩他, 毘缽舍那, etc.).
- Segmentacion automatica de audio en ventanas de 30 segundos con marcas de tiempo de inicio y fin.
- Decodificacion con beam search (el autor reporta resultados con num_beams=5).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio generativo; es un modelo ASR puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de archivos de conferencias budistas: el modelo procesa audio en ventanas de 30 segundos y genera transcripciones con puntuacion, reduciendo el error en terminos tecnicos que los modelos ASR generalistas suelen confundir. Es adecuado porque fue entrenado especificamente sobre este dominio.
- Archivado y digitalizacion de material docente religioso: permite convertir cientos de horas de grabaciones historicas en texto buscable con marcas de tiempo, facilitando la indexacion y consulta posterior.
- Generacion de subtitulos para videos de ensenanza budista: la salida con segmentos y marcas de tiempo (inicio/fin) se puede convertir directamente en archivos de subtitulos.
- Investigacion academica en estudios budistas: los investigadores pueden buscar terminos tecnicos concretos en el corpus transcrito sin revisar manualmente horas de audio.
- Creacion de corpus paralelos audio-texto para entrenar otros modelos de dominio: las transcripciones corregidas y alineadas temporalmente sirven como datos de entrenamiento de alta calidad.
- Asistencia a traductores y editores de textos budistas: la transcripcion del lenguaje oral real del maestro sirve como base para la edicion de notas escritas, comparando lo dicho con lo publicado.
- Evaluacion comparativa de ASR en dominios especializados: el modelo sirve como referencia de rendimiento (CER 0,0793 en el conjunto de desarrollo del Yogacarabhumi) para medir la brecha de los modelos generalistas en vocabulario tecnico.

## Benchmarks y rendimiento

| Metrica | LoRA (anterior) | ft-v3 (2026-12-05) | ft-v4 (2026-12-11) |
|---|---|---|---|
| CER (Yogacarabhumi dev, 60 segmentos, beam 5) | 0,1007* | 0,0848 | 0,0793 |
| Tasa de acierto de terminologia (Mahayanasamgraha dev) | No disponible | 93,5% | 97,8% |
| Parametros entrenables | Aprox. 6M (0,4%) | 1,55B (100%) | 1,55B (100%) |
| Horas de entrenamiento | 239,1 h | 239,1 h | 286,1 h |

*El dato del LoRA corresponde a un protocolo historico de 300 segmentos y solo es orientativo; las otras dos columnas son la comparacion directa sobre el mismo lote de 60 segmentos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo ASR especializado y no de un modelo de lenguaje generativo general.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 GB en int8 (minimo), 8 GB o mas en fp32 (recomendado por el autor); en GPU se puede usar fp16 para ahorrar memoria.
- GPU recomendadas: el autor no especifica modelos concretos; por el tamano (1,55B) cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100. El entrenamiento e inferencia del autor se realizaron en un Apple M5 Ultra.
- Cabe en GPU de consumo: si, con 4 GB en int8 o 8 GB en fp32; tambien funciona en CPU (velocidad aproximada de 0,3 a 0,6 veces el tiempo real, es decir, 1 hora de audio tarda entre 2 y 3 horas) y en Apple Silicon mediante MPS.
- Opciones de despliegue: transformers (libreria principal); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El modelo es compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Requisitos de sistema: Python 3.10 minimo (3.11-3.12 recomendado), PyTorch 2.1 minimo (2.4+ recomendado), transformers 4.44 minimo (5.x probado), 8 GB de RAM minimo (16 GB+ recomendado), 7 GB de disco minimo (10 GB recomendado).
- Latencia y throughput estimados: no disponibles de forma numerica; el autor solo indica que en CPU la velocidad es de 0,3 a 0,6 veces el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-yogacara (este) | 1,55B | 30 s por ventana | CER 0,0793 (Yogacarabhumi dev); 97,8% terminos (Mahayanasamgraha dev) | yogacara-asr-model-license-1.2 | Hugging Face |
| openai/whisper-large-v3 | 1,55B | 30 s por ventana | No disponible en la informacion proporcionada para este dominio | MIT (segun el modelo base) | Hugging Face |
| Whisper large-v2 | 1,55B | 30 s por ventana | No disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita al modelo base y a la version anterior de Whisper porque no se dispone de datos de benchmarks de otros modelos ASR especializados en chino budista en la informacion proporcionada. La ventaja diferencial de este modelo frente a whisper-large-v3 es el ajuste fino de dominio: reduce el CER a 0,0793 en el conjunto de desarrollo del Yogacarabhumi y alcanza un 97,8% de acierto en terminologia del Mahayanasamgraha, datos que no estan disponibles para el modelo base en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente sobre el estilo de habla de un maestro concreto (Miao Jing) y sobre textos budistas Yogacara; es probable que su rendimiento degrade en otros hablantes, acentos o dominios tematicos.
- Riesgo de alucinacion: como todo modelo ASR autoregresivo, puede generar texto plausible pero incorrecto en segmentos con ruido, silencios o audio de baja calidad; el autor recomienda postprocesado.
- Limitaciones de contexto o idioma: solo soporta chino (zh) y chino tradicional; no cubre otros idiomas. La ventana de audio es de 30 segundos por segmento, sin contexto entre segmentos, lo que puede afectar a la coherencia en discursos largos.
- Restricciones de licencia: la licencia yogacara-asr-model-license-1.2 es personalizada (categoria "other"); no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que es imprescindible revisar el archivo LICENSE antes de cualquier uso en produccion.
- Caveats para produccion: el autor recomienda fp32 para inferencia (aunque fp16 es posible en GPU); el modelo requiere descargar 6,17 GB de pesos completos (no es un adapter LoRA); la velocidad en CPU es lenta (0,3-0,6x tiempo real); no se mencionan optimizaciones como vLLM o llama.cpp.
- El modelo no es un modelo de lenguaje general: no debe usarse para generacion de texto, razonamiento, codigo ni tareas fuera de ASR.
- La version ft-v3 se conserva en la rama ft-v3 del repositorio; hay que especificar la revision correcta al descargar para evitar confusiones.

## Enlaces

- Hugging Face: https://huggingface.co/noideas960/whisper-large-v3-yogacara
- Rama ft-v3: https://huggingface.co/noideas960/whisper-large-v3-yogacara/tree/ft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/noideas960/yogacara-asr-gold
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Licencia: https://huggingface.co/noideas960/whisper-large-v3-yogacara/blob/main/LICENSE
