# officialuser/sravaani-nepali-english-codemix-asr-MLX

## Resumen

SraVaani Nepali-English Code-Mix ASR (MLX FP16) es una conversión a formato MLX en precisión float16 del checkpoint NeMo `ailabpvtltd/sravaani-nepali-english-codemix-asr`, un modelo de reconocimiento automático del habla (ASR) especializado en habla code-mixed nepalí-inglés. El modelo original es un fine-tune de 12 épocas sobre `ARTPARK-IISc/SraVaani-1.0` y está pensado para inferencia local rápida en Apple Silicon (M1/M2/M3/M4).

La arquitectura subyacente es FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`), un modelo híbrido RNNT/CTC con tokenizer BPE que combina el encoder FastConformer con decodificación TDT (Token-and-Duration Transducer). El checkpoint original en FP32 ocupa aproximadamente 1,2 GB, mientras que esta conversión MLX en float16 reduce el peso a unos 600 MB y se distribuye en `safetensors`.

El interés de esta ficha radica en que cubre un caso poco común: ASR para code-switching nepalí-inglés, un escenario frecuente en Nepal y en comunidades diaspóricas, con un formato optimizado para hardware de Apple. La información pública disponible es limitada y procede únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en el ejemplo de uso) |
| Tipos de cuantizacion | float16 (MLX); el checkpoint original está en FP32 |
| Idiomas soportados | nepalí (ne) e inglés (en), en habla code-mixed |
| Licencia | no disponible |
| Formato de pesos | MLX `safetensors` (float16, ~600 MB); original en `.nemo` (FP32, ~1,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-TDT, implementada en NVIDIA NeMo como `EncDecHybridRNNTCTCBPEModel`. Se trata de un encoder FastConformer (variante de Conformer con downsampling agresivo que reduce la longitud de secuencia) acoplado a un decodificador híbrido que soporta tanto RNNT/TDT como CTC, con tokenizer BPE. La decodificación TDT predice conjuntamente tokens y duraciones, lo que reduce el coste computacional frente a un RNNT clásico.

El checkpoint base `ARTPARK-IISc/SraVaani-1.0` fue ajustado durante 12 épocas sobre datos de habla code-mixed nepalí-inglés para producir `sravaani-ne-en-codemix-12ep.nemo`. No se dispone de información sobre el número de tokens de audio, la composición del dataset de fine-tuning, ni sobre si se aplicó algún tipo de optimización adicional (RLHF no aplica en ASR; podría haberse usado especulación o destilación, pero no está documentado). La conversión a MLX float16 es una cuantización de precisión, no un reentrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) para audio en nepalí, inglés y mezcla de ambos en una misma emisión.
- Transcripción de audio de hasta 30 segundos por llamada en el ejemplo de uso documentado.
- Decodificación híbrida RNNT/TDT y CTC (según la arquitectura `EncDecHybridRNNTCTCBPEModel`).
- Inferencia local en Apple Silicon mediante la librería `parakeet-mlx`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a los dos idiomas declarados (ne, en).

## Casos de uso

- Transcripción de reuniones y llamadas bilingües nepalí-inglés: el modelo está específicamente ajustado para code-switching, por lo que puede transcribir conversaciones donde los hablantes alternan entre ambos idiomas sin necesidad de segmentar por idioma.
- Subtitulado de contenido audiovisual nepalí con préstamos del inglés: adecuado para medios, podcasts y vídeos donde aparecen términos técnicos o coloquiales en inglés dentro de discurso nepalí.
- Atención al cliente en centros de contacto de Nepal: transcripción de llamadas grabadas para análisis de calidad y generación de actas, ejecutable localmente en equipos Apple sin depender de la nube.
- Documentación clínica o legal dictada en code-mix: transcripción de notas de voz de profesionales que mezclan nepalí e inglés, con procesamiento local para preservar privacidad.
- Investigación lingüística sobre code-switching: generación de transcripciones anotadas para estudios sociolingüísticos y corpus de habla mixta.
- Prototipado en Apple Silicon: gracias a la conversión MLX float16 (~600 MB) y a los tiempos de carga documentados (0,09 s en M2 Max), es viable iterar rápidamente en portátiles Apple durante el desarrollo de pipelines de ASR.
- Transcripción offline en dispositivos: al ejecutarse con `parakeet-mlx` sin conexión, encaja en aplicaciones de notas de voz o grabadoras que requieran privacidad y funcionamiento sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de velocidad de inferencia en un Apple M2 Max:

| Metrica | Valor (M2 Max) |
|---|---|
| Tiempo de carga del modelo | 0,09 s |
| Tiempo de transcripción (audio de 30 s) | 1,388 s |
| RTFx | 21,6x más rápido que tiempo real |

No hay datos de WER, CER ni comparaciones con otros sistemas ASR en la información proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: ~600 MB para los pesos en float16; el checkpoint original FP32 ocupa ~1,2 GB. El consumo real de memoria incluye buffers de activación del encoder FastConformer, no cuantificados en la documentación.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con soporte MLX. No se documenta soporte para GPU NVIDIA en este formato; para ello habría que usar el checkpoint NeMo original.
- Cabe en cualquier equipo Apple Silicon con memoria unificada de 8 GB o superior, dado el tamaño reducido de los pesos.
- Opciones de despliegue: `parakeet-mlx` (librería oficial usada en el ejemplo). Para el checkpoint original en `.nemo`, sería necesario NVIDIA NeMo. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR de este tipo).
- Latencia y throughput: 1,388 s para 30 s de audio en M2 Max, equivalente a RTFx 21,6x, según la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani Nepali-English Code-Mix ASR (MLX FP16) | FastConformer-TDT | ne, en (code-mix) | MLX safetensors float16 | no disponible | Hugging Face (0 descargas, 0 likes) |
| SraVaani Nepali-English Code-Mix ASR (original NeMo) | FastConformer-TDT | ne, en (code-mix) | `.nemo` FP32 | no disponible | Hugging Face |
| SraVaani-1.0 (ARTPARK-IISc) | FastConformer (base) | no disponible | NeMo | no disponible | Hugging Face |
| Whisper (large-v3) | Encoder-decoder Transformer | multilingüe (incluye ne, en) | safetensors, GGUF, MLX | MIT | Amplia |

La comparativa con Whisper es cualitativa: Whisper es multilingüe generalista y no está específicamente ajustado para code-switching nepalí-inglés, mientras que SraVaani está especializado en ese dominio pero con menor documentación pública y sin licencia declarada. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Modelo con 0 descargas y 0 likes en Hugging Face: no hay evidencia pública de validación por parte de la comunidad.
- Documentación muy escasa: no se especifican parámetros totales, composición del dataset de entrenamiento, ni métricas de calidad (WER/CER).
- Riesgo de alucinación en ASR: los modelos transducer pueden generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos; no se documenta comportamiento en condiciones adversas.
- Limitado a nepalí e inglés: no soporta otros idiomas ni traducción.
- Dependencia de Apple Silicon: el formato MLX solo es utilizable en hardware Apple; para otros entornos hay que recurrir al checkpoint NeMo original.
- El ejemplo de uso asume audio de 30 s; no se documenta el comportamiento con audios más largos ni si hay segmentación automática.
- Es una cuantización float16 del original: puede haber una pérdida menor de precisión frente al checkpoint FP32, no cuantificada en la documentación.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/officialuser/sravaani-nepali-english-codemix-asr-MLX
- Checkpoint base NeMo: https://huggingface.co/ailabpvtltd/sravaani-nepali-english-codemix-asr
- Modelo base original SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Librería parakeet-mlx: no disponible (enlace no proporcionado en la información)
- Paper o blog del modelo: no disponible
