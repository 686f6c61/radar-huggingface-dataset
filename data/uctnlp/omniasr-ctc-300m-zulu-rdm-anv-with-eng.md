# uctnlp/omniASR-CTC-300m-Zulu-RDM-ANV-with-ENG

## Resumen

omniASR-CTC-300m-Zulu-RDM-ANV-with-ENG es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Wav2Vec2 con cabecera CTC, publicado por el grupo de investigacion uctnlp. Se trata de una conversion del checkpoint original `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta (facebookresearch/omnilingual-asr), originalmente entrenado en el framework fairseq2 y reempaquetado para su uso directo con la libreria transformers de Hugging Face. El modelo cuenta con 325.983.920 parametros y un repositorio de 1,3 GB en formato safetensors.

El modelo resuelve la tarea de transcripcion de voz a texto mediante decodificacion CTC sobre un vocabulario SentencePiece de 10.288 tokens. Por su nombre, esta pensado para el idioma zulu, aunque la model card indica que "puede transcribir voz en multiples idiomas" sin detallar cuales. El sufijo "with-ENG" sugiere la inclusion del ingles en el entrenamiento, pero no hay confirmacion explicita en la informacion disponible.

Su relevancia actual radica en que permite utilizar un modelo ASR multilingue derivado de OmniLingual dentro del ecosistema transformers sin necesidad de fairseq2, con paridad numerica verificada respecto al checkpoint original (tolerancia atol=1e-4). Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a experimentacion mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (Wav2Vec2ForCTC) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la tasa de frames del encoder) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zulu (por nombre del modelo); "multiples idiomas" segun model card, sin listado |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas del encoder | 24 |
| Tamano oculto | 1024 |
| Cabezas de atencion | 16 |
| FFN intermedio | 4096 |
| Vocabulario | 10288 (SentencePiece) |
| Framework origen | fairseq2 (OmniLingual) |
| Frecuencia de muestreo | 16.000 Hz |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder Wav2Vec2 de 24 capas, con tamano oculto de 1024, 16 cabezas de atencion y una capa feed-forward de 4096 dimensiones. Sobre la salida del encoder se aplica una cabecera lineal CTC que proyecta a un vocabulario SentencePiece de 10.288 tokens. El modelo procesa audio mono a 16 kHz y produce logits CTC de forma (batch, tiempo, vocabulario), que se decodifican por argmax y se convierten a texto mediante el procesador.

El checkpoint procede de `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta. La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si hubo etapas de ajuste fino supervisado adicionales o tecnicas de regularizacion como SpecAugment. Tampoco se documenta el proceso de entrenamiento del checkpoint original. La unica informacion tecnica verificable es la conversion a transformers con paridad numerica confirmada frente al original fairseq2.

## Capacidades

- Transcripcion de voz a texto (ASR) mediante decodificacion CTC greedy sobre logits.
- Reconocimiento de habla en zulu (por denominacion del modelo) y potencialmente otros idiomas, sin listado confirmado.
- Procesamiento de audio mono a 16 kHz con remuestreo previo si es necesario.
- Salida de logits CTC por frame, lo que permite aplicar decodificacion con modelos de lenguaje externos si se desea.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No tiene capacidades de vision ni audio generativo: solo ASR.
- No se documentan capacidades multilingues especificas mas alla de la mencion generica de la model card.

## Casos de uso

- Transcripcion de audio en zulu: el modelo convierte grabaciones de voz en texto zulu, adecuado para digitalizar material oral o subtitular contenido en ese idioma.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para fine-tuning en variedades del zulu o idiomas relacionados, dado su tamano contenido (326 M de parametros).
- Evaluacion comparativa con OmniLingual original: al mantener paridad numerica con el checkpoint fairseq2, permite validar pipelines de transformers frente a fairseq2 en experimentos de reproducibilidad.
- Procesamiento por lotes de archivos de audio: su integracion en transformers permite transcribir grandes volumenes de audio en GPU con `Wav2Vec2ForCTC` y `AutoProcessor`.
- Base para decodificacion con modelo de lenguaje: al exponer logits CTC, se puede acoplar a un decodificador con LM (por ejemplo, pyctcdecode) para mejorar la precision en dominios especificos.
- Prototipado de asistentes de voz multilingues: combinado con un modelo de traduccion, puede formar parte de un pipeline de transcripcion y traduccion para contenido en zulu.
- Docencia y experimentacion: util como ejemplo didactico de conversion de checkpoints fairseq2 a transformers y de uso de CTC en ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de paridad numerica con el checkpoint original (atol=1e-4 sobre una muestra de audio retenida), sin metricas de WER, CER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos mas activaciones; en la practica, 2-4 GB son suficientes para audio de duracion moderada.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con margen para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 y similares funcionan sin problema.
- Cabe en GPU de consumo: si, incluidas GTX 1660, RTX 2060 y superiores con 6 GB o mas.
- Tambien puede ejecutarse en CPU para audios cortos, con mayor latencia.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript; no se documenta soporte para vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omniASR-CTC-300m-Zulu-RDM-ANV-with-ENG | 326 M | no disponible | zulu (segun nombre) | no disponible | safetensors |
| omniASR_CTC_300M_v2 (original fairseq2) | 326 M | no disponible | multilingue (OmniLingual) | no disponible | fairseq2 |
| wav2vec2-large-xlsr-53 | ~317 M | no disponible | multilingue (53 idiomas) | Apache 2.0 (segun el modelo original de Facebook) | safetensors / PyTorch |
| whisper-small | ~244 M | 30 s de audio | multilingue (99 idiomas) | MIT (segun OpenAI) | safetensors / PyTorch |

La comparativa con wav2vec2-large-xlsr-53 y whisper-small se ofrece como referencia de categoria; los datos de licencia y cobertura de idiomas de esos modelos no proceden de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor o revisar el repositorio original de OmniLingual antes de usarlo en produccion.
- Cobertura de idiomas incierta: la model card menciona "multiples idiomas" pero no los enumera; el nombre sugiere zulu e ingles, sin confirmacion.
- Sin datos de entrenamiento publicados: se desconoce la composicion del corpus, el volumen de horas y las condiciones de grabacion, lo que impide evaluar sesgos acusticos y demograficos.
- Riesgo de alucinacion en ASR: la decodificacion CTC greedy puede producir secuencias plausibles en audio ruidoso o con acentos no representados en el entrenamiento.
- Sin benchmarks publicados: no hay WER ni CER que permitan comparar su calidad real frente a alternativas.
- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Requiere audio mono a 16 kHz; el remuestreo incorrecto degrada la transcripcion.
- No incluye puntuacion ni capitalizacion garantizadas: la salida CTC depende del vocabulario SentencePiece y puede carecer de normalizacion.
- La fecha de creacion del repositorio (2026-12-09) es posterior a la fecha actual de referencia habitual; conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300m-Zulu-RDM-ANV-with-ENG
- Repositorio OmniLingual (Meta): https://github.com/facebookresearch/omnilingual-asr
