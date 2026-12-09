# turkish-sa-asr/kashgari-large-v1.0

## Resumen

kashgari-large-v1.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en turco, desarrollado por el colectivo turkish-sa-asr. Se trata de un ajuste fino (finetune) del conocido openai/whisper-large-v3, reentrenado especificamente para mejorar la transcripcion de audio en turco sobre benchmarks como FLEURS, Common Voice 17.0 y sesiones parlamentarias de WorldSpeech. El modelo se distribuye bajo una licencia de solo investigacion y requiere aceptar condiciones de acceso en Hugging Face (modelo gated).

Con 1.543.490.560 parametros (aproximadamente 1,54 mil millones), mantiene la arquitectura Whisper original basada en transformer encoder-decoder, pero con pesos ajustados para el dominio linguistico turco. El tamano del repositorio es de 7,3 GB, lo que refleja pesos en precision completa (probablemente fp32 o fp16). El modelo esta pensado para investigadores que necesiten transcripciones de alta calidad en turco y que puedan asumir las restricciones de licencia.

La relevancia actual radica en que el turco es un idioma con recursos limitados en comparacion con el ingles, y los modelos Whisper originales muestran un rendimiento inferior en turco que en lenguas mejor representadas. Este finetune declara mejoras sustanciales en WER sobre el modelo base, aunque los resultados no estan verificados de forma independiente. Ademas, incluye soporte para ctranslate2 y faster-whisper, lo que facilita su despliegue en produccion con aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 usa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | no disponible (safetensors en precision completa; compatible con ctranslate2/faster-whisper que soportan int8, float16, etc.) |
| Idiomas soportados | Turco (tr) |
| Licencia | research-evaluation (solo investigacion, acceso restringido) |
| Formato de pesos | safetensors (transformers); compatible con ctranslate2/faster-whisper |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper large-v3 de OpenAI, un transformer encoder-decoder disenado para ASR multitarea. El encoder procesa espectrogramas Mel de audio y el decoder genera tokens de texto de forma autorregresiva. Con 1,54 mil millones de parametros, hereda la capacidad de Whisper para manejar audio de hasta 30 segundos por ventana, aunque no se especifica en la informacion disponible si se ha extendido esta ventana.

El entrenamiento consistio en un ajuste fino sobre el modelo base openai/whisper-large-v3 utilizando datasets como google/fleurs (configuracion tr_tr), mozilla-foundation/common_voice_17_0 (configuracion tr) y disco-eth/WorldSpeech (sesiones parlamentarias). No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si hubo innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La metrica declarada "WER (tr-norm-v1)" sugiere una normalizacion especifica del texto turco para el calculo del error, pero no se proporcionan detalles sobre dicha normalizacion.

## Capacidades

- Transcripcion de audio a texto en turco con alta precision segun los benchmarks declarados.
- Reconocimiento de habla en dominios diversos: lectura (FLEURS), habla espontanea (Common Voice) y discurso parlamentario (WorldSpeech).
- Compatibilidad con la libreria transformers y con el ecosistema ctranslate2/faster-whisper para inferencia optimizada.
- Capacidad de procesar audio de hasta 30 segundos por segmento (heredada de Whisper large-v3).
- No se especifica soporte para tool calling, function calling, agentes o razonamiento multi-paso, ya que es un modelo puramente ASR.
- Capacidades multilingues limitadas al turco (idioma unico declarado).
- No se mencionan capacidades especiales como modo thinking, vision o audio mas alla del ASR estandar.

## Casos de uso

- Transcripcion de reuniones y actas parlamentarias en turco: el modelo ha sido evaluado en sesiones parlamentarias de WorldSpeech, lo que lo hace adecuado para transcribir discursos politicos y debates legislativos con un WER declarado del 5,67% en ese dominio.
- Subtitulado automatico de contenido audiovisual en turco: gracias a su ventana de 30 segundos y su entrenamiento en habla leida y espontanea, puede generar subtitulos para videos, podcasts y programas de television, aunque requerira segmentacion previa del audio.
- Investigacion linguistica y creacion de corpus: investigadores pueden utilizar el modelo para transcribir grandes volumenes de audio turco y construir corpus anotados, siempre respetando la licencia de solo investigacion.
- Atencion al cliente automatizada en turco: integrado en un pipeline de ASR + NLP, puede transcribir llamadas de soporte para su posterior analisis o enrutamiento, aunque la licencia research-evaluation limita su uso comercial directo.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo real (o casi real) de eventos, clases y conferencias en turco, usando faster-whisper para reducir latencia.
- Analisis de medios y monitorizacion: transcripcion de emisiones de radio y television turcas para su indexacion y busqueda, con la ventaja de un WER bajo en habla espontanea (4,56% en Common Voice 17.0).
- Documentacion clinica o legal dictada: transcripcion de notas de voz en entornos profesionales turcos, aunque se recomienda validacion humana dada la licencia y la ausencia de verificacion independiente de los benchmarks.

## Benchmarks y rendimiento

Los resultados que se presentan a continuacion son los declarados por el autor del modelo en su model-index. No han sido verificados de forma independiente (verified: false).

| Dataset | Configuracion | Split | Metrica | Valor |
|---|---|---|---|---|
| google/fleurs | tr_tr | validation | WER (tr-norm-v1) | 5,27 |
| google/fleurs | tr_tr | test | WER (tr-norm-v1) | 4,53 |
| mozilla-foundation/common_voice_17_0 | tr | validation | WER (tr-norm-v1) | 4,56 |
| disco-eth/WorldSpeech (5 sesiones parlamentarias) | tr_tr | dev | WER (tr-norm-v1) | 5,67 |

No se proporcionan resultados comparativos con el modelo base openai/whisper-large-v3 ni con otros modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,54 mil millones de parametros, en precision float16 requiere aproximadamente 3,1 GB solo para los pesos, mas memoria para activaciones y buffers de audio. En la practica, se recomienda al menos 6-8 GB de VRAM para inferencia comoda con transformers.
- GPU recomendadas: NVIDIA A100, H100, RTX 4090, RTX 3090, RTX 4080. Tambien puede ejecutarse en GPUs de gama media como RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) con cuantizacion.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM, especialmente usando faster-whisper con cuantizacion int8 o float16.
- Opciones de despliegue: transformers (nativo), ctranslate2, faster-whisper, y potencialmente vLLM si se adapta (aunque no esta disenado para ello). Tambien es posible usar llama.cpp si se convierte a GGUF, aunque no se menciona soporte oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, la cuantizacion y la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Idiomas | Licencia | WER turco declarado |
|---|---|---|---|---|---|
| kashgari-large-v1.0 | 1,54 B | 30 s (heredado) | Turco | research-evaluation | 4,53-5,67 (segun dataset) |
| openai/whisper-large-v3 | 1,55 B | 30 s | Multilingue (99 idiomas) | MIT (permisiva) | No disponible en la informacion |
| openai/whisper-large-v2 | 1,55 B | 30 s | Multilingue (99 idiomas) | MIT | No disponible en la informacion |
| Otros finetunes turcos (p. ej., modelos de la comunidad) | Variable | 30 s | Turco | Variable | No disponible |

No se dispone de datos de WER del modelo base Whisper large-v3 en turco dentro de la informacion proporcionada, por lo que no se puede cuantificar la mejora de forma relativa. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Licencia research-evaluation: el uso comercial esta restringido. Es imprescindible revisar los terminos exactos en Hugging Face antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en la plataforma, lo que anade friccion para su adopcion.
- Resultados no verificados: los WER declarados no han sido validados de forma independiente y podrian no reproducirse en otros conjuntos de datos.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con Common Voice y FLEURS podria heredar sesgos de representacion de acentos, genero o edad presentes en esos corpus.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en audio con ruido, acentos no representados o terminologia especializada.
- Limitaciones de contexto: ventana de 30 segundos por segmento, lo que requiere segmentacion para audios largos y puede perder coherencia entre segmentos.
- Limitaciones de idioma: solo turco; no se garantiza un rendimiento aceptable en otros idiomas.
- Caveat para produccion: la ausencia de datos sobre latencia, throughput y robustez en condiciones reales hace recomendable una evaluacion exhaustiva antes de usar el modelo en entornos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de referencia (arxiv:2605.09167): https://arxiv.org/abs/2605.09167
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- Repositorio faster-whisper (mencionado en tags): https://github.com/SYSTRAN/faster-whisper
- Repositorio ctranslate2 (mencionado en tags): https://github.com/OpenNMT/CTranslate2
