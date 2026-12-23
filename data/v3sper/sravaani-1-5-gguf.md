# V3SPER/sravaani-1.5-gguf

## Resumen

SraVaani 1.5 es un modelo de reconocimiento automático del habla (ASR) de aproximadamente 458 millones de parámetros, desarrollado por ARTPARK y el Indian Institute of Science (IISc) para 67 lenguas y dialectos de la India. Esta ficha corresponde a una conversión no oficial al formato GGUF de transcribe.cpp, cuantizada a 8 bits (Q8_0), pensada para inferencia en dispositivo (on-device) sin dependencias de PyTorch.

El modelo resuelve la transcripción de voz en un ecosistema lingüístico muy fragmentado: hindi, kannada, malayalam, télugu, tamil, bengalí, guyaratí, panyabí, urdu, sánscrito, nepalí, maratí y lenguas minoritarias como maithili, konkani, bodo, dogri, manipuri, santali y cachemir, además de inglés. Su relevancia actual radica en que permite desplegar ASR multilingüe indio en CPU o hardware modesto con un único fichero de 540 MB, algo poco habitual en modelos de esta cobertura lingüística.

La arquitectura es FastConformer con decodificación TDT (Token-and-Duration Transducer), 17 capas, dimensión de modelo 1024, 8 cabezas de atención, kernel de convolución 9 y 128 bins mel. La conversión mantiene los pesos del modelo original y solo aplica cambio de formato y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 458.240.134 (~458 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio no especificada en la información) |
| Tipos de cuantizacion | Q8_0 (160 matrices Q8_0, 34 convoluciones pointwise en F16, 491 tensores en F32) |
| Idiomas soportados | 67 lenguas y dialectos de la India más inglés: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `sravaani-1.5-Q8_0.gguf`, 540.187.040 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la familia FastConformer, una variante de Conformer con subsampling agresivo que reduce la secuencia de entrada antes de las capas de atención. La red tiene 17 capas, `d_model` de 1024, 8 cabezas de atención, kernel de convolución 9, 128 bins mel y un decodificador TDT con duraciones 0–4 sobre un vocabulario de 16.384 tokens más el token blank. La cabeza auxiliar CTC que existía en el modelo original no está incluida en el fichero liberado.

El entrenamiento original fue realizado por ARTPARK e IISc a partir del dataset Vaani y otros corpus de voz abiertos, según indica la model card del modelo fuente. No se detallan en la información disponible el número exacto de horas de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, que en un modelo ASR no son habituales. La conversión a GGUF se hizo leyendo directamente los tensores del fichero TorchScript FP16 original, sin ejecutar código del repositorio fuente ni PyTorch, y aplicando las herramientas `convert-parakeet.py` y `transcribe-quantize` de transcribe.cpp v0.5.2 (commit `af4ea6d44ebf23ab6b70b6d698b8bb50d2ec3982`).

## Capacidades

- Transcripción automática de voz (ASR) en 67 lenguas y dialectos de la India más inglés.
- Detección automática de script: la transcripción en lenguas índicas sale en su escritura propia y las palabras inglesas intercaladas en alfabeto latino.
- Decodificación TDT con duraciones 0–4, que permite emitir varios tokens por paso y reducir el coste computacional frente a CTC puro.
- Inferencia en CPU sin GPU, con un único fichero GGUF de 540 MB.
- Acepta una pista de idioma (`language hint`), aunque según la model card de la conversión no tiene efecto en la práctica.
- No incluye cabeza CTC auxiliar ni funcionalidades de puntuación, dígitos o normalización de texto: la salida observada en las pruebas no contiene puntuación ni números.
- No es un modelo de generación de texto, razonamiento, código ni tool calling; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi, tamil o télugu: el modelo procesa audio en streaming o por lotes en CPU y produce texto en el script nativo, adecuado para actas automáticas en entornos corporativos indios.
- Subtitulado de vídeo en lenguas regionales: con 540 MB y ~4,3 s de cómputo por minuto de audio en CPU de 4 hilos, se puede integrar en pipelines de postproducción sin GPU dedicada.
- Atención al cliente por voz en centros de contacto multilingües: permite transcribir interacciones en 67 lenguas para su posterior análisis de calidad o búsqueda, aunque requiere un paso posterior de normalización para añadir puntuación y dígitos.
- Archivado y búsqueda de audio histórico: digitalización de grabaciones en lenguas minoritarias (santali, bodo, dogri, manipuri) que carecen de modelos ASR comerciales, con licencia MIT que permite uso comercial.
- Aplicaciones de accesibilidad en dispositivo: dictado por voz en móviles o dispositivos embebidos sin conexión, gracias al formato GGUF y a la ausencia de dependencias de PyTorch.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética o sociolingüística en lenguas índicas poco representadas, con la advertencia de que la salida no incluye puntuación y puede requerir revisión humana.
- Integración en asistentes de voz para administración pública: transcripción de consultas ciudadanas en lenguas regionales con despliegue local que evita enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la información disponible. La model card de la conversión incluye únicamente comprobaciones puntuales (spot checks) realizadas con transcribe.cpp v0.5.2 en un PC Windows, solo CPU, 4 hilos:

| Conjunto | Muestras | WER |
|---|---|---|
| FLEURS Hindi | 100 clips (20 minutos) | 13,8 % |
| MUCS 2021 Hindi-English | 20 clips (2 minutos) | 50,7 % |

Velocidad medida: aproximadamente 4,3 segundos de cómputo por minuto de audio en esas condiciones. El autor advierte que estos WER comparan la salida cruda con la referencia, por lo que una palabra inglesa correcta en alfabeto latino cuenta como error si la referencia la escribe en devanagari, y viceversa; no son comparables con las cifras del modelo original. Para los resultados oficiales del modelo fuente, consúltese la model card de ARTPARK-IISc/SraVaani-1.5.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 540 MB; en CPU se necesita aproximadamente esa cantidad de RAM más el buffer de audio y el estado del decodificador (del orden de 1 GB en total).
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100), aunque no aporta ventajas significativas frente a CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en Raspberry Pi o dispositivos embebidos con ~1 GB de RAM libre.
- Opciones de despliegue: transcribe.cpp v0.5.2 (o build del mismo commit `af4ea6d44ebf23ab6b70b6d698b8bb50d2ec3982`). No se indica soporte de llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: ~4,3 s de cómputo por minuto de audio en CPU Windows de 4 hilos (medido por el autor de la conversión). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SraVaani 1.5 (esta conversión GGUF Q8_0) | ~458 M | 67 lenguas índicas + inglés | No disponible | MIT | GGUF | Hugging Face (conversión no oficial) |
| ARTPARK-IISc/SraVaani-1.5 (original) | ~458 M | 67 lenguas índicas + inglés | No disponible | MIT | TorchScript FP16, NeMo, ONNX | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1.550 M | ~99 idiomas | 30 s de audio | MIT | safetensors, GGUF (terceros) | Hugging Face, OpenAI |
| IndicWhisper / AI4Bharat | No disponible en la información | Lenguas índicas | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada cifras de parámetros ni licencia de IndicWhisper. Frente a Whisper large-v3, SraVaani 1.5 es aproximadamente 3,4 veces más pequeño y cubre 67 lenguas índicas con scripts nativos, mientras que Whisper cubre más idiomas globales pero con menor especialización en lenguas minoritarias indias.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ARTPARK, el Indian Institute of Science ni el proyecto transcribe.cpp; todo el crédito del modelo corresponde a sus autores.
- La restricción de idioma del modelo original no está incluida en este fichero: los autores recomiendan el modelo para urdu y cachemir, pero sin esa restricción el modelo suele escribir ambas lenguas en devanagari.
- La pista de idioma (`language hint`) se acepta pero no tiene efecto.
- La salida no incluye puntuación ni dígitos en las comprobaciones realizadas; requiere postprocesado para muchos casos de uso en producción.
- El WER en code-switching hindi-inglés (MUCS 2021) es alto (50,7 % en la muestra medida), lo que limita su uso directo en entornos bilingües sin revisión.
- No incluye cabeza CTC auxiliar, por lo que no se pueden usar decodificaciones CTC.
- Riesgo de alucinación en audio ruidoso o con acentos no representados en el dataset de entrenamiento (Vaani y otros corpus abiertos); no se han publicado tasas de error por lengua.
- Licencia MIT: permite uso comercial, pero se recomienda citar el paper de los autores (Pulikodan et al., 2026, arXiv:2608.08235) según su petición.
- Requiere transcribe.cpp v0.5.2 o un build del mismo commit; versiones distintas pueden no cargar el fichero correctamente.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/V3SPER/sravaani-1.5-gguf
- Modelo base original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Repositorio SraVaani: https://github.com/ARTPARK-Speech-Models/SraVaani
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Paper (arXiv): https://arxiv.org/abs/2608.08235
- Licencia MIT: https://opensource.org/license/mit
