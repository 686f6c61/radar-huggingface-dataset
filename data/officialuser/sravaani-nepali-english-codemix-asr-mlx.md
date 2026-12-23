# officialuser/sravaani-nepali-english-codemix-asr-MLX

## Resumen

SraVaani Nepali-English Code-Mix ASR (MLX FP16) es una conversion a formato Apple MLX (`float16`) del checkpoint NVIDIA NeMo `ailabpvtltd/sravaani-nepali-english-codemix-asr`, un modelo de reconocimiento automatico del habla (ASR) especializado en habla code-mixed nepalí-inglés. El modelo original es un fine-tune de 12 epocas sobre `ARTPARK-IISc/SraVaani-1.0`, orientado a transcribir conversaciones donde los hablantes alternan entre nepalí (`ne`) e inglés (`en`) dentro de la misma frase.

La arquitectura es FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`), un encoder Conformer con decodificacion TDT (Token-and-Duration Transducer) y soporte híbrido RNNT/CTC con tokenizador BPE. El checkpoint original en FP32 ocupa aproximadamente 1,8 GB; esta version MLX lo reduce a unos 900 MB en `float16`, con 448.783.255 parametros, pensada para inferencia local rapida en Apple Silicon (M1/M2/M3/M4) mediante la libreria `parakeet-mlx`.

Su relevancia actual radica en que el code-mixing nepalí-inglés es un fenomeno muy extendido en Nepal y en comunidades diasporicas, y los modelos ASR multilingues genericos suelen degradarse notablemente en estos escenarios. Esta conversion permite ejecutar un modelo especializado en portatiles Apple sin GPU dedicada, con un rendimiento reportado de 21,6x tiempo real en un M2 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`) |
| Parametros totales | 448.783.255 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en el ejemplo de uso) |
| Tipos de cuantizacion | `float16` (MLX); el checkpoint original NeMo esta en FP32 |
| Idiomas soportados | nepalí (`ne`) e inglés (`en`), en habla code-mixed |
| Licencia | no disponible |
| Formato de pesos | MLX `safetensors` (`float16`, ~900 MB); original en `.nemo` (FP32, ~1,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-TDT implementada en NVIDIA NeMo como `EncDecHybridRNNTCTCBPEModel`. FastConformer es una variante del encoder Conformer con downsampling agresivo (factor 8) que reduce la longitud de la secuencia antes de entrar en el decoder, lo que acelera la inferencia manteniendo precision. El decoder TDT (Token-and-Duration Transducer) predice conjuntamente el token y su duracion, lo que permite saltar frames y reducir el coste computacional frente a un RNNT clasico. El modelo es hibrido RNNT/CTC, con tokenizador BPE.

El checkpoint base `ailabpvtltd/sravaani-nepali-english-codemix-asr` (`sravaani-ne-en-codemix-12ep.nemo`) es un fine-tune de 12 epocas sobre `ARTPARK-IISc/SraVaani-1.0`, un modelo ASR para nepalí. No se dispone de informacion en la model card sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Esta version concreta es unicamente una conversion de formato (FP32 NeMo a FP16 MLX) sin reentrenamiento ni cambios en los pesos mas alla de la precision.

## Capacidades

- Reconocimiento automatico del habla en habla code-mixed nepalí-inglés, con alternancia de idiomas dentro de una misma frase.
- Transcripcion de audio de al menos 30 segundos por invocacion (el ejemplo de la model card usa un fichero `transcribe_input_30s.wav`).
- Salida de texto plano (`result.text`) mediante la API `transcribe()` de `parakeet-mlx`.
- Inferencia local en Apple Silicon (M1/M2/M3/M4) sin necesidad de GPU dedicada.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica, marcas de tiempo a nivel de palabra ni tool calling.
- No es un modelo multimodal: solo procesa audio y genera texto.

## Casos de uso

- Transcripcion de reuniones y llamadas en Nepal: el modelo esta especializado en hablantes que mezclan nepalí e inglés, un patron habitual en entornos corporativos y academicos nepaleses, donde los ASR genericos fallan al cambiar de idioma a mitad de frase.
- Subtitulado de contenido audiovisual local: para videos de YouTube, podcasts o television nepalesa con code-mixing, el modelo puede generar transcripciones mas fieles que modelos multilingues genericos entrenados sin datos code-mixed.
- Atencion al cliente en call centers: las empresas nepalesas que atienden en nepalí con terminologia tecnica en inglés pueden transcribir llamadas para analitica de calidad o generacion de resumenes posteriores.
- Documentacion clinica o legal dictada: profesionales nepaleses que dictan informes mezclando terminologia inglesa (diagnosticos, articulos legales) con nepalí pueden beneficiarse de una transcripcion precisa para posterior revision humana.
- Accesibilidad y transcripcion en tiempo real en portatiles Apple: gracias a la conversion MLX y al rendimiento reportado (21,6x tiempo real en M2 Max), es viable transcribir audio en directo en un MacBook sin infraestructura cloud, util para periodistas o investigadores en campo.
- Generacion de datasets de habla code-mixed: el modelo puede usarse para pre-etiquetar grandes volumenes de audio nepalí-inglés y acelerar la creacion de corpus anotados para entrenar otros modelos.
- Integracion en pipelines de analitica de voz: transcripcion por lotes de grabaciones archivadas para busqueda por texto, analisis de sentimiento o extraccion de temas, ejecutandose localmente por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, CER, MMLU u otros) en la informacion disponible. La unica metrica de rendimiento reportada en la model card es de velocidad de inferencia en un M2 Max:

| Metrica | Valor |
|---|---|
| Tiempo de carga del modelo (M2 Max) | 0,09 s |
| Tiempo de transcripcion de audio de 30 s (M2 Max) | 1,388 s |
| RTFx (factor de tiempo real) | 21,6x |

No hay datos de WER sobre conjuntos de evaluacion publicos ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~900 MB para los pesos en `float16` mas overhead de MLX y buffers de activacion; en la practica, menos de 2 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (la model card cita explicitamente M1/M2/M3/M4 y reporta metricas en M2 Max).
- No esta pensado para GPUs NVIDIA/AMD: el formato MLX es especifico de Apple Silicon. Para GPUs NVIDIA habria que usar el checkpoint NeMo original.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: libreria `parakeet-mlx` (`pip install -U parakeet-mlx`), con API `from_pretrained(REPO_ID)` y `model.transcribe(ruta_audio)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM, no a ASR).
- Latencia y throughput: 1,388 s para 30 s de audio en M2 Max (RTFx 21,6x); tiempo de carga 0,09 s en el mismo hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de información detallada de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SraVaani Nepali-English Code-Mix ASR (MLX FP16) | 448,8 M | ne, en (code-mixed) | MLX safetensors FP16 | no disponible | Conversion MLX para Apple Silicon |
| SraVaani Nepali-English Code-Mix ASR (NeMo original) | 448,8 M | ne, en (code-mixed) | NeMo FP32 (~1,8 GB) | no disponible | Checkpoint base, requiere NeMo |
| SraVaani-1.0 (ARTPARK-IISc) | no disponible | nepalí | no disponible | no disponible | Modelo base del fine-tune |
| Whisper (large-v3) | ~1.550 M | multilingue (incluye ne, en) | safetensors, GGUF, MLX | MIT (segun version) | Generico, no especializado en code-mixing nepalí-inglés |

La comparativa con Whisper es solo orientativa: no hay datos de WER que permitan afirmar cual rinde mejor en code-mixing nepalí-inglés.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante antes de desplegar en produccion. Habria que consultar la licencia del checkpoint original `ailabpvtltd/sravaani-nepali-english-codemix-asr` y de `ARTPARK-IISc/SraVaani-1.0`.
- Solo soporta nepalí e inglés code-mixed; no esta entrenado para otros idiomas ni para nepalí o inglés puros de forma explicita (aunque probablemente funcione, no hay datos que lo confirmen).
- No hay benchmarks publicados de WER/CER, por lo que la calidad real de transcripcion es desconocida.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos o terminologia tecnica fuera de dominio; como todo ASR, requiere revision humana en contextos criticos.
- Formato MLX exclusivo de Apple Silicon: no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU de forma directa con `parakeet-mlx`. Para otros entornos hay que usar el checkpoint NeMo original.
- La model card no documenta el dataset de entrenamiento ni sesgos conocidos; no se puede evaluar el sesgo por genero, edad, dialecto o region.
- El ejemplo de uso asume audio de 30 segundos; no se especifica el comportamiento con audios mas largos (segmentacion, ventana deslizante, etc.).
- No se documenta soporte de puntuacion, mayusculas, marcas de tiempo ni diarizacion, lo que limita su uso directo en algunos flujos de produccion sin post-procesado.

## Enlaces

- Hugging Face (esta version MLX): https://huggingface.co/officialuser/sravaani-nepali-english-codemix-asr-MLX
- Checkpoint base NeMo: https://huggingface.co/ailabpvtltd/sravaani-nepali-english-codemix-asr
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Libreria `parakeet-mlx`: no se proporciona URL en la informacion disponible (instalable via `pip install -U parakeet-mlx`)
