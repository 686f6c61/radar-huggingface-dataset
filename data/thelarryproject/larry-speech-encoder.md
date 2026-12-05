# thelarryproject/larry-speech-encoder

## Resumen

larry-speech-encoder es el primer modelo publicado por thelarryproject dentro de su fase 1, un proyecto que busca construir una pila completa de voz (codificador de unidades, decodificador y condicionamiento) usando exclusivamente datos de dominio publico, CC0 o CC-BY. El modelo es un codificador de unidades de voz (speech unit ID encoder) con una cabeza CTC auxiliar que se emplea unicamente como tarea proxy durante el entrenamiento. No es un sistema ASR pensado para produccion: su proposito real es generar IDs de unidades discretas que alimenten a un decodificador posterior de sintesis de voz con clonacion de hablante.

La arquitectura combina un frontend log-mel, un subsampling convolucional que baja de 100 Hz a 25 Hz, seis capas transformer no causales de estilo SAN-M (con atencion FSMN y memoria convolucional), una capa FSQ que cuantiza en un codebook de 15.360 codigos, otras seis capas transformer con atencion multi-cabeza tradicional y una cabeza CTC sobre un tokenizador SentencePiece. En total suma 163.618.694 parametros y el repositorio ocupa 0,7 GB en safetensors.

Su relevancia actual es metodologica: demuestra un pipeline de voz entrenado con 40.252,8 horas de audio y 3.658.563.934 tokens de vocabulario CTC, verificablemente libre de contenido NC, ND o SA. El autor reconoce que no se obtuvo consentimiento explicito de los titulares de derechos y que se asume el consentimiento por la licencia PD/CC0/CC-BY.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no causal hibrido: frontend log-mel + conv subsampling + 6 capas SAN-M (FSQ) + 6 capas MHA + cabeza CTC |
| Parametros totales | 163.618.694 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de un frontend log-mel seguido de un subsampling convolucional que reduce las caracteristicas de 100 Hz a 25 Hz (factor 4). A continuacion hay un primer bloque de seis capas transformer no causales de tipo SAN-M, que sustituyen la atencion multi-cabeza clasica por atencion FSMN con un camino de memoria convolucional (kernel de 31 antes del merge y 15 despues). Tras la tercera capa se aplica un segundo subsampling que baja a 12,5 Hz. Despues viene una capa FSQ que cuantiza en un codebook fijo de 15.360 codigos, un segundo bloque de seis capas transformer con atencion multi-cabeza tradicional y finalmente una cabeza CTC sobre el vocabulario del tokenizador SentencePiece empaquetado, mas un token blank.

El entrenamiento uso 40.252,8 horas de audio repartidas entre libriheavy-large (37.000 h), Common Voice 27.0 (1.800 h), thelarryproject/scotus (1.100 h), HiFi-TTS v1 (289,8 h), VCTK (39,3 h) y LJSpeech (23,7 h). La validacion suma 206,7 horas con splits disjuntos por hablante en CV27, scotus, VCTK y LibriSpeech, mientras que Libriheavy y HiFi-TTS comparten hablantes entre train y validacion. Se procesaron 3.658.563.934 tokens CTC en total. El codigo es una aproximacion propia al usado por CosyVoice2 para entrenar un tokenizador de voz similar, sin copia directa.

## Capacidades

- Extraccion de IDs de unidades discretas de voz mediante la capa FSQ, con un codebook de 15.360 codigos.
- Tarea proxy CTC para alineamiento de caracteristicas de voz durante el entrenamiento, con normalizacion de transcripciones estilo Whisper.
- Generacion de representaciones condicionadas por hablante y F0/armonicos para alimentar un decodificador de sintesis posterior.
- Soporte de audio en ingles unicamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio de entrada adicional.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Construccion de un tokenizador de voz para TTS: el modelo produce IDs de unidades discretas que un decodificador posterior convierte en audio sintetizado con clonacion de hablante, usando la representacion de hablante y el condicionamiento F0/armonicos.
- Investigacion en tokenizacion de voz: sirve como referencia reproducible para estudiar el efecto de FSQ con codebook de 15.360 codigos y perplexity de 5827 sobre la calidad de reconstruccion.
- Pipeline de sintesis con clonacion de voz: combinado con un decodificador entrenado aparte, permite generar habla plausible de un hablante dado a partir de sus IDs de unidad y su embedding de hablante.
- Estudio de cumplimiento de licencias: al estar entrenado solo con PD, CC0 y CC-BY, es util como base para proyectos que necesitan trazabilidad legal del dato de entrenamiento.
- Benchmark de tareas proxy CTC: permite comparar el impacto de la cuantizacion FSQ sobre el WER de alineamiento en distintos dominios (Common Voice, LibriSpeech, SCOTUS, VCTK).
- Prototipado de frontends de voz en investigacion academica: el modelo es pequeno (0,7 GB) y puede ejecutarse en entornos con recursos limitados para experimentos de representacion de habla.
- Analisis de diversidad de codebook: la metrica de uso del codebook (0,999) y su perplexity permiten evaluar la salud del espacio de codigos en tareas de cuantizacion de voz.

## Benchmarks y rendimiento

Resultados de la tarea proxy CTC con decodificacion greedy y normalizacion estilo Whisper sobre etiquetas y salidas:

| Conjunto | WER normalizado |
|---|---|
| Media ponderada de todos los datasets | ~5,52 % |
| cv27 | ~13,4 % |
| hifi-tts-all | ~0,510 % |
| libriheavy-test-clean-large | ~3,39 % |
| libriheavy-test-other-large | ~6,56 % |
| librispeech-asr | ~5,00 % |
| scotus | ~4,33 % |
| vctk | ~1,27 % |

Metricas del codebook FSQ:

| Metrica | Valor |
|---|---|
| Perplexity del codebook | 5827 |
| Uso del codebook | 0,999 (99,9 % de codigos vistos en una pasada completa) |
| Tamano del codebook | 15.360 codigos |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la proxy CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 segun el tamano del repositorio; no se dispone de cifras oficiales para otras precisiones.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2 GB de VRAM deberia poder cargar los pesos; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (163,6 M de parametros).
- Opciones de despliegue: la libreria oficial es `larry`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larry-speech-encoder | 163,6 M | no disponible | Codificador de unidades de voz + CTC proxy | cc-by-4.0 | Hugging Face |
| CosyVoice2 tokenizer | no disponible | no disponible | Tokenizador de voz para TTS | apache-2.0 (codigo) | GitHub QwenAudio/CosyVoice |
| HuBERT / Wav2Vec2 (referencia) | no disponible en la informacion | no disponible | Representaciones de voz auto-supervisadas | varía | Hugging Face |

La comparacion con CosyVoice2 se basa en que el autor declara que su codigo es una aproximacion al usado por ese proyecto. No se dispone de datos de rendimiento comparables entre ambos.

## Limitaciones y advertencias

- El modelo no esta pensado para ASR ni para alineamiento CTC en produccion; la capa de cuantizacion degrada el rendimiento y no se ha estudiado su impacto concreto.
- Solo soporta ingles.
- El WER en Common Voice 27 es notablemente alto (~13,4 %) en comparacion con otros dominios.
- No se obtuvo consentimiento explicito de los titulares de derechos originales; se asume consentimiento por la licencia PD/CC0/CC-BY, lo que puede ser discutible legalmente.
- Riesgo de alucinacion en la tarea proxy CTC: no se documenta, pero la decodificacion greedy puede producir transcripciones incorrectas.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero el modelo depende de un decodificador posterior no incluido en este repositorio.
- El uso del codebook es del 99,9 %, pero la perplexity de 5827 frente al maximo de 15.360 indica que la distribucion de codigos no es uniforme.
- No hay informacion sobre sesgos demograficos o de acento en los datos de entrenamiento.
- La validacion de Libriheavy y HiFi-TTS comparte hablantes con train, lo que puede inflar las metricas en esos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/thelarryproject/larry-speech-encoder
- Repositorio del proyecto: https://github.com/Mekadrom/larry
- CosyVoice (referencia de codigo): https://github.com/QwenAudio/CosyVoice
- Paper arXiv 2407.05407: https://arxiv.org/abs/2407.05407
- Paper arXiv 2412.10117: https://arxiv.org/abs/2412.10117
- Paper arXiv 2505.17589: https://arxiv.org/abs/2505.17589
- Diagrama de linaje: https://huggingface.co/thelarryproject/larry-speech-encoder/resolve/main/docs/provenance.png
