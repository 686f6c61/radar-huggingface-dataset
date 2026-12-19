# nurikw3/stt_kk_ru_fastconformer_kazmedspeech

## Resumen

`nurikw3/stt_kk_ru_fastconformer_kazmedspeech` es un modelo de reconocimiento automatico del habla (ASR) en kazajo y ruso, especializado en discurso medico con alternancia de idiomas (code-switching kazajo-ruso). Lo desarrolla el usuario nurikw3 como un fine-tuning de `nvidia/stt_kk_ru_fastconformer_hybrid_large`, un modelo FastConformer hibrido con cabezales TDT y CTC de 115 millones de parametros, entrenado sobre el split `recorded` del dataset KazMedSpeech (132,8 horas de audio).

El modelo resuelve un problema muy concreto: transcribir consultas y dictados medicos en un entorno bilingue donde el hablante mezcla kazajo y ruso dentro de la misma frase, algo frecuente en la practica clinica de Kazajistan. Su relevancia radica en que iguala o supera ligeramente al mejor sistema publicado en el paper del dataset (Whisper large-v3-turbo fine-tuned, ~809M de parametros) con un modelo aproximadamente 7 veces mas pequeno, lo que facilita el despliegue en infraestructura modesta.

Se distribuye en formato NeMo (`.nemo`) junto con un modelo de lenguaje n-grama opcional (`kmed_tok6.arpa`) para decodificacion con beam search y shallow fusion. La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido con cabezales TDT (Transducer) y CTC |
| Parametros totales | 115M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk), ruso (ru), con soporte de code-switching entre ambos |
| Licencia | cc-by-4.0 |
| Formato de pesos | NeMo (`.nemo`); incluye `kmed_tok6.arpa` como LM opcional |
| Tamano del repositorio | 0,6 GB |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Tokenizer | SentencePiece unigram, 1024 tokens |
| Libreria | NeMo (`nemo_toolkit[asr]`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_kk_ru_fastconformer_hybrid_large`, un FastConformer (variante de Conformer con downsampling de atencion) de 115M de parametros con dos cabezales de decodificacion: TDT (Token-and-Duration Transducer), que predice simultaneamente tokens y duraciones, y CTC, mucho mas rapido pero algo menos preciso. El fine-tuning se realizo exclusivamente sobre el split `recorded/train` de KazMedSpeech: 31.891 clips y 132,8 horas de audio; el subconjunto sintetico del dataset no se utilizo. Los objetivos se normalizaron con el normalizador oficial `kk-v1` y se mantuvo el tokenizer original (SentencePiece unigram de 1024 tokens, con un 0,3 % de tokens `<unk>` en entrenamiento).

La funcion de perdida es hibrida (TDT + CTC), segun la model card. Ademas del checkpoint se publica `kmed_tok6.arpa`, un modelo de lenguaje de 6-gramas a nivel de token construido con Kneser-Ney interpolado a partir de las transcripciones de `train`, pensado para beam search con shallow fusion en NeMo (`NGramGPULanguageModel`). El ARPA almacena cada id BPE `i` como el caracter `chr(i + 100)` (offset por defecto de NeMo). Se probo tambien phrase boosting de terminos medicos con arbol de boosting en GPU, pero empeoro tanto WER como TER en todos los pesos probados, probablemente porque las formas superficiales aglutinantes del kazajo no coinciden con las formas listadas; no se recomienda con este modelo.

## Capacidades

- Reconocimiento automatico del habla en kazajo, ruso y frases con code-switching kazajo-ruso dentro de un mismo enunciado.
- Transcripcion de vocabulario medico especializado (terminos clinicos), con metrica especifica de term error rate (TER).
- Decodificacion dual: cabezal TDT (mayor precision) y cabezal CTC (~40 veces mas rapido con un coste de ~0,5 puntos de WER).
- Decodificacion con beam search y modelo de lenguaje n-grama integrado mediante shallow fusion.
- Salida en cirilico en minusculas (se conserva latin donde el corpus de entrenamiento lo tiene), sin puntuacion.
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado clinico en consulta: transcribir notas medicas dictadas por profesionales que alternan kazajo y ruso, usando el cabezal TDT para maxima precision en terminologia clinica (TER de 21,10 % en test con beam + LM).
- Sistemas de historia clinica electronica: integrar la transcripcion como paso previo a la extraccion de entidades medicas, aprovechando que el modelo esta afinado sobre vocabulario del dominio.
- Telemedicina y consultas remotas: procesar grabaciones de 16 kHz mono en servidores modestos gracias a los 115M de parametros, con opcion de usar CTC para transcripcion rapida de grandes volumenes.
- Subtitulado y documentacion de sesiones clinicas: generar transcripciones en tiempo casi real con el cabezal CTC (~40 veces mas rapido que TDT) cuando la latencia prima sobre la precision.
- Investigacion en NLP medico bilingue: usar las transcripciones como corpus de entrada para estudios de terminologia o modelos posteriores, con la ventaja de que el modelo ya maneja el cambio de idioma intra-frase.
- Procesamiento por lotes de archivos historicos: decodificar horas de audio archivado con beam search + 6-grama en GPU para obtener la mejor calidad posible sin intervencion manual.
- Asistencia a la accesibilidad: transcripcion de contenido hablado en kazajo y ruso para personas con discapacidad auditiva en contextos sanitarios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `recorded` de KazMedSpeech (normalizacion oficial `kk-v1`; errores en %). El split de test tiene 719 clips (3,0 h) y el de dev 645 clips (2,7 h). Los ajustes de decodificacion (beam, peso del LM) se eligieron solo en dev y test se decodifico una unica vez con la configuracion elegida.

Test (719 clips, 3,0 h):

| Sistema | Parametros | Decodificacion | WER | TER |
|---|---:|---|---:|---:|
| Este modelo, cabezal TDT | 115M | beam 4 + LM 6-grama (α = 0,05) | 15,41 | 21,10 |
| Este modelo, cabezal TDT | 115M | greedy | 15,67 | 21,68 |
| Este modelo, cabezal CTC | 115M | greedy | 16,16 | 23,26 |
| Whisper large-v3-turbo fine-tuned (paper del dataset) | ~809M | greedy | 15,8 | 21,9 |
| OmniASR LLM 1B v2 fine-tuned (paper del dataset) | ~1B | greedy | 17,6 | 23,8 |
| MMS 1B fine-tuned (paper del dataset) | ~1B | greedy | 23,1 | 35,0 |
| `nvidia/stt_kk_ru_fastconformer_hybrid_large` (antes del fine-tuning), TDT | 115M | greedy | 22,43 | 27,69 |

Dev (645 clips, 2,7 h):

| Sistema | Decodificacion | WER | TER |
|---|---|---:|---:|
| Este modelo, TDT | beam 4 + LM 6-grama (α = 0,05) | 14,82 | 20,41 |
| Este modelo, TDT | greedy | 14,94 | 20,93 |
| Este modelo, CTC | greedy | 15,51 | 21,73 |
| Modelo base (antes del fine-tuning), TDT | greedy | 22,28 | 28,53 |

Desglose del test por idioma con TDT greedy: kazajo dominante sin cambio de idioma 14,02 WER; ruso dominante 12,68; code-switched 17,94. La ventaja sobre el mejor sistema publicado es pequena (−0,4 WER / −0,8 TER con beam + LM; −0,1 / −0,2 greedy en 719 clips) y debe leerse como "igual o ligeramente mejor", no como una mejora decisiva.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 115M de parametros en precision completa (fp32) el checkpoint ocupa del orden de 0,5 GB, y el repositorio completo pesa 0,6 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) deberia ser suficiente; el LM n-grama usa `NGramGPULanguageModel`, que requiere CUDA para el beam search con LM.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de 115M de parametros; no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: NeMo (`pip install "nemo_toolkit[asr]"`) con `ASRModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo NeMo de ASR).
- Latencia y throughput: el cabezal CTC es aproximadamente 40 veces mas rapido que TDT, con un coste de ~0,5 puntos de WER. No se publican cifras absolutas de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER test (greedy) | TER test | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Este modelo (TDT, beam + LM) | 115M | kk, ru (code-switching) | 15,41 | 21,10 | CC-BY-4.0 | Hugging Face |
| Este modelo (TDT, greedy) | 115M | kk, ru (code-switching) | 15,67 | 21,68 | CC-BY-4.0 | Hugging Face |
| Whisper large-v3-turbo fine-tuned | ~809M | multilingue | 15,8 | 21,9 | no disponible en la informacion | paper del dataset |
| OmniASR LLM 1B v2 fine-tuned | ~1B | multilingue | 17,6 | 23,8 | no disponible en la informacion | paper del dataset |
| MMS 1B fine-tuned | ~1B | multilingue | 23,1 | 35,0 | no disponible en la informacion | paper del dataset |
| `nvidia/stt_kk_ru_fastconformer_hybrid_large` (base) | 115M | kk, ru | 22,43 | 27,69 | no disponible en la informacion | Hugging Face |

La comparativa muestra que el fine-tuning reduce el WER del modelo base en unos 7 puntos y que el modelo iguala a sistemas 7 veces mayores con una fraccion de los parametros.

## Limitaciones y advertencias

- Margen de mejora muy estrecho frente a Whisper large-v3-turbo fine-tuned (−0,4 WER / −0,8 TER con beam + LM): no debe presentarse como una mejora decisiva.
- El modelo de lenguaje 6-grama se construyo con las mismas transcripciones de entrenamiento, por lo que solapa con el LM interno (prediction network) del modelo; pesos de LM ≥ 0,1 empeoraron los resultados en dev.
- El phrase boosting de terminos medicos empeoro WER y TER en todos los pesos probados; no se recomienda con este modelo.
- Salida sin puntuacion y en minusculas (cirilico, con latin donde el corpus lo tiene); no genera mayusculas ni signos.
- Entrenado solo con el split `recorded` (132,8 h); el subconjunto sintetico del dataset no se uso, lo que puede limitar la cobertura de acentos o condiciones acusticas no representadas.
- El code-switching presenta peor rendimiento que los enunciados monolingues (17,94 WER frente a 14,02 en kazajo y 12,68 en ruso).
- Riesgo de alucinacion y errores en terminos medicos: el TER de ~21 % implica que una de cada cinco apariciones de terminos clinicos de referencia no aparece en la hipotesis, lo que exige revision humana en contextos clinicos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nurikw3/stt_kk_ru_fastconformer_kazmedspeech
- Modelo base: https://huggingface.co/nvidia/stt_kk_ru_fastconformer_hybrid_large
- Dataset KazMedSpeech: https://huggingface.co/datasets/NU-UWaterloo-MedAI/KazMedSpeech
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
