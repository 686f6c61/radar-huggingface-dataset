# ozankaraali/qitv-asr-tr-parakeet

## Resumen

QiTV ASR Turkish Parakeet TDT 0.6B es un modelo de reconocimiento automático del habla (ASR) para turco e inglés, publicado por el desarrollador independiente ozankaraali como parte del proyecto QiTV de subtitulado en directo. Se trata de un ajuste fino del modelo NVIDIA Parakeet TDT 0.6B v3, una arquitectura FastConformer con decodificador TDT (token-and-duration transducer), adaptado a dominio televisivo y conversacional mediante aproximadamente 7.700 horas de audio en turco y 645 horas en inglés.

El modelo resuelve un problema concreto: generar subtítulos de calidad en turco de forma offline, sobre CPU y sin coste por minuto, preservando marcas de tiempo nativas a nivel de palabra (tramas de 80 ms) y decodificación voraz sin modelo de lenguaje externo. Su relevancia actual radica en que combina un rendimiento competitivo en benchmarks públicos turcos (FLEURS 7,8 % WER, YouTube talk 19,5 %) con velocidad de ejecución en hardware antiguo: 0,12-0,15× tiempo real en un Intel i7-7820HQ de hace ocho años con cuantización int8.

El repositorio incluye pesos en formato NeMo (fp32) y ONNX int8 listos para sherpa-onnx, que es el runtime que emplea QiTV en producción. La licencia CC BY 4.0 permite uso comercial y modificación con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) + decodificador/joiner TDT (transducer) con LSTM de 2 capas |
| Parametros totales | 619 M (0,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; soporta tramos continuos de 25-45 s o mas sin bucles de repeticion) |
| Tipos de cuantizacion | int8 (ONNX, pesos QUInt8 por canal; front-end de subsampling y convoluciones depthwise en fp32), fp32 (checkpoint NeMo) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | NeMo (.nemo, fp32, 2,48 GB), ONNX int8 (encoder, decoder, joiner), SentencePiece unigram (tr.model, 2.048 piezas) |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Vocabulario | 2.048 piezas SentencePiece unigram con mayusculas y puntuacion |
| Tamano del repo | 3,2 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet TDT 0.6B v3, un transducer TDT con encoder FastConformer de 24 capas y decodificador/joiner LSTM de 2 capas. El ajuste fino se realizo sobre aproximadamente 7.700 horas de habla turca y 645 horas de habla inglesa, con un vocabulario SentencePiece unigram de 2.048 piezas que preserva mayusculas y puntuacion en ambos idiomas. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion; el pipeline es de ASR supervisado clasico.

La innovacion tecnica destacable es la cuantizacion int8 disenada para ejecucion exacta en CPUs x86 sin VNNI: los pesos se cuantizan con QUInt8 por canal, mientras que el front-end de subsampling (`/pre_encode/`) y las 24 capas de convolucion depthwise (unos 0,9 MB) permanecen en fp32 para no perder WER respecto a fp32. El decodificador TDT emite duraciones por token, lo que permite marcas de tiempo nativas de 80 ms sin post-procesado. La decodificacion es voraz (greedy) y no requiere modelo de lenguaje externo, lo que reduce latencia y dependencias.

## Capacidades

- Transcripcion de voz a texto en turco e ingles con un unico modelo.
- Marcas de tiempo nativas a nivel de palabra y duraciones TDT (tramas de 80 ms).
- Decodificacion voraz sin modelo de lenguaje externo ni beam search.
- Texto con mayusculas y puntuacion listo para subtitulos.
- Normalizacion de numeros escritos en palabras ("on yedi" en lugar de "17"), con scripts de conversion a digitos incluidos en el repositorio de codigo.
- Manejo de audio largo (25-45 s o mas) sin bucles de repeticion, a diferencia de modelos seq2seq.
- Ejecucion offline en CPU con los ficheros ONNX int8.
- Integracion con sherpa-onnx 2.0.1 y NeMo 3.0.0.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Subtitulado en directo de television y cine en turco: el modelo genera texto con puntuacion y marcas de tiempo de 80 ms, adecuado para incrustar subtitulos sincronizados en reproductores, con ejecucion offline en el dispositivo del espectador.
- Accesibilidad para personas sordas o con discapacidad auditiva: al correr en CPU sin conexion, permite ofrecer subtitulos gratuitos en aplicaciones de escritorio o movil sin depender de servicios en la nube ni coste por minuto.
- Aprendizaje de turco: la transcripcion cased y punctuated con numeros en palabras facilita la lectura a estudiantes, y el modo offline permite practicar sin enviar audio a terceros.
- Transcripcion de reuniones y entrevistas bilingues turco-ingles: el modelo unico evita cambiar de motor al alternar idiomas y soporta tramos largos sin bucles de repeticion.
- Procesamiento por lotes de archivo audiovisual: los ficheros ONNX int8 permiten desplegar en servidores sin GPU y procesar horas de audio a 0,12-0,15× tiempo real en CPU de dos hilos.
- Investigacion y ajuste fino: el checkpoint NeMo fp32 y los scripts publicos permiten reentrenar sobre dominios especificos (medico, legal, dialectos) partiendo de un modelo ya adaptado al turco conversacional.
- Aplicaciones de privacidad estricta: al no salir el audio de la maquina, encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER, salvo indicacion):

| Conjunto | Resultado |
|---|---|
| Drama A (TV turca) | 12,0 % |
| Drama B (TV turca) | 14,0 % |
| Drama C (TV turca) | 17,1 % |
| Canciones (letras cantadas) | 34,2 % |
| YouTube talk (turco) | 19,5 % |
| FLEURS (turco) | 7,8 % |
| VoxPopuli (ingles) | 6,9 % |
| Audio largo de 45 s | 16,5 % (frente a 240 %+ de modelos seq2seq) |

Comparaciones citadas en la model card: en Common Voice 27.0, mihu-v2 obtiene 6,0 % y balbal-v2 7,0 %, mejores que este modelo; en clips cortos de Drama A/B, Moonshine Medium con su LM LSTM de 34 M esta ligeramente por delante en WER, aunque Parakeet lidera en CER, Drama C, canciones, YouTube, FLEURS, ingles, audio largo y velocidad en CPU. En velocidad, int8 greedy corre a 0,12-0,15× tiempo real en un i7-7820HQ de 2 hilos sin VNNI, aproximadamente 3× mas rapido que Moonshine Medium con 4-beam + LM LSTM.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU; en GPU, el checkpoint fp32 de 2,48 GB requiere al menos 4 GB de VRAM para inferencia en fp32 y menos con cuantizacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas para fp32 (RTX 3060, RTX 4090, A100, H100); el modo ONNX int8 esta pensado para CPU.
- CPU: funciona en CPUs x86 sin VNNI; probado en Intel i7-7820HQ (8 anos, 2 hilos) a 0,12-0,15× tiempo real.
- Cabe en GPU de consumo: si, en RTX 3060 o superiores para fp32; el modo int8 esta orientado a CPU.
- Opciones de despliegue: sherpa-onnx 2.0.1 (recomendado, formato ONNX int8), NeMo 3.0.0 (PyTorch, fp32). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de ASR transducer).
- Latencia y throughput: 0,12-0,15× tiempo real en i7-7820HQ con 2 hilos e int8; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER relevante | Licencia | Runtime |
|---|---|---|---|---|---|
| qitv-asr-tr-parakeet | 619 M | tr, en | FLEURS 7,8 %; VoxPopuli EN 6,9 %; Drama C 17,1 % | CC BY 4.0 | sherpa-onnx, NeMo |
| mihu-v2 (turkish-stt-66m-v2) | 66 M | tr | Common Voice 6,0 % | no disponible en la informacion | no disponible |
| balbal-v2 | no disponible | tr | Common Voice 7,0 % | no disponible en la informacion | no disponible |
| Moonshine Medium (con LM LSTM 34 M) | 238 M (variante QiTV) | tr | Mejor WER en Drama A/B cortos; peor en Drama C, canciones, YouTube, FLEURS, audio largo y velocidad CPU | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- En habla leida de Common Voice 27.0, modelos turcos mas pequenos como mihu-v2 (6,0 %) y balbal-v2 (7,0 %) superan a este modelo; no es el mejor en lectura limpia.
- En clips cortos de Drama A/B, Moonshine Medium con LM LSTM esta ligeramente por delante en WER.
- El rendimiento en letras cantadas es notablemente peor (34,2 % WER).
- Solo cubre turco e ingles; no se documentan otros idiomas.
- No se especifican sesgos demograficos, dialectales ni de genero en la informacion disponible; al entrenarse con television y benchmarks publicos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion inherente a modelos transducer, aunque la model card afirma ausencia de bucles de repeticion en audio largo; no se aportan garantias formales.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base NVIDIA Parakeet TDT 0.6B v3 por si imponen restricciones adicionales.
- El modelo escribe tacos tal cual se dicen, lo que puede requerir filtrado en aplicaciones familiares o infantiles.
- No se documenta soporte para tool calling, agentes ni otras capacidades mas alla de ASR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozankaraali/qitv-asr-tr-parakeet
- Modelo base NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio QiTV (aplicacion de subtitulos): https://github.com/ozankaraali/QiTV
- Scripts de entrenamiento y evaluacion: https://github.com/ozankaraali/qitv-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo hermano Moonshine Mid: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid
- Modelo hermano Moonshine Small: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-small
- Modelo hermano Conformer streaming: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- mihu-v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
- balbal-v2: https://huggingface.co/erayyapagci/balbal-v2
