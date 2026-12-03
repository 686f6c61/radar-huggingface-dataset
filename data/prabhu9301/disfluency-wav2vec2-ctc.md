# Prabhu9301/disfluency-wav2vec2-ctc

## Resumen

disfluency-wav2vec2-ctc es un modelo de reconocimiento automatico del habla (ASR) obtenido por ajuste fino de ai4bharat/indicwav2vec-hindi, un modelo wav2vec2 preentrenado para hindi desarrollado por AI4Bharat. El autor del ajuste es Prabhu9301 y el modelo esta publicado con licencia Apache 2.0 en Hugging Face. Su proposito declarado, a partir del nombre, es la transcripcion de audio con disfluencias (tartamudeos, repeticiones, pausas y falsos comienzos), un fenomeno poco cubierto por los corpus ASR convencionales.

El modelo emplea una arquitectura wav2vec2 con cabecera CTC (Connectionist Temporal Classification), lo que permite mapear directamente secuencias de audio a secuencias de caracteres o subpalabras sin necesidad de un modelo de lenguaje externo acoplado. Cuenta con 315.508.420 parametros totales y se distribuye en formato safetensors, con un repositorio de 18,9 GB. La model card es practicamente automatica y no documenta el conjunto de datos de entrenamiento ni los idiomas cubiertos, lo que limita la trazabilidad del ajuste.

La relevancia de este modelo es acotada pero especifica: cubre un nicho, el tratamiento de habla disfluente, que interesa a investigadores en linguistica clinica, logopedia computacional y sistemas de transcripcion de entrevistas reales. No obstante, el rendimiento declarado es modesto (WER de 0,3887 en validacion) y la informacion publicada es escasa, por lo que debe tratarse como un artefacto experimental mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC |
| Parametros totales | 315.508.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la configuracion de wav2vec2; no documentada) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | no disponible (el modelo base es hindi; el idioma del ajuste no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un transformer encoder que opera sobre representaciones convolucionales de la forma de onda de audio y que en este caso se acopla a una cabecera CTC para la decodificacion de la transcripcion. Parte del checkpoint ai4bharat/indicwav2vec-hindi, un modelo preentrenado por AI4Bharat sobre audio en hindi, lo que implica que las representaciones acusticas iniciales estan sesgadas hacia ese idioma. El ajuste fino se realizo con el Trainer de Hugging Face y los hiperparametros declarados en la model card: learning rate de 1e-5, batch efectivo de 32 (batch de 8 con acumulacion de gradiente de 4), 15 epocas, scheduler lineal con 60 pasos de calentamiento, optimizador AdamW con betas (0,9; 0,999) y precision mixta nativa AMP.

No se especifica el conjunto de datos de entrenamiento: la model card indica "None dataset" y deja sin cubrir las secciones de descripcion, usos previstos y datos de evaluacion. Tampoco se documenta si hubo aumentacion de datos, balanceo de clases ni estrategia de filtrado de disfluencias. El numero de pasos de entrenamiento es muy bajo (390 pasos totales en 15 epocas), lo que sugiere un corpus pequeno. No se declara ningun proceso de RLHF ni de ajuste por preferencias, algo por otra parte esperable en un modelo CTC de ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) mediante decodificacion CTC sobre audio en formato de onda.
- Transcripcion orientada a habla disfluente, segun el nombre del modelo; la model card no detalla el fenomeno cubierto ni el etiquetado empleado.
- Salida a nivel de caracteres o subpalabras mediante el vocabulario CTC del modelo base, no documentado en el repo.
- No soporta tool calling ni function calling: es un modelo acustico, no un modelo de lenguaje generativo.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues no documentadas; el modelo base es especifico de hindi.
- No dispone de modo thinking, vision ni audio generativo; unicamente consume audio y produce texto.

## Casos de uso

- Transcripcion de entrevistas clinicas con habla disfluente: el modelo puede procesar grabaciones de pacientes con tartamudeo y generar transcripciones que preserven las repeticiones y pausas, utiles para analisis logopedicos. Es adecuado por su ajuste especifico, aunque el WER de 0,3887 exige revision humana.
- Investigacion en linguistica clinica: permite extraer metricas de fluidez (ratio de disfluencias, longitud media de emision) sobre corpus de audio anotados, sirviendo como primer paso de un pipeline de analisis.
- Prototipado de asistentes de voz tolerantes a disfluencias: el modelo puede integrarse en un sistema de dictado que no penalice las pausas y repeticiones del hablante, dado que fue ajustado sobre ese tipo de material.
- Generacion de subtitulos para contenido audiovisual en hindi: al heredar el modelo base indicwav2vec-hindi, puede emplearse para transcribir audio en hindi, siempre que se valide el idioma real del ajuste.
- Benchmark de referencia en investigacion ASR: sirve como linea base para comparar tecnicas de normalizacion de disfluencias, ya que publica curvas de perdida y WER por epoca.
- Filtrado y minado de corpus: puede transcribir grandes volumenes de audio para identificar segmentos con disfluencias y construir datasets especializados, aunque su tamano (315 M de parametros) obliga a desplegarlo en GPU.
- Educacion y practica de diccion: un sistema de transcripcion tolerante a disfluencias puede dar retroalimentacion a estudiantes que practican pronunciacion, comparando la salida del modelo con la referencia.

## Benchmarks y rendimiento

La model card declara un unico resultado en el conjunto de evaluacion: perdida de 2,1139 y WER de 0,3887. La model-index no contiene resultados adicionales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo esperable al tratarse de un modelo ASR.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 2,1139 |
| WER (evaluacion) | 0,3887 |
| Epocas | 15 |
| Pasos totales | 390 |

Evolucion del WER por epoca (seleccion): 0,4402 en la epoca 1; 0,4092 en la 4; 0,3932 en la 9; 0,3887 en la 15. La curva muestra una mejora marginal a partir de la epoca 10, con una meseta en torno a 0,389.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (315 M de parametros x 4 bytes), mas activaciones y buffers de audio; en la practica, entre 2 y 4 GB.
- VRAM estimada en fp16: alrededor de 0,7 GB para pesos; entre 1,5 y 2,5 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, T4 o L4. Para procesamiento por lotes de audio largo, se recomienda A10G, A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition; vLLM no aplica (no es un modelo generativo); llama.cpp y Ollama no soportan wav2vec2 de forma nativa; TGI no esta orientado a CTC; es posible exportar a ONNX o TorchScript para inferencia en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. El repositorio de 18,9 GB sugiere que incluye checkpoints intermedios ademas de los pesos finales, lo que conviene revisar antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prabhu9301/disfluency-wav2vec2-ctc | 315,5 M | no disponible | 0,3887 (validacion propia) | Apache 2.0 | Hugging Face |
| ai4bharat/indicwav2vec-hindi | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| whisper-small (OpenAI) | 244 M | 30 s de audio | no disponible en la informacion | MIT | Hugging Face, OpenAI |

La comparacion con whisper-small es pertinente por tamano y por ser un modelo ASR multilingue ampliamente usado, pero no se dispone de resultados comparables en la misma evaluacion. El modelo base indicwav2vec-hindi es el referente directo, aunque tampoco se documenta su WER en esta ficha.

## Limitaciones y advertencias

- La model card es automatica y no documenta el dataset, los idiomas ni los usos previstos; la trazabilidad del ajuste es practicamente nula.
- El WER de 0,3887 implica que aproximadamente 4 de cada 10 palabras se transcriben mal en el conjunto de validacion; no es apto para produccion sin revision humana.
- Riesgo de alucinacion y de sustituciones foneticas: al ser un modelo CTC sin modelo de lenguaje, puede generar secuencias incoherentes en audio ruidoso o con acentos no vistos.
- El modelo base es especifico de hindi; si el ajuste se hizo sobre otro idioma, la transferencia puede degradar el rendimiento y no hay documentacion que lo aclare.
- Sesgos acusticos heredados del preentrenamiento en hindi: posibles diferencias de rendimiento por genero, edad, dialecto y condicion de grabacion.
- No se documenta la ventana de audio soportada; audios largos requieren segmentacion manual.
- El repositorio de 18,9 GB incluye probablemente checkpoints intermedios; conviene verificar que se descargan solo los pesos finales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia y los derechos del audio utilizado.
- No hay garantias de mantenimiento: el autor tiene un unico modelo publicado, sin likes ni issues documentados, y la fecha de creacion (2026) sugiere un artefacto reciente y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prabhu9301/disfluency-wav2vec2-ctc
- Modelo base: https://huggingface.co/ai4bharat/indicwav2vec-hindi
- AI4Bharat (organizacion): https://huggingface.co/ai4bharat
- Documentacion de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
