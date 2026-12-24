# Sparkplugx1904/icefall-id

## Resumen

`icefall-id` es un modelo de reconocimiento automático del habla (ASR) para indonesio con mezcla de codigo indonesio-ingles, desarrollado por el usuario Sparkplugx1904 sobre el framework icefall (k2-fsa). Emplea una arquitectura Zipformer2 con dos cabezales de salida: un transductor (RNN-T) pensado para despliegue con listas de palabras clave (*hotwords*) y un cabezal CTC para decodificacion con grafo HLG construido a partir de modelos KenLM de 3-gramas directo e inverso. Con 58,25 millones de parametros y un vocabulario BPE de 8001 tokens, esta disenado para inferencia en CPU sin los bucles de retroalimentacion que Whisper presenta en audio silencioso, ya que el transductor emite *blank* de forma estructural.

El entrenamiento se ha realizado sobre aproximadamente 38 horas verificadas del split de entrenamiento de Mozilla Common Voice 27.0 en indonesio, mas 519 enunciados del dominio voiceoftrisma, durante 4 epocas en una unica GPU T4 de Colab (0,37 horas registradas en la primera fase). El checkpoint marcado como mejor corresponde a la epoca 3, con una perdida CTC de 0,046 y una perdida de transductor de 0,031. El repositorio ocupa 16,2 GB e incluye checkpoints, modelos de lenguaje, tokenizador y codigo de entrenamiento.

Su relevancia actual radica en ser un ejemplo de modelo ASR compacto y orientado a CPU para un idioma poco cubierto, publicado bajo licencia MIT, con el codigo de entrenamiento y los artefactos de decodificacion incluidos. No obstante, la informacion publicada reconoce que todavia no existen metricas WER medidas, por lo que debe considerarse un modelo en fase temprana de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (6 stacks, factores de downsampling 1,2,4,8,4,2) + transductor stateless (embedding + Conv1d, dim 384) y cabezal CTC |
| Parametros totales | 58,25 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) con mezcla de codigo ingles (en) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`); no se indican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2 implementada en icefall (k2 + lhotse + PyTorch). El encoder tiene 6 stacks con dimensiones `encoder_dim` de 192, 240, 336, 432, 336 y 240, dimensiones feedforward de 333, 499, 666, 998, 666 y 499, y numeros de capas de 2, 2, 3, 4, 3 y 2 respectivamente, con factores de downsampling 1, 2, 4, 8, 4 y 2. Sobre el encoder se anaden dos cabezales: un transductor stateless (embedding + Conv1d de dimension 384) entrenado con `k2.rnnt_loss_simple` y un cabezal CTC; ambas perdidas se calculan en fp32 y se normalizan por token. El vocabulario es BPE de 8000 tokens generado con SentencePiece mas el token *blank* (8001 en total), con pesos ajustados para el dominio.

La configuracion de entrenamiento usa tasa de aprendizaje 0.003 con calentamiento de 500 pasos, recorte de gradiente con norma maxima 5.0, planificador de calentamiento lineal seguido de decaimiento del 0,85 por epoca, fp16 en el resto del calculo y lotes de 8 con duracion maxima de 300 segundos. Los datos proceden de aproximadamente 38 horas verificadas de Common Voice 27.0 en indonesio (split de entrenamiento) y 519 enunciados del dominio voiceoftrisma. Se completaron 4 epocas en 0,37 horas en una T4 de Colab; la perdida de transductor bajo de 11,870 a 0,031 y la de CTC de 9,843 a 0,046, con el mejor checkpoint en la epoca 3. El repositorio incluye ademas modelos KenLM de 3-gramas directo e inverso (`lm_fwd.bin`, `lm_rev.bin`) para construir el grafo HLG de decodificacion CTC.

## Capacidades

- Reconocimiento de voz en indonesio con mezcla de codigo indonesio-ingles.
- Decodificacion con transductor y soporte de listas de palabras clave (*hotwords*) para sesgar el reconocimiento hacia terminos de dominio.
- Decodificacion CTC con grafo HLG derivado de KenLM de 3-gramas directo e inverso.
- Inferencia orientada a CPU: el transductor emite *blank* de forma estructural en audio silencioso, evitando los bucles de retroalimentacion tipicos de modelos autorregresivos como Whisper.
- Entrenamiento y reanudacion reproducibles mediante cuaderno de Colab (`icefall_id_colab.ipynb`) con modos `test`, `prod` y `CONTINUE`.
- No se documentan capacidades de traduccion, resumen, *tool calling*, agentes, vision ni audio mas alla del reconocimiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en indonesio: el modelo puede procesar audio de hasta 300 segundos por lote en entrenamiento y, en inferencia, transcribir conversaciones con terminos en ingles tecnico gracias a la mezcla de codigo soportada.
- Subtitulado o indexacion de contenido audiovisual en indonesio: al ejecutarse en CPU con 58,25 M de parametros, permite desplegar transcripcion por lotes en servidores sin GPU para generar subtitulos o indices de busqueda.
- Asistentes de voz para atencion al cliente: el cabezal transductor con *hotwords* permite sesgar el reconocimiento hacia nombres de producto, entidades o jerga del dominio, algo util en menus y consultas telefonicas.
- Dictado y entrada de voz en aplicaciones de escritorio o movil: el tamano reducido y la ausencia de bucles de retroalimentacion en silencios lo hacen adecuado para dictado continuo en dispositivos de bajos recursos.
- Investigacion en ASR para idiomas de bajos recursos: el repositorio incluye codigo de entrenamiento, tokenizador, modelos de lenguaje y checkpoints, lo que facilita reproducir el pipeline de icefall con nuevos corpus de indonesio.
- Adaptacion a dominio mediante KenLM y HLG: los modelos `lm_fwd.bin` y `lm_rev.bin` permiten construir grafos de decodificacion especificos para vocabularios tecnicos o sectoriales en sherpa-onnx.
- Evaluacion comparativa de arquitecturas Zipformer en CPU: util como linea base ligera frente a modelos autorregresivos multilingues en pruebas de latencia y consumo en entornos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reconoce explicitamente que todavia no hay metricas WER medidas. Solo se reportan las perdidas de entrenamiento por epoca:

| Epoca | Lote | Perdida transductor | Perdida CTC | Tiempo transcurrido (h) |
|---|---|---|---|---|
| 1 | 3830 | 11,870 | 9,843 | 0,37 |
| 1 | 3830 | 0,107 | 0,116 | 0,27 |
| 2 | 733 | 0,057 | 0,076 | 0,10 |
| 3 | 733 | 0,031 | 0,046 | 0,30 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 58,25 M de parametros en fp32 el modelo ocupa del orden de 230 MB solo en pesos, y menos en fp16 o int8, aunque la model card no publica cifras de memoria.
- GPU recomendadas: no se indican para inferencia; el entrenamiento se realizo en una unica NVIDIA T4 de Colab.
- Cabida en GPU de consumo: por el numero de parametros (58,25 M) cabe holgadamente en cualquier GPU de consumo, desde GTX 1650 en adelante, aunque no se ha verificado oficialmente.
- Opciones de despliegue: sherpa-onnx para transductor con `hotwords_file` y para CTC con HLG; el propio repositorio incluye scripts de inferencia y un cuaderno de Colab para entrenamiento y reanudacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. La comparativa siguiente se limita a caracteristicas estructurales conocidas de alternativas de ASR en indonesio; los datos del modelo principal proceden de su model card y los de las alternativas no estan verificados en esta fuente.

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| icefall-id (este modelo) | 58,25 M | no disponible | MIT | Hugging Face, 0 descargas, 1 like |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- No hay metricas WER publicadas; la model card indica que solo habia completado una epoca cuando se redacto y que las cifras actuales son perdidas de entrenamiento, no de evaluacion.
- La decodificacion CTC con HLG (adaptacion completa de dominio) no se ha probado; la ruta transductor con *hotwords* en sherpa-onnx es la mas contrastada.
- El entrenamiento se limita a 4 epocas sobre aproximadamente 38 horas de Common Voice y 519 enunciados de dominio; el riesgo de sobreajuste y de bajo rendimiento en acentos o ruido no evaluados es alto.
- No hay informacion sobre sesgos del modelo, calidad en habla espontanea, ni comportamiento en ingles puro.
- El repositorio ocupa 16,2 GB, con checkpoints completos y modelos de lenguaje; el coste de almacenamiento y descarga es considerable para un modelo de 58,25 M de parametros.
- La reanudacion del entrenamiento depende de ficheros auxiliares (`best_state.txt`) para no reiniciar el mejor checkpoint; el autor senala un limite de 128 commits diarios en Hugging Face que restringe las copias de seguridad a una por epoca.
- Aunque la licencia es MIT, conviene revisar las condiciones de los corpus de entrenamiento (Common Voice 27.0 y voiceoftrisma) antes de uso comercial.
- El modelo esta etiquetado como `region:us` y sin campo de pipeline declarado; no se documentan pesos cuantizados ni formatos GGUF, lo que limita el despliegue directo en herramientas como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Sparkplugx1904/icefall-id
- Repositorio del autor en Hugging Face (archivos y README): https://huggingface.co/Sparkplugx1904/icefall-id/tree/main
- Framework icefall (k2-fsa): no se proporciona enlace en la informacion disponible
- Paper de Zipformer: no se proporciona enlace en la informacion disponible
- Documentacion de sherpa-onnx: no se proporciona enlace en la informacion disponible
